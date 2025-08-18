import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.main import app
from backend.database import Base, get_db
import os

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db_session():
    """
    Creates a new database session for a test, creates all tables,
    and drops them after the test.
    """
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db_session):
    """
    Provides a TestClient that uses the test database session.
    """
    def override_get_db_for_test():
        try:
            yield db_session
        finally:
            pass # The db_session fixture handles closing

    app.dependency_overrides[get_db] = override_get_db_for_test
    yield TestClient(app)
    del app.dependency_overrides[get_db]

@pytest.fixture(scope="function")
def auth_client(client):
    """
    Provides an authenticated TestClient.
    Creates a user and logs them in to get auth headers.
    """
    # Register a test user
    client.post(
        "/auth/register",
        json={"username": "testuser", "email": "test@example.com", "password": "password"},
    )
    # Login to get a token
    login_response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "password"},
    )
    token = login_response.json()["access_token"]
    client.headers["Authorization"] = f"Bearer {token}"

    return client
