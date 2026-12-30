import uuid

from app.schemas.base import BaseSchema


class PromotionPublic(BaseSchema):
    id: uuid.UUID
    name: str
    year: int


class PromotionsPublic(BaseSchema):
    data: list[PromotionPublic]
    count: int
