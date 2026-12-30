import uuid
from typing import Annotated

from pydantic import StringConstraints
from sqlmodel import SQLModel

from app.schemas.base import BaseSchema
from app.schemas.fields import Email, Matricule, Password


class LoginRequest(BaseSchema):
    school_id: uuid.UUID
    matricule: Matricule
    password: Annotated[str, StringConstraints(min_length=1, max_length=128)]


class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(SQLModel):
    sub: uuid.UUID


class PasswordResetRequest(BaseSchema):
    email: Email


class PasswordResetConfirm(BaseSchema):
    token: str
    new_password: Password
