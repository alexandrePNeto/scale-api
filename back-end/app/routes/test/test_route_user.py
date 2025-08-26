from httpx import Response

from fastapi import status

from fastapi.testclient import TestClient

from main import app

from repository.database.database import get_db

from repository.database.mock_database import override_get_db

app.dependency_overrides[get_db] = override_get_db

client: TestClient = TestClient(app)

def test_login_sucess() -> None:
    form_data: dict = {
        "login": "test",
        "password": "testPassw321!"
    }

    response: Response = client.post("/user/login", data=form_data)

    assert response.status_code == status.HTTP_202_ACCEPTED
    assert response.json() == {
        "message": "Have a nice work!",
        "refresh_token": "r_token",
        "acess_token": "a_token",
        "time": 15000
    }

def test_login_fail() -> None:
    form_data: dict = {
        "login": "taste",
        "password": "testPassw321!"
    }

    response: Response = client.post("/user/login", data=form_data)

    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {
        "message": "Ops! Check your login again..."
    }

def test_endpoint() -> None:
    response: Response = client.get("/user/test")

    assert response.status_code == status.HTTP_200_OK
    assert response.text == "oi"

def test_endpoint_mock() -> None:
    response: Response = client.get("/user/test-mock")

    assert response.status_code == status.HTTP_200_OK
    assert response.text == "test"
