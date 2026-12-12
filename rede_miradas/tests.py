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
        self.assertEqual(settings.ACCOUNT_EMAIL_VERIFICATION, "optional")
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

    def test_login_email_nao_verificado_funciona_sem_smtp(self):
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
        self.assertEqual(resp["Location"], reverse("pos_login"))
        self.assertIn("_auth_user_id", self.client.session)

    def test_login_usuario_sem_registro_emailaddress_funciona(self):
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
        self.assertEqual(resp["Location"], reverse("pos_login"))
        self.assertIn("_auth_user_id", self.client.session)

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
        self.assertEqual(resp["Location"], reverse("pos_login"))
        self.assertIn("_auth_user_id", self.client.session)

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
        self.assertEqual(resp["Location"], reverse("pos_login"))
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

        self.assertEqual(resp.status_code, 200)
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
                    follow=True,
                )
                resp_inexistente = Client().post(
                    self.reset_url,
                    {"email": "nao_existe@miradas.com"},
                    follow=True,
                )

        self.assertEqual(resp_existente.status_code, 200)
        self.assertEqual(resp_inexistente.status_code, 200)
        html_existente = resp_existente.content.decode("utf-8")
        html_inexistente = resp_inexistente.content.decode("utf-8")
        self.assertIn("temporariamente indisponível", html_existente)
        self.assertIn("temporariamente indisponível", html_inexistente)
        self.assertEqual(html_existente, html_inexistente)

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


class EstabilidadeESegurancaGeralTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username="admin_teste",
            email="admin_teste@miradas.com",
            password="AdminForte2026!",
        )
        self.client = Client()

    def test_carregar_mais_noticias_pagina_invalida_nao_da_erro_500(self):
        resp = self.client.get("/noticias/carregar-mais/?pagina=abc")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.content, b"")

    def test_busca_ajax_noticias_nao_acumula_mensagens_na_sessao(self):
        resp = self.client.get(
            "/noticias/?q=termo_inexistente_xyz",
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(resp.status_code, 200)
        mensagens = [str(m) for m in get_messages(resp.wsgi_request)]
        self.assertEqual(mensagens, [])
        self.assertIn("Nenhuma notícia encontrada", resp.content.decode("utf-8"))

    def test_admin_filtros_trilhas_parametro_invalido_nao_da_erro_500(self):
        self.client.force_login(self.admin)
        for url in [
            "/painel/admin/trilhas/unidades/?trilha=abc",
            "/painel/admin/trilhas/topicos/?unidade=abc",
            "/painel/admin/trilhas/subtopicos/?trilha=abc",
        ]:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200)

    def test_gerar_slug_unico_evita_duplicidade_e_slug_vazio(self):
        from .admin_views import _gerar_slug_unico
        from .models import TrilhasCard

        t1 = TrilhasCard.objects.create(
            tag="Roteiro",
            slug="roteiro",
            titulo="Roteiro",
            descricao="Desc",
        )
        self.assertEqual(_gerar_slug_unico(TrilhasCard, "Roteiro"), "roteiro-2")
        self.assertEqual(
            _gerar_slug_unico(TrilhasCard, "Roteiro", ignorar_id=t1.id),
            "roteiro",
        )
        self.assertEqual(_gerar_slug_unico(TrilhasCard, "🎬🎬"), "item")

    def test_toggles_admin_e_limpar_historico_exigem_post_e_previne_open_redirect(self):
        from .models import BlocoApresentacao

        bloco = BlocoApresentacao.objects.create(emoji="🎬", texto="Teste", ativo=True)
        self.client.force_login(self.admin)

        # GET no toggle deve ser bloqueado (405) sem alterar estado
        resp_get = self.client.get(reverse("admin_bloco_toggle", args=[bloco.id]))
        self.assertEqual(resp_get.status_code, 405)
        bloco.refresh_from_db()
        self.assertTrue(bloco.ativo)

        # POST alterna normalmente
        resp_post = self.client.post(reverse("admin_bloco_toggle", args=[bloco.id]))
        self.assertEqual(resp_post.status_code, 302)
        bloco.refresh_from_db()
        self.assertFalse(bloco.ativo)

        # limpar_historico_trilhas exige POST e ignora HTTP_REFERER externo
        resp_limpar_get = self.client.get(reverse("limpar_historico_trilhas"))
        self.assertEqual(resp_limpar_get.status_code, 405)

        resp_limpar_post = self.client.post(
            reverse("limpar_historico_trilhas"),
            HTTP_REFERER="https://site-malicioso.exemplo/",
        )
        self.assertEqual(resp_limpar_post.status_code, 302)
        self.assertEqual(resp_limpar_post["Location"], reverse("painel_aluno"))

    def test_salvar_progresso_trilha_valida_slug_real(self):
        from .models import TrilhasCard

        TrilhasCard.objects.create(
            tag="Roteiro",
            slug="roteiro-valido",
            titulo="Roteiro",
            descricao="Desc",
            ativo=True,
        )
        self.client.force_login(self.admin)

        resp_falso = self.client.get("/trilhas/salvar-progresso/?slug=inexistente&unidade=1")
        self.assertEqual(resp_falso.status_code, 400)

        resp_ok = self.client.get("/trilhas/salvar-progresso/?slug=roteiro-valido&unidade=2")
        self.assertEqual(resp_ok.status_code, 204)

    def test_perfil_form_valida_link_rede_social(self):
        from .forms import _montar_link_rede
        from django import forms as django_forms

        self.assertEqual(_montar_link_rede("@maria", "instagram.com"), "https://instagram.com/maria")
        with self.assertRaises(django_forms.ValidationError):
            _montar_link_rede("usuario com espaco", "instagram.com")

    def test_views_ajax_retornam_401_quando_nao_autenticado(self):
        resp_busca = self.client.get(reverse("buscar_perfis") + "?q=ab")
        self.assertEqual(resp_busca.status_code, 401)
        self.assertEqual(
            resp_busca.json(),
            {"mensagem": "Usuário não autenticado!"},
        )

        resp_selo = self.client.post(reverse("confirmar_selo", args=[1]))
        self.assertEqual(resp_selo.status_code, 401)
        self.assertEqual(
            resp_selo.json(),
            {"mensagem": "Usuário não autenticado!"},
        )

        self.client.force_login(self.admin)
        resp_busca_ok = self.client.get(reverse("buscar_perfis") + "?q=ab")
        self.assertEqual(resp_busca_ok.status_code, 200)
        self.assertIn("perfis", resp_busca_ok.json())

