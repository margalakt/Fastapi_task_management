import pytest
import uuid
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


@pytest.fixture
def user(api_client):
    email = f"user_{uuid.uuid4().hex[:8]}@example.com"
    return api_client.post(
        "/users",
        json={"email": email, "name": "Test User"},
    ).json()

@pytest.fixture
def task(api_client, user):
    return api_client.post(
        "/tasks",
        json={"title": "Task 1", "user_id": user["id"]},
    ).json()

@pytest.fixture
def db_engine():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session(db_engine):
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=db_engine)
    session = TestSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def db_client(db_session):
    yield db_session


@pytest.fixture
def api_client(db_engine):
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=db_engine)

    def override_get_db():
        db = TestSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.clear()


@pytest.fixture(autouse=True)
def set_test_env(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite://")
