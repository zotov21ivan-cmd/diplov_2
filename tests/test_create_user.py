import pytest
import allure
from helpers.stellarburgers_api import StellarBurgersAPI

@allure.feature('Регистрация пользователя')
@allure.story('API-тесты регистрации и получения данных пользователя')
class TestUserRegistration:

    @allure.title('Успешная регистрация пользователя через API')
    @allure.description(
        'Проверяет успешную регистрацию нового пользователя через API, '
        'а также получение данных зарегистрированного пользователя'
    )
    def test_create_user_success(self, user_cleanup): # api_client удален из аргументов
        api = StellarBurgersAPI()
        with allure.step('Подготовка тестовых данных для регистрации'):
            payload = {
                "email": api.generate_random_email(),
                "password": api.generate_random_password(),
                "name": api.generate_random_name()
            }
        with allure.step('Отправка запроса на регистрацию пользователя'):
            response = api.create_user(payload)
            response_data = response.json()

        if response_data.get("accessToken"):# фикстура которая удалит всех юзеров
            user_cleanup.append(response_data["accessToken"])

        with allure.step('Проверка статуса ответа и успешности операции'):
            assert response.status_code == 200, \
                f"Ожидался код 200, получен {response.status_code}. Ответ: {response.text}"
            assert response_data.get("success") is True

        with allure.step('Проверка наличия обязательных полей в ответе'):
            assert "user" in response_data
            assert "accessToken" in response_data
            assert "refreshToken" in response_data

    