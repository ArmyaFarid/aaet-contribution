import uuid

from sqlalchemy import UniqueConstraint
from sqlmodel import Field, Relationship, SQLModel

from app.models.promotion import Promotion
from app.models.school import School

UQ_MEMBER_SCHOOL_MATRICULE = "uq_member_school_id_matricule"
UQ_MEMBER_PHONE = "uq_member_phone"
UQ_MEMBER_EMAIL = "uq_member_email"


class Member(SQLModel, table=True):
    __tablename__ = "member"
    # Named so that sign-up can tell which value is already taken.
    __table_args__ = (
        UniqueConstraint("school_id", "matricule", name=UQ_MEMBER_SCHOOL_MATRICULE),
        UniqueConstraint("phone", name=UQ_MEMBER_PHONE),
        UniqueConstraint("email", name=UQ_MEMBER_EMAIL),
    )

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    matricule: str = Field(max_length=50)
    first_name: str = Field(max_length=255)
    last_name: str = Field(max_length=255)
    phone: str = Field(max_length=16)
    email: str = Field(max_length=255)
    active: bool = Field(default=True)

    school_id: uuid.UUID = Field(foreign_key="school.id")
    promotion_id: uuid.UUID = Field(foreign_key="promotion.id", index=True)

    school: School = Relationship()
    promotion: Promotion = Relationship()
