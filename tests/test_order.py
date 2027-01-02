
import requests

from tests.conftest import BASE_URL


def test_create_order_with_authorization(registered_user, ingredients):
    """Создание заказа с ингредиентами при наличии авторизации."""

    response = requests.post(
        f"{BASE_URL}/api/orders",
        json={"ingredients": ingredients[:2]},
        headers={
            "Authorization": registered_user["access_token"]
        }
    )

    assert response.status_code == 200
    assert response.json()["success"] is True


def test_create_order_without_authorization(ingredients):
    """Нельзя создать заказ без авторизации."""

    response = requests.post(
        f"{BASE_URL}/api/orders",
        json={"ingredients": ingredients[:2]}
    )

    assert response.status_code == 401


def test_create_order_without_ingredients(registered_user):
    """Нельзя создать заказ без ингредиентов."""

    response = requests.post(
        f"{BASE_URL}/api/orders",
        json={"ingredients": []},
        headers={
            "Authorization": registered_user["access_token"]
        }
    )

    assert response.status_code == 400


def test_create_order_with_invalid_hash(registered_user):
    """Создание заказа с неверным хешем ингредиента."""

    response = requests.post(
        f"{BASE_URL}/api/orders",
        json={"ingredients": ["invalid_hash"]},
        headers={
            "Authorization": registered_user["access_token"]
        }
    )

    assert response.status_code == 500
