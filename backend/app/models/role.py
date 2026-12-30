import enum

from sqlalchemy import Enum as SAEnum
from sqlmodel import Column, Field, SQLModel


class RoleEnum(enum.StrEnum):
    CONTRIBUTOR = "contributor"
    MANAGER = "manager"


class Role(SQLModel, table=True):
    __tablename__ = "role"

    id: int | None = Field(default=None, primary_key=True)
    name: RoleEnum = Field(
        sa_column=Column(
            SAEnum(
                RoleEnum,
                name="roleenum",
                values_callable=lambda x: [e.value for e in x],  # store .value
            ),
            nullable=False,
            unique=True,
            index=True,
        )
    )
