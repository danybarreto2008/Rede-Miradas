import smtplib
from unittest.mock import patch

from allauth.account.models import EmailAddress
from allauth.socialaccount.internal.flows.email_authentication import wipe_password
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.messages import get_messages
from django.test import Client, RequestFactory, TestCase, override_settings
from django.urls import reverse

from .models import Perfil


class AutenticacaoEmailSegurancaTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.login_url = reverse("account_login")
        self.signup_url = reverse("account_signup")
        self.reset_url = reverse("account_reset_password")

    def test_configuracoes_seguranca_e_email_ativas(self):
        self.assertEqual(settings.ACCOUNT_EMAIL_VERIFICATION, "mandatory")
        self.assertEqual(
            settings.ACCOUNT_ADAPTER,
            "rede_miradas.adapters.SafeEmailAccountAdapter",
        )
        self.assertTrue(settings.ACCOUNT_PREVENT_ENUMERATION)
        self.assertTrue(settings.ACCOUNT_LOGOUT_ON_PASSWORD_CHANGE)
        self.assertTrue(settings.SESSION_COOKIE_HTTPONLY)
        self.assertEqual(settings.SESSION_COOKIE_SAMESITE, "Lax")
        self.assertEqual(settings.X_FRAME_OPTIONS, "DENY")
        self.assertTrue(settings.SECURE_CONTENT_TYPE_NOSNIFF)
        self.assertGreater(settings.EMAIL_TIMEOUT, 0)

    def test_login_email_nao_verificado_e_bloqueado_sem_smtp(self):
        usuario = User.objects.create_user(
            username="nao_verificado",
            email="naoverificado@miradas.com",
            password="SenhaSegura2026!",
        )
        EmailAddress.objects.create(
            user=usuario,
            email="naoverificado@miradas.com",
            verified=False,
            primary=True,
        )

        with patch(
            "django.core.mail.EmailMultiAlternatives.send",
            side_effect=smtplib.SMTPServerDisconnected("SMTP indisponivel"),
        ):
            resp = self.client.post(
                self.login_url,
                {
                    "login": "naoverificado@miradas.com",
                    "password": "SenhaSegura2026!",
                },
            )

        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp["Location"], reverse("account_email_verification_sent"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_usuario_sem_registro_emailaddress_exige_confirmacao(self):
        User.objects.create_user(
            username="legado_sem_ea",
            email="legado@ifrn.edu.br",
            password="SenhaSegura2026!",
        )

        resp = self.client.post(
            self.login_url,
            {
                "login": "legado@ifrn.edu.br",
                "password": "SenhaSegura2026!",
            },
        )

        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp["Location"], reverse("account_email_verification_sent"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_senha_incorreta_falha_e_preserva_email(self):
        User.objects.create_user(
            username="usuario_valido",
            email="valido@miradas.com",
            password="SenhaSegura2026!",
        )

        resp = self.client.post(
            self.login_url,
            {
                "login": "valido@miradas.com",
                "password": "SenhaErrada123",
            },
        )

        self.assertEqual(resp.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)
        html = resp.content.decode("utf-8")
        self.assertIn('value="valido@miradas.com"', html)
        self.assertIn("erros-login-split", html)

    def test_cadastro_nao_trava_quando_smtp_falha(self):
        with patch(
            "django.core.mail.EmailMultiAlternatives.send",
            side_effect=smtplib.SMTPServerDisconnected("535 BadCredentials"),
        ), patch(
            "django.core.mail.EmailMessage.send",
            side_effect=smtplib.SMTPServerDisconnected("535 BadCredentials"),
        ):
            with self.assertLogs("rede_miradas.adapters", level="ERROR"):
                resp = self.client.post(
                    self.signup_url,
                    {
                        "email": "novo_aluno@miradas.com",
                        "password1": "SenhaForteMiradas2026!",
                        "password2": "SenhaForteMiradas2026!",
                    },
                )

        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp["Location"], reverse("account_email_verification_sent"))
        self.assertNotIn("_auth_user_id", self.client.session)

        usuario = User.objects.get(email="novo_aluno@miradas.com")
        self.assertTrue(
            Perfil.objects.filter(usuario=usuario, tipo=Perfil.COMUM).exists()
        )
        mensagens = [str(m) for m in get_messages(resp.wsgi_request)]
        self.assertFalse(
            any("enviamos um e-mail de confirmação" in m.lower() for m in mensagens)
        )

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_cadastro_envia_email_quando_smtp_funciona(self):
        from django.core import mail

        resp = self.client.post(
            self.signup_url,
            {
                "email": "smtp_ok@miradas.com",
                "password1": "SenhaForteMiradas2026!",
                "password2": "SenhaForteMiradas2026!",
            },
        )

        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp["Location"], reverse("account_email_verification_sent"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["smtp_ok@miradas.com"])

    def test_bloqueia_cadastro_duplicado_de_email_existente(self):
        existente = User.objects.create_user(
            username="20241181110030",
            email="suap_aluno@gmail.com",
        )
        existente.set_unusable_password()
        existente.save()
        EmailAddress.objects.create(
            user=existente,
            email="suap_aluno@gmail.com",
            verified=True,
            primary=True,
        )

        resp = self.client.post(
            self.signup_url,
            {
                "email": "suap_aluno@gmail.com",
                "password1": "SenhaAtaque2026!",
                "password2": "SenhaAtaque2026!",
            },
        )

        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp["Location"], reverse("account_email_verification_sent"))
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertEqual(User.objects.filter(email="suap_aluno@gmail.com").count(), 1)
        existente.refresh_from_db()
        self.assertFalse(existente.has_usable_password())

    def test_bloqueia_senha_fraca_no_cadastro(self):
        resp = self.client.post(
            self.signup_url,
            {
                "email": "fraca@miradas.com",
                "password1": "123456",
                "password2": "123456",
            },
        )

        self.assertEqual(resp.status_code, 200)
        self.assertFalse(User.objects.filter(email="fraca@miradas.com").exists())

    def test_redefinicao_senha_nao_quebra_nem_enumera_quando_smtp_falha(self):
        User.objects.create_user(
            username="reset_user",
            email="reset@miradas.com",
            password="SenhaSegura2026!",
        )

        with patch(
            "django.core.mail.EmailMultiAlternatives.send",
            side_effect=smtplib.SMTPServerDisconnected("535 BadCredentials"),
        ), patch(
            "django.core.mail.EmailMessage.send",
            side_effect=smtplib.SMTPServerDisconnected("535 BadCredentials"),
        ):
            with self.assertLogs("rede_miradas.adapters", level="ERROR"):
                resp_existente = Client().post(
                    self.reset_url,
                    {"email": "reset@miradas.com"},
                )
                resp_inexistente = Client().post(
                    self.reset_url,
                    {"email": "nao_existe@miradas.com"},
                )

        self.assertEqual(resp_existente.status_code, 302)
        self.assertEqual(resp_inexistente.status_code, 302)
        self.assertEqual(
            resp_existente["Location"], resp_inexistente["Location"]
        )
        msgs_existente = [str(m) for m in get_messages(resp_existente.wsgi_request)]
        msgs_inexistente = [
            str(m) for m in get_messages(resp_inexistente.wsgi_request)
        ]
        self.assertEqual(len(msgs_existente), 1)
        self.assertEqual(msgs_existente, msgs_inexistente)

    def test_wipe_password_protege_contra_pre_cadastro_malicioso(self):
        atacante = User.objects.create_user(
            username="atacante",
            email="vitima@gmail.com",
            password="SenhaDoAtacante2026!",
        )
        EmailAddress.objects.create(
            user=atacante,
            email="vitima@gmail.com",
            verified=False,
            primary=True,
        )
        self.assertTrue(atacante.has_usable_password())

        req = RequestFactory().get("/")
        wipe_password(req, atacante, "vitima@gmail.com")

        atacante.refresh_from_db()
        self.assertFalse(atacante.has_usable_password())