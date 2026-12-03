import allure
import pytest


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, api, created_user, two_ingredients):
        response = api.create_order(two_ingredients, token=created_user["token"])

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert isinstance(body["order"]["number"], int)

    # ОЖИДАНИЯ НИЖЕ СВЕРИТЬ С ДОКУМЕНТАЦИЕЙ — см. примечание в конце
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, api, two_ingredients):
        response = api.create_order(two_ingredients)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, api, created_user):
        response = api.create_order([], token=created_user["token"])

        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_hash(self, api, created_user):
        response = api.create_order(["invalid_hash_123"], token=created_user["token"])

        assert response.status_code == 500
