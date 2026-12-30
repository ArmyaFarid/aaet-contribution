import random
import string
from typing import Any

from fastapi.testclient import TestClient
from httpx import Response
from sqlmodel import Session, select

from app.core.config import settings
from app.models import Account, Member, Promotion, School

PASSWORD = "correct-password"


def random_digits(length: int = 8) -> str:
    return "".join(random.choices(string.digits, k=length))


def signup_data(db: Session, **overrides: Any) -> dict[str, Any]:
    school = db.exec(select(School).where(School.code == "PMK")).one()
    promotion = db.exec(select(Promotion).where(Promotion.year == 2014)).one()
    return {
        "firstName": "Awa",
        "lastName": "Ouedraogo",
        "phone": f"+226{random_digits()}",
        "email": f"{random_digits(12)}@example.com",
        "matricule": f"M{random_digits()}",
        "password": PASSWORD,
        "confirmPassword": PASSWORD,
        "schoolId": str(school.id),
        "promotionId": str(promotion.id),
        **overrides,
    }


def signup(client: TestClient, data: dict[str, Any]) -> Response:
    return client.post(f"{settings.API_V1_STR}/accounts/signup", json=data)


def login(client: TestClient, data: dict[str, Any], **overrides: Any) -> Response:
    credentials = {k: data[k] for k in ("schoolId", "matricule", "password")}
    return client.post(
        f"{settings.API_V1_STR}/login/access-token", json={**credentials, **overrides}
    )


def get_account(db: Session, email: str) -> Account:
    return db.exec(select(Account).join(Member).where(Member.email == email)).one()


def create_school(db: Session) -> School:
    school = School(code=f"S{random_digits()}", name="Other school")
    db.add(school)
    db.commit()
    return school
