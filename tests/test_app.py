from http import HTTPStatus

from fastapi.testclient import TestClient

from app.app import app

client = TestClient(app)


def test_read_root() -> None:
    response = client.get("/")
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"Hello": "World"}


def test_read_item_without_query() -> None:
    response = client.get("/items/42")
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"item_id": 42, "q": None}


def test_read_item_with_query() -> None:
    response = client.get("/items/7", params={"q": "hello"})
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"item_id": 7, "q": "hello"}


def test_read_item_invalid_id() -> None:
    response = client.get("/items/not-an-int")
    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY
