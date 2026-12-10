import pytest
import warnings
from datetime import datetime, timezone
from uuid import uuid4
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database.core import Base
from app.entities.user import User
from app.auth.model import TokenData
from app.auth.service import get_password_hash
from app.rate_limiting import limiter

@pytest.fixture(scope="function")
def db_session():
    SQLALCHEMY_DATABAST_URL = "sqlite:///./test.db"
    engine = create_engine(
        SQLALCHEMY_DATABAST_URL, connect_args={"check_same_thread": False}
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def test_user():
    password_hash = get_password_hash("password123")
    return User(
        id=uuid4(),
        email="test@example.com",
        name="ALo",
        currentBalance=0,
        password_hash=password_hash
    )

@pytest.fixture(scope="function")
def test_token_data():
    return TokenData(user_id=str(uuid4()))

@pytest.fixture(scope="function")
def client(db_session):
    from app.main import app
    from app.database.core import get_db

    limiter.reset()

    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()

    app.dependency_overrides[get_db] = override_get_db

    from fastapi.testclient import TestClient
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

@pytest.fixture(scope="function")
def auth_headers(client, db_session):
    response = client.post(
        "/auth/",
        json={
            "email": "test@gmail.com",
            "password": "password123",
            "name": "CaoNiMa"
        }
    )
    assert response.status_code == 201

    response = client.post(
        "/auth/token",
        data={
            "username": "test@gmail.com",
            "password": "password123",
            "grant_type": "password"
        }
    )
    assert response.status_code == 200
    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}