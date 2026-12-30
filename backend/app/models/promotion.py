import uuid

from sqlmodel import Field, SQLModel


class Promotion(SQLModel, table=True):
    __tablename__ = "promotion"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(max_length=255)
    year: int
