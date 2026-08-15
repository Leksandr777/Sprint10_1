import allure
import requests
from urls import BASE_URL
from utils import generate_email, generate_password

@allure.step('Данные для нового  пользователя')
def generate_new_user_data():
    email = generate_email()
    password = generate_password()

    payload = {
        "email": email,
        "password": password,
        "submitPassword": password
    }

    return payload

@allure.step('Запрос на создание пользователя')
def register_user_request(payload):
    headers = {
        'Content-Type': 'application/json'
    }
    response = requests.post(f'{BASE_URL}api/signup', json=payload, headers=headers)
    return response

@allure.step('Создание нового пользователя')
def register_user():
    user_data = {}
    payload = generate_new_user_data()

    register_user_response = register_user_request(payload)

    user_data['email'] = payload['email']
    user_data['password'] = payload['password']
    user_data['submitPassword'] = payload['submitPassword']
    user_data['access_token'] = register_user_response.json()['access_token']['access_token']
    user_data['id'] = register_user_response.json()['user']['id']

    return user_data



@allure.step('Запрос на авторизацию пользователя')
def login_user_request(payload):
    headers = {
        'Content-Type': 'application/json'
    }
    response = requests.post(f'{BASE_URL}/api/signin', json=payload, headers=headers)

    return response

@allure.step('Запрос на создание объявления')
def create_ad_request(payload, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    
    multipart_payload = {key: (None, str(value)) for key, value in payload.items()}
    response = requests.post(f'{BASE_URL}/api/create-listing', files=multipart_payload, headers=headers)

    return response

@allure.step('Запрос на редактирование объявления')
def edit_ad_request(payload, token, order_id):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    
    multipart_payload = {key: (None, str(value)) for key, value in payload.items()}
    response = requests.patch(f'{BASE_URL}/api/update-offer/{order_id}', files=multipart_payload, headers=headers)

    return response

@allure.step('Запрос на удаление объявления')
def delete_ad_request(token, order_id):
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {token}'
    }
    response = requests.delete(f'{BASE_URL}/api/listings/{order_id}', headers=headers)

    return response
