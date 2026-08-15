import allure
from helpers import register_user_request, generate_new_user_data
from messages import EMAIL_ALREADY_EXIST_ERROR

class TestRegisterUser:

    @allure.title('Проверка успешной регистрации пользователя')
    def test_register_user_success(self):
        payload = generate_new_user_data()
        response = register_user_request(payload)
        response_data = response.json()

        assert response.status_code == 201
        assert 'access_token' in response_data
        assert 'id' in response_data['user']
        assert 'name' in response_data['user']
        assert 'email' in response_data['user']
        assert response_data['user']['email'] == payload['email']

    @allure.title('Проверка создания пользователя с существующими в системе данными')
    def test_register_user_with_existing_data(self, existing_user):

        payload = {
            'email': existing_user['email'],
            'password': existing_user['password'],
            'submitPassword': existing_user['submitPassword']
        }

        response = register_user_request(payload)
        response_data = response.json()

        assert response.status_code == 400
        assert response_data['message'] == EMAIL_ALREADY_EXIST_ERROR 
