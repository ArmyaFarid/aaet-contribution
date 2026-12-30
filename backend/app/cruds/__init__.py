from app.cruds.account import authenticate, create_account, get_account_by_email
from app.cruds.promotion import get_or_create_promotion, get_promotions
from app.cruds.role import get_or_create_role, get_role_by_name
from app.cruds.school import get_or_create_school, get_schools

__all__ = [
    "authenticate",
    "create_account",
    "get_account_by_email",
    "get_or_create_promotion",
    "get_or_create_role",
    "get_or_create_school",
    "get_promotions",
    "get_role_by_name",
    "get_schools",
]
