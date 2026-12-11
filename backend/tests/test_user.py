import pytest
from fastapi.testclient import TestClient

from user_backend.__main__ import app
from user_backend.db.session import engine
from user_backend.models.base import Base

URL = "/api/v1/users"
USER = {"name": "Иван", "age": 20, "male": True}


@pytest.fixture
def client():
    assert engine.url.database == "lab7_test"
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with TestClient(app) as client:
        yield client


@pytest.fixture
def user_id(client):
    response = client.post(URL + "/", json=USER)
    assert response.status_code == 201
    assert type(response.json()) is int
    return response.json()


def test_create_and_get(client, user_id):
    response = client.get(f"{URL}/{user_id}")
    assert response.status_code == 200
    assert response.json() == {"id": user_id, **USER}


def test_missing_user(client):
    response = client.get(f"{URL}/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_update_name(client, user_id):
    response = client.put(f"{URL}/{user_id}", json={"name": "Анна"})
    assert response.status_code == 204
    assert client.get(f"{URL}/{user_id}").json()["name"] == "Анна"


def test_delete_user(client, user_id):
    response = client.delete(URL, params={"user_id": user_id})
    assert response.status_code == 204
    assert client.get(f"{URL}/{user_id}").status_code == 404
