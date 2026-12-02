import logging
import smtplib

from allauth.account.adapter import DefaultAccountAdapter
from allauth.core import context as allauth_context
from django.contrib import messages

logger = logging.getLogger(__name__)


class SafeEmailAccountAdapter(DefaultAccountAdapter):
    """
    Adapter de autenticação que impede falhas de SMTP de derrubarem os fluxos
    de cadastro, login ou redefinição de senha, mantendo proteção contra enumeração.
    """

    def send_mail(self, template_prefix: str, email: str, context: dict) -> None:
        request = getattr(allauth_context, "request", None) or context.get("request")
        if request is not None:
            request._smtp_falhou = False

        try:
            super().send_mail(template_prefix, email, context)
        except (smtplib.SMTPException, OSError, TimeoutError):
            logger.exception(
                "Falha ao enviar e-mail (%s) via backend SMTP.",
                template_prefix,
            )
            if request is not None:
                request._smtp_falhou = True
                eh_reset_ou_conta_desconhecida = (
                    "password_reset" in template_prefix
                    or template_prefix == "account/email/unknown_account"
                )
                if (
                    eh_reset_ou_conta_desconhecida
                    and not getattr(request, "_aviso_smtp_enviado", False)
                ):
                    request._aviso_smtp_enviado = True
                    messages.warning(
                        request,
                        "O envio de e-mails está temporariamente indisponível. "
                        "Se possível, entre com SUAP ou Google.",
                    )

    def add_message(
        self,
        request,
        level,
        message_template=None,
        message_context=None,
        extra_tags="",
        message=None,
    ):
        if (
            request is not None
            and getattr(request, "_smtp_falhou", False)
            and message_template == "account/messages/email_confirmation_sent.txt"
        ):
            return
        super().add_message(
            request,
            level,
            message_template=message_template,
            message_context=message_context,
            extra_tags=extra_tags,
            message=message,
        )
