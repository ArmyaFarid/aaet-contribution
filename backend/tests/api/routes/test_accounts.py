from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, func, select

from app.core.config import settings
from app.core.security import verify_password
from app.models import Account, AccountRole, Member, RoleEnum
from tests.utils.account import (
    PASSWORD,
    create_school,
    get_account,
    login,
    signup,
    signup_data,
)


def count_rows(db: Session) -> list[int]:
    return [
        db.exec(select(func.count()).select_from(model)).one()
        for model in (Member, Account, AccountRole)
    ]


def test_signup_creates_member_account_and_contributor_role(
    client: TestClient, db: Session
) -> None:
    data = signup_data(db, matricule=" ab12 ", email="Awa.O@Example.com")
    r = signup(client, data)

    assert r.status_code == 201
    assert r.json()["roles"] == ["contributor"]
    assert r.json()["member"]["matricule"] == "AB12"
    account = get_account(db, "awa.o@example.com")
    assert account.active and account.member.active
    assert account.roles == [RoleEnum.CONTRIBUTOR]
    assert account.password_hash.startswith("$argon2")
    assert verify_password(PASSWORD, account.password_hash)[0]


def test_signup_never_returns_the_password(client: TestClient, db: Session) -> None:
    r = signup(client, signup_data(db))
    assert PASSWORD not in r.text
    assert "hash" not in r.text.lower()

    r = signup(client, signup_data(db, confirmPassword="something-else"))
    assert r.status_code == 422
    assert PASSWORD not in r.text
    assert "something-else" not in r.text


def test_signup_ignores_a_submitted_role(client: TestClient, db: Session) -> None:
    r = signup(client, signup_data(db, role="manager", roles=["manager"]))
    assert r.status_code == 201
    assert r.json()["roles"] == ["contributor"]


def test_signup_rejects_duplicate_matricule_in_same_school(
    client: TestClient, db: Session
) -> None:
    data = signup_data(db)
    assert signup(client, data).status_code == 201
    before = count_rows(db)

    r = signup(client, signup_data(db, matricule=data["matricule"].lower()))

    assert r.status_code == 409
    assert r.json()["detail"] == {
        "code": "matricule_taken",
        "message": "This matricule already exists in the selected school",
    }
    assert count_rows(db) == before


def test_signup_accepts_same_matricule_in_another_school(
    client: TestClient, db: Session
) -> None:
    data = signup_data(db)
    assert signup(client, data).status_code == 201

    other_school = create_school(db)
    r = signup(
        client,
        signup_data(db, matricule=data["matricule"], schoolId=str(other_school.id)),
    )

    assert r.status_code == 201


@pytest.mark.parametrize("field", ["phone", "email"])
def test_signup_rejects_duplicate_contact(
    client: TestClient, db: Session, field: str
) -> None:
    data = signup_data(db)
    assert signup(client, data).status_code == 201
    before = count_rows(db)

    r = signup(client, signup_data(db, **{field: data[field]}))

    assert r.status_code == 409
    assert r.json()["detail"]["code"] == f"{field}_taken"
    assert count_rows(db) == before


@pytest.mark.parametrize(
    "overrides",
    [
        {"firstName": " "},
        {"phone": "abc"},
        {"email": "not-an-email"},
        {"matricule": "  "},
        {"password": "short", "confirmPassword": "short"},
        {"schoolId": "00000000-0000-0000-0000-000000000000"},
        {"promotionId": "00000000-0000-0000-0000-000000000000"},
    ],
)
def test_signup_validates_input(
    client: TestClient, db: Session, overrides: dict[str, Any]
) -> None:
    before = count_rows(db)
    assert signup(client, signup_data(db, **overrides)).status_code == 422
    assert count_rows(db) == before


def test_profile_requires_an_active_account(client: TestClient, db: Session) -> None:
    url = f"{settings.API_V1_STR}/accounts/profile"
    assert client.get(url).status_code == 401
    assert client.get(url, headers={"Authorization": "Bearer x"}).status_code == 401

    data = signup_data(db)
    signup(client, data)
    token = login(client, data).json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    r = client.get(url, headers=headers)
    assert r.status_code == 200
    assert r.json()["member"]["email"] == data["email"]

    account = get_account(db, data["email"])
    account.active = False
    db.add(account)
    db.commit()
    assert client.get(url, headers=headers).status_code == 401
