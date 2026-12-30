import uuid

from sqlmodel import Field, SQLModel


class School(SQLModel, table=True):
    __tablename__ = "school"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    code: str = Field(unique=True, index=True, max_length=50)
    name: str = Field(max_length=255)
