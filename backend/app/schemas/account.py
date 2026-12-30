import uuid
from datetime import datetime
from typing import Self

from pydantic import model_validator

from app.models.role import RoleEnum
from app.schemas.base import BaseSchema
from app.schemas.fields import Email, Matricule, Password, PersonName, Phone
from app.schemas.promotion import PromotionPublic
from app.schemas.school import SchoolPublic


class AccountSignup(BaseSchema):
    first_name: PersonName
    last_name: PersonName
    phone: Phone
    email: Email
    matricule: Matricule
    password: Password
    confirm_password: str
    school_id: uuid.UUID
    promotion_id: uuid.UUID

    @model_validator(mode="after")
    def _passwords_match(self) -> Self:
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self


class MemberPublic(BaseSchema):
    id: uuid.UUID
    matricule: str
    first_name: str
    last_name: str
    phone: str
    email: str
    school: SchoolPublic
    promotion: PromotionPublic


class AccountPublic(BaseSchema):
    id: uuid.UUID
    created_at: datetime
    member: MemberPublic
    roles: list[RoleEnum]
