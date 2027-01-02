import pytest
import requests
import uuid

BASE_URL = "https://stellarburgers.education-services.ru"


@pytest.fixture
def user_data():
    """Генерирует уникальные данные пользователя."""
    unique_id = uuid.uuid4().hex[:10]

    return {
        "email": f"test_{unique_id}@yandex.ru",
        "password": f"password_{unique_id}",
        "name": f"TestUser_{unique_id}"
    }


@pytest.fixture
def registered_user(user_data):
    """Создаёт пользователя и удаляет его после теста."""

    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=user_data
    )

    assert response.status_code == 200, (
        f"Не удалось создать пользователя: {response.text}"
    )

    access_token = response.json()["accessToken"]

    yield {
        "user_data": user_data,
        "access_token": access_token
    }

    requests.delete(
        f"{BASE_URL}/api/auth/user",
        headers={"Authorization": access_token}
    )



@pytest.fixture
def ingredients():
    """Получает список действительных ингредиентов."""

    response = requests.get(f"{BASE_URL}/api/ingredients")

    assert response.status_code == 200

    ingredients_list = response.json()["data"]

    assert len(ingredients_list) > 0

    return [ingredient["_id"] for ingredient in ingredients_list]    