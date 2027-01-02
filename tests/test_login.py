
import requests

from tests.conftest import BASE_URL


def test_login_existing_user(registered_user):
    """Успешный вход под существующим пользователем."""

    user_data = registered_user["user_data"]

    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={
            "email": user_data["email"],
            "password": user_data["password"]
        }
    )

    assert response.status_code == 200
    assert "accessToken" in response.json()
    assert "refreshToken" in response.json()
    assert response.json()["user"]["email"] == user_data["email"]


def test_login_with_incorrect_credentials(user_data):
    """Вход с неверным логином и паролем."""

    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={
            "email": user_data["email"],
            "password": "incorrect_password"
        }
    )

    assert response.status_code == 401
