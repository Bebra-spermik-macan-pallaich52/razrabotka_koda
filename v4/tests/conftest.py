from secrets import token_urlsafe

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session

from app.core import security
from app.db.database import build_engine
from app.db.session import get_session
from app.main import app
from app.models import Profile

PREFIX = "/api/v1"
PASSWORD = "local-test-password"


@pytest.fixture
def api(monkeypatch):
    monkeypatch.setattr(security, "SECRET_KEY", token_urlsafe(32))
    engine = build_engine(
        "sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False}
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        password_hash = security.hash_password(PASSWORD)
        for role in ("admin", "manager"):
            session.add(Profile(username=role, role=role, full_name=role, password_hash=password_hash))
        session.commit()

    def test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = test_session
    try:
        yield TestClient(app, base_url=f"http://testserver{PREFIX}")
    finally:
        app.dependency_overrides.pop(get_session)
        engine.dispose()


@pytest.fixture
def staff(api):
    headers = {}
    for role in ("admin", "manager"):
        response = api.post("auth/login", json={"username": role, "password": PASSWORD})
        assert response.status_code == 200, response.text
        headers[role] = {"Authorization": f"Bearer {response.json()['access_token']}"}
    return headers


@pytest.fixture
def tarif_data():
    return {"tarif_name": "Городской", "internet": 50, "count_minutes": 500, "count_sms": 100, "salary": 600}


@pytest.fixture
def client_data():
    return {
        "number_phone": "+79001234567",
        "lastname": "Иванов",
        "firstname": "Иван",
        "patronymic_name": "Иванович",
        "date_birthday": "1990-05-15",
        "pasport_serial": "0123",
        "pasport_number": "045678",
        "date_issue": "2015-08-20",
    }
