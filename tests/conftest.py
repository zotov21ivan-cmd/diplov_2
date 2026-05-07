import pytest
import allure

from helpers.stellarburgers_api import StellarBurgersAPI

@pytest.fixture(scope="function")
def api_client():
    client = StellarBurgersAPI()
    yield client
    client.teardown()

@pytest.fixture
def registered_user(api_client: StellarBurgersAPI):
    with allure.step('Создание тестового пользователя'):
        payload = {
            "email": api_client.generate_random_email(),
            "password": "strongpassword123",
            "name": "TestUser"
        }
        api_client.create_user(payload)

    with allure.step('Авторизация пользователя и получение токена'):
        login_response = api_client.login_user({
            "email": payload['email'],
            "password": "strongpassword123"
        })
        data = login_response.json()
        token = data.get('accessToken') 
    yield {
        "token": token,
        "email": payload['email'],
        "password": payload['password']
    }
    if token:
        with allure.step('Удаление тестового пользователя в конце теста'):
            api_client.delete_user(token)
            
@pytest.fixture #фикстуры для удаление фсех пользователей
def user_cleanup(api_client):
    users_to_delete = []
    yield users_to_delete 
        
    for token in users_to_delete:
        with allure.step('Удаление тестового пользователя после теста'):
            api_client.delete_user(token)