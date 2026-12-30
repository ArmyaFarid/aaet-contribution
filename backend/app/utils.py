import logging
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import emails  # type: ignore[import-untyped]
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    template_str = (
        Path(__file__).parent / "email-templates" / "build" / template_name
    ).read_text()
    html_content = Template(template_str, autoescape=True).render(context)
    return html_content


def send_email(
    *,
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> None:
    assert settings.emails_enabled, "no provided configuration for email variables"
    message = emails.Message(
        subject=subject,
        html=html_content,
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    )
    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    if settings.SMTP_TLS:
        smtp_options["tls"] = True
    elif settings.SMTP_SSL:
        smtp_options["ssl"] = True
    if settings.SMTP_USER:
        smtp_options["user"] = settings.SMTP_USER
    if settings.SMTP_PASSWORD:
        smtp_options["password"] = settings.SMTP_PASSWORD
    response = message.send(to=email_to, smtp=smtp_options)
    logger.info(f"send email result: {response}")


def generate_reset_password_email(first_name: str, token: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "project_name": project_name,
            "first_name": first_name,
            "valid_minutes": settings.EMAIL_RESET_TOKEN_EXPIRE_MINUTES,
            "link": f"{settings.FRONTEND_HOST}/reset-password?token={token}",
        },
    )
    return EmailData(
        html_content=html_content,
        subject=f"{project_name} - Réinitialisation du mot de passe",
    )


def generate_password_reset_token(email: str, password_hash: str) -> str:
    delta = timedelta(minutes=settings.EMAIL_RESET_TOKEN_EXPIRE_MINUTES)
    now = datetime.now(UTC)
    expires = now + delta
    exp = expires.timestamp()
    # We include a fragment of the current hash: if the password changes in the meantime,
    # this fragment will no longer match, and the token will be automatically invalidated
    encoded_jwt = jwt.encode(
        {"exp": exp, "nbf": now, "sub": email, "pwd_fp": password_hash[-12:]},
        settings.SECRET_KEY,
        algorithm=security.ALGORITHM,
    )
    return encoded_jwt


def verify_password_reset_token(token: str, password_hash: str) -> str | None:
    try:
        decoded_token = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        if decoded_token.get("pwd_fp") != password_hash[-12:]:
            return None
        return str(decoded_token["sub"])
    except InvalidTokenError:
        return None
