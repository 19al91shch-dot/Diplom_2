import requests
import pytest

from tests.conftest import BASE_URL



def test_create_unique_user(user_data):
    """Успешное создание уникального пользователя."""

    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=user_data
    )

    try:
        assert response.status_code == 200
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user_data["email"]
    finally:
        if response.status_code == 200:
            requests.delete(
                f"{BASE_URL}/api/auth/user",
                headers={
                    "Authorization": response.json()["accessToken"]
                }
            )


def test_create_existing_user(registered_user):
    """Нельзя зарегистрировать уже существующего пользователя."""

    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=registered_user["user_data"]
    )

    assert response.status_code == 403


@pytest.mark.parametrize("missing_field", ["email", "password", "name"])
def test_create_user_without_required_field(user_data, missing_field):
    """Нельзя зарегистрироваться без обязательного поля."""

    user_data.pop(missing_field)

    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=user_data
    )

    assert response.status_code == 403


