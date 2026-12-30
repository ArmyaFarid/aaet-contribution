import uuid

from app.schemas.base import BaseSchema


class SchoolPublic(BaseSchema):
    id: uuid.UUID
    code: str
    name: str


class SchoolsPublic(BaseSchema):
    data: list[SchoolPublic]
    count: int
