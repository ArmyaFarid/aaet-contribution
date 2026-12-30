import os
from collections.abc import Generator

# Set before the app is imported: tests must not share the real rate-limit counters.
os.environ["REDIS_URL"] = "memory://"

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.api.deps import get_db
from app.api.routes import login
from app.core.db import engine, init_db
from app.core.limiter import limiter
from app.main import app


@pytest.fixture
def db() -> Generator[Session, None, None]:
    """Session on a transaction that is always rolled back: commits stay invisible."""
    with engine.connect() as connection:
        transaction = connection.begin()
        with Session(connection, join_transaction_mode="create_savepoint") as session:
            init_db(session)
            yield session
        transaction.rollback()


@pytest.fixture
def client(db: Session) -> Generator[TestClient, None, None]:
    app.dependency_overrides[get_db] = lambda: db
    limiter.reset()
    login._rate_limiter.storage.reset()
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
