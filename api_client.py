import requests
import allure

BASE_URL = "https://stellarburgers.education-services.ru/api"


class StellarApi:

    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url

    @allure.step("POST /api/auth/register — регистрация пользователя")
    def register(self, email=None, password=None, name=None):
        payload = {}
        if email is not None:
            payload["email"] = email
        if password is not None:
            payload["password"] = password
        if name is not None:
            payload["name"] = name
        return requests.post(f"{self.base_url}/auth/register", json=payload)


    @allure.step("POST /api/auth/login — логин пользователя")
    def login(self, email, password):
        return requests.post(
            f"{self.base_url}/auth/login",
            json={"email": email, "password": password},
        )

    @allure.step("GET /api/ingredients — получение списка ингредиентов")
    def get_ingredients(self):
        return requests.get(f"{self.base_url}/ingredients")

    @allure.step("POST /api/orders — создание заказа")
    def create_order(self, ingredients, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.post(
            f"{self.base_url}/orders",
            json={"ingredients": ingredients},
            headers=headers,
        )

    @allure.step("DELETE /api/auth/user — удаление пользователя")
    def delete_user(self, token):
        return requests.delete(
            f"{self.base_url}/auth/user",
            headers={"Authorization": token},
        )
