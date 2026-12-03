import allure
import pytest


@allure.feature("Логин пользователя")
class TestLogin:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, api, created_user):
        data = created_user["data"]

        response = api.login(data["email"], data["password"])

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["accessToken"]
        assert body["refreshToken"]

    @allure.title("Вход с неверным логином и паролем")
    @pytest.mark.parametrize("wrong_field", ["email", "password"])
    def test_login_wrong_credentials(self, api, created_user, wrong_field):
        data = dict(created_user["data"])
        data[wrong_field] = f"wrong_{data[wrong_field]}"

        response = api.login(data["email"], data["password"])

        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"
