import allure
from helpers import login_user_request

class TestLoginUser:
    
    @allure.title('Проверка успешной авторизации пользователя')
    def test_login_user_success(self, existing_user):
        payload = {
            'email': existing_user['email'],
            'password': existing_user['password']
        }

        response = login_user_request(payload)
        response_data = response.json()

        assert response.status_code == 201
        assert 'token' in response_data
        assert 'id' in response_data['user']
        assert 'name' in response_data['user']
        assert 'email' in response_data['user']
        assert response_data['user']['email'] == payload['email']
