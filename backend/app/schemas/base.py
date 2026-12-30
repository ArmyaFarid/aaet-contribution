from pydantic.alias_generators import to_camel
from sqlmodel import SQLModel
from sqlmodel._compat import SQLModelConfig


class BaseSchema(SQLModel):
    model_config = SQLModelConfig(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True,
    )
