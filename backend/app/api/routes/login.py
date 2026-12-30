from datetime import timedelta

import jwt
from fastapi import APIRouter, BackgroundTasks, HTTPException, Request
from jwt import InvalidTokenError
from limits import parse
from limits.storage import storage_from_string
from limits.strategies import FixedWindowRateLimiter

from app import cruds
from app.api.deps import SessionDep
from app.core import security
from app.core.config import settings
from app.core.limiter import client_ip, limiter
from app.schemas.auth import (
    LoginRequest,
    PasswordResetConfirm,
    PasswordResetRequest,
    Token,
)
from app.schemas.utils import Message
from app.services.account import AccountService
from app.utils import (
    generate_password_reset_token,
    generate_reset_password_email,
    send_email,
    verify_password_reset_token,
)

router = APIRouter(tags=["login"])

_rate_limiter = FixedWindowRateLimiter(storage_from_string(settings.REDIS_URL))
_login_burst = parse("5/minute")  # rapid retries
_login_hourly = parse("20/hour")  # sustained retries


def _too_many_attempts(retry_after: int) -> HTTPException:
    return HTTPException(
        status_code=429,
        detail="Too many failed login attempts. Try again later.",
        headers={"Retry-After": str(retry_after)},
    )


@router.post("/login/access-token")
def login_access_token(
    request: Request, session: SessionDep, body: LoginRequest
) -> Token:
    """Get an access token. Every refusal returns the same error."""
    key = f"login-fail:{client_ip(request)}:{body.school_id}:{body.matricule}"

    if not _rate_limiter.test(_login_hourly, key):
        raise _too_many_attempts(3600)
    if not _rate_limiter.test(_login_burst, key):
        _rate_limiter.hit(_login_hourly, key)
        raise _too_many_attempts(60)

    account = cruds.authenticate(
        session=session,
        school_id=body.school_id,
        matricule=body.matricule,
        password=body.password,
    )
    if not account:
        _rate_limiter.hit(_login_burst, key)
        _rate_limiter.hit(_login_hourly, key)
        raise HTTPException(
            status_code=400, detail="Incorrect school, matricule or password"
        )

    return Token(
        access_token=security.create_access_token(
            account.id,
            expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )
    )


@router.post("/password-recovery")
@limiter.limit("3/hour")
def recover_password(
    request: Request,  # noqa: ARG001  (read by the limiter)
    session: SessionDep,
    body: PasswordResetRequest,
    background_tasks: BackgroundTasks,
) -> Message:
    """
    Always return the same message, to prevent email enumeration. The email is
    sent after the response, so neither its duration nor its failure shows.
    """
    account = cruds.get_account_by_email(session=session, email=body.email)
    if account and account.can_sign_in and settings.emails_enabled:
        token = generate_password_reset_token(
            email=account.member.email, password_hash=account.password_hash
        )
        email_data = generate_reset_password_email(
            first_name=account.member.first_name, token=token
        )
        background_tasks.add_task(
            send_email,
            email_to=account.member.email,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    return Message(
        message="If that email is registered, we sent a password recovery link"
    )


@router.post("/reset-password")
def reset_password(session: SessionDep, body: PasswordResetConfirm) -> Message:
    """
    Read the subject first to find the account, then verify the token against
    its current password hash: a token stops working once the password changes.
    """
    invalid_token = HTTPException(status_code=400, detail="Invalid token")
    try:
        unverified = jwt.decode(body.token, options={"verify_signature": False})
    except InvalidTokenError:
        raise invalid_token

    account = cruds.get_account_by_email(
        session=session, email=str(unverified.get("sub"))
    )
    if not account or not account.can_sign_in:
        raise invalid_token
    if not verify_password_reset_token(
        token=body.token, password_hash=account.password_hash
    ):
        raise invalid_token

    return AccountService(session).reset_password(account, body.new_password)
