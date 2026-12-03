import allure
import pytest

from helpers import generate_user_data


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, created_user):
        response = created_user["response"]

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["user"]["email"] == created_user["data"]["email"]
        assert body["accessToken"]

    @allure.title("Создание уже зарегистрированного пользователя")
    def test_create_existing_user(self, api, created_user):
        data = created_user["data"]

        response = api.register(data["email"], data["password"], data["name"])

        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля: {field}")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_missing_required_field(self, api, field):
        data = generate_user_data()
        del data[field]

        response = api.register(**data)

        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"
