import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime
from sqlmodel import Field, Relationship, SQLModel

from app.models.account_role import AccountRole
from app.models.base import get_datetime_utc
from app.models.member import Member
from app.models.role import RoleEnum


class Account(SQLModel, table=True):
    __tablename__ = "account"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    member_id: uuid.UUID = Field(foreign_key="member.id", unique=True)
    password_hash: str = Field(max_length=255, repr=False)
    active: bool = Field(default=True)
    created_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )

    member: Member = Relationship()
    account_roles: list[AccountRole] = Relationship()

    @property
    def roles(self) -> list[RoleEnum]:
        return [account_role.role.name for account_role in self.account_roles]

    @property
    def can_sign_in(self) -> bool:
        return self.active and self.member.active
