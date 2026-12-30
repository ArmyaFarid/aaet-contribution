import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime
from sqlmodel import Field, Relationship, SQLModel

from app.models.base import get_datetime_utc
from app.models.role import Role


class AccountRole(SQLModel, table=True):
    __tablename__ = "account_role"

    account_id: uuid.UUID = Field(foreign_key="account.id", primary_key=True)
    role_id: int = Field(foreign_key="role.id", primary_key=True)
    assigned_at: datetime = Field(
        default_factory=get_datetime_utc,
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )

    role: Role = Relationship()
