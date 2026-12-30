"""Input types that normalise values, so every entry point compares the same form."""

import re
from typing import Annotated, Any

from pydantic import AfterValidator, BeforeValidator, EmailStr, StringConstraints


def _normalize_phone(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    digits = re.sub(r"[\s().\-]", "", value)
    return f"+{digits[2:]}" if digits.startswith("00") else digits


Matricule = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, to_upper=True, min_length=1, max_length=50
    ),
]
PersonName = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=2, max_length=255)
]
Phone = Annotated[
    str, BeforeValidator(_normalize_phone), StringConstraints(pattern=r"^\+?\d{8,15}$")
]
Email = Annotated[
    EmailStr, StringConstraints(max_length=255), AfterValidator(str.lower)
]
Password = Annotated[str, StringConstraints(min_length=8, max_length=128)]
