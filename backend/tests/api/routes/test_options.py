from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.core.db import init_db


def test_select_options_come_from_the_seed(client: TestClient, db: Session) -> None:
    init_db(db)  # second run: the db fixture already seeded once

    schools = client.get(f"{settings.API_V1_STR}/schools").json()["data"]
    promotions = client.get(f"{settings.API_V1_STR}/promotions").json()["data"]

    assert [s["name"] for s in schools if s["code"] == "PMK"] == [
        "Prytanee militaire de kadiogo"
    ]
    assert [p["year"] for p in promotions if p["name"] == "Promo regionalisation"] == [
        2014
    ]
