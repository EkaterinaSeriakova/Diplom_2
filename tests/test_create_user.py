import allure
import pytest

from helpers import generate_user_data


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, api):
        data = generate_user_data()

        response = api.register(**data)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert body["user"]["email"] == data["email"]
        assert body["accessToken"]

        # удаляем созданного пользователя, чтобы не засорять базу
        api.delete_user(body["accessToken"])

    @allure.title("Создание уже зарегистрированного пользователя")
    def test_create_existing_user(self, api):
        data = generate_user_data()
        first_response = api.register(**data)
        token = first_response.json().get("accessToken")

        try:
            response = api.register(**data)

            assert response.status_code == 403
            assert response.json()["message"] == "User already exists"
        finally:
            # чистим за собой даже если проверки упадут
            if token:
                api.delete_user(token)

    @allure.title("Создание пользователя без обязательного поля: {field}")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_missing_required_field(self, api, field):
        data = generate_user_data()
        del data[field]

        response = api.register(**data)

        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"
