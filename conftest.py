import pytest

from api_client import StellarApi
from helpers import generate_user_data


@pytest.fixture
def api():
    return StellarApi()


@pytest.fixture
def created_user(api):
    """Регистрирует пользователя для тестов, где он нужен как предусловие
    (логин, заказы). Сами тесты регистрации фикстуру не используют.
    После теста удаляет пользователя, чтобы не засорять базу."""
    data = generate_user_data()
    response = api.register(**data)
    token = response.json().get("accessToken")

    yield {"data": data, "response": response, "token": token}

    if token:
        api.delete_user(token)


@pytest.fixture
def two_ingredients(api):
    """Два валидных хеша ингредиентов из живого меню сервиса."""
    response = api.get_ingredients()
    hashes = [item["_id"] for item in response.json()["data"]]
    return hashes[:2]
