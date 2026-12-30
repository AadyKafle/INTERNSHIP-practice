import os
from collections.abc import Generator

import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session, sessionmaker

from ATS.app.database import get_db
from ATS.app.main import app

TEST_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@localhost:5432/ats_test",
)

# Safety check: never allow tests to connect to the real application database.
if make_url(TEST_DATABASE_URL).database != "ats_test":
    raise RuntimeError("Tests must use the ats_test database.")

test_engine = create_engine(TEST_DATABASE_URL)


@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    connection = test_engine.connect()
    transaction = connection.begin()

    TestingSessionLocal = sessionmaker(
        bind=connection,
        autoflush=False,
        expire_on_commit=False,
        join_transaction_mode="create_savepoint",
    )

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        transaction.rollback()
        connection.close()


@pytest.fixture(autouse=True)
def override_get_db(db_session: Session) -> Generator[None, None, None]:
    def override_get_db_dependency() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = override_get_db_dependency

    try:
        yield
    finally:
        app.dependency_overrides.pop(get_db, None)
