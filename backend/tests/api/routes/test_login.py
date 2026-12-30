from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from pwdlib.hashers.bcrypt import BcryptHasher
from sqlmodel import Session

from app.core.config import settings
from app.utils import generate_password_reset_token
from tests.utils.account import (
    PASSWORD,
    create_school,
    get_account,
    login,
    signup,
    signup_data,
)

LOGIN_ERROR = {"detail": "Incorrect school, matricule or password"}


def test_login_success(client: TestClient, db: Session) -> None:
    data = signup_data(db)
    signup(client, data)

    r = login(client, data, matricule=f" {data['matricule'].lower()} ")

    assert r.status_code == 200
    assert r.json()["access_token"]


def test_login_failures_are_indistinguishable(client: TestClient, db: Session) -> None:
    data = signup_data(db)
    signup(client, data)

    for overrides in (
        {"schoolId": str(create_school(db).id)},
        {"matricule": "UNKNOWN"},
        {"password": "wrong-password"},
    ):
        r = login(client, data, **overrides)
        assert r.status_code == 400
        assert r.json() == LOGIN_ERROR


@pytest.mark.parametrize("target", ["member", "account"])
def test_login_refuses_inactive(client: TestClient, db: Session, target: str) -> None:
    data = signup_data(db)
    signup(client, data)
    account = get_account(db, data["email"])
    row = account.member if target == "member" else account
    row.active = False
    db.add(row)
    db.commit()

    r = login(client, data)

    assert r.status_code == 400
    assert r.json() == LOGIN_ERROR


def test_login_is_blocked_after_repeated_failures(
    client: TestClient, db: Session
) -> None:
    data = signup_data(db)
    signup(client, data)
    for _ in range(5):
        assert login(client, data, password="wrong-password").status_code == 400
    assert login(client, data).status_code == 429


def test_login_upgrades_bcrypt_hash_to_argon2(client: TestClient, db: Session) -> None:
    data = signup_data(db)
    signup(client, data)
    account = get_account(db, data["email"])
    account.password_hash = BcryptHasher().hash(PASSWORD)
    db.add(account)
    db.commit()

    assert login(client, data).status_code == 200

    db.refresh(account)
    assert account.password_hash.startswith("$argon2")


def test_password_recovery_does_not_reveal_accounts(
    client: TestClient, db: Session
) -> None:
    data = signup_data(db)
    signup(client, data)
    url = f"{settings.API_V1_STR}/password-recovery"

    with patch("app.api.routes.login.send_email") as send_email:
        known = client.post(url, json={"email": data["email"].upper()})
        send_email.assert_called_once()
        assert send_email.call_args.kwargs["email_to"] == data["email"]
        assert "/reset-password?token=" in send_email.call_args.kwargs["html_content"]

        send_email.reset_mock()
        unknown = client.post(url, json={"email": "nobody@example.com"})
        send_email.assert_not_called()

    assert known.status_code == unknown.status_code == 200
    assert known.json() == unknown.json()


def test_reset_password_token_works_once(client: TestClient, db: Session) -> None:
    data = signup_data(db)
    signup(client, data)
    account = get_account(db, data["email"])
    token = generate_password_reset_token(
        email=data["email"], password_hash=account.password_hash
    )
    url = f"{settings.API_V1_STR}/reset-password"

    r = client.post(url, json={"token": token, "newPassword": "brand-new-password"})
    assert r.status_code == 200
    assert login(client, data).status_code == 400
    assert login(client, data, password="brand-new-password").status_code == 200

    r = client.post(url, json={"token": token, "newPassword": "another-password"})
    assert r.status_code == 400
    assert r.json() == {"detail": "Invalid token"}


def test_reset_password_rejects_an_invalid_token(client: TestClient) -> None:
    r = client.post(
        f"{settings.API_V1_STR}/reset-password",
        json={"token": "invalid", "newPassword": "brand-new-password"},
    )
    assert r.status_code == 400
