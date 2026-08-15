import allure
from helpers import create_ad_request, edit_ad_request, register_user
from data import CREATE_AD_PAYLOAD, EDIT_AD_PAYLOAD
from messages import WRONG_AUTHORIZATION_ERROR, WRONG_AUTHORIZATION_MESSAGE

class TestEditAd:
      
    @allure.title('Проверка успешного редактирования объявления')
    def test_edit_ad_success(self, existing_user, ad_for_delete):
        token = existing_user['access_token'] 

        create_response = create_ad_request(CREATE_AD_PAYLOAD, token)
        created_ad_id = create_response.json()['id']
        ad_for_delete.append(created_ad_id)
        created_at = create_response.json()['createdAt']

        edit_response = edit_ad_request(EDIT_AD_PAYLOAD, token, created_ad_id)
        edit_ad_data = edit_response.json()

        assert edit_response.status_code == 200
        assert edit_ad_data['id'] == created_ad_id
        assert edit_ad_data['name'] == EDIT_AD_PAYLOAD['name']
        assert edit_ad_data['category'] == EDIT_AD_PAYLOAD['category']
        assert edit_ad_data['condition'] == EDIT_AD_PAYLOAD['condition']
        assert edit_ad_data['city'] == EDIT_AD_PAYLOAD['city']
        assert edit_ad_data['description'] == EDIT_AD_PAYLOAD['description']
        assert edit_ad_data['price'] == EDIT_AD_PAYLOAD['price']
        assert edit_ad_data['owner'] == existing_user['id'] 
        assert 'updatedAt' in edit_ad_data
        assert edit_ad_data['createdAt'] == created_at


    @allure.title('Проверка редактирования объявления с токеном другого пользователя')
    def test_edit_ad_wrong_user_failed(self, existing_user):
        first_user_token = existing_user['access_token'] 
        create_response = create_ad_request(CREATE_AD_PAYLOAD, first_user_token)
        create_ad_id = create_response.json()['id']

        second_user_data = register_user()
        second_user_token = second_user_data['access_token']
        edit_response = edit_ad_request(EDIT_AD_PAYLOAD, second_user_token, create_ad_id)
        edit_ad_data = edit_response.json()

        assert edit_response.status_code == 401
        assert edit_ad_data['error'] == WRONG_AUTHORIZATION_ERROR
        assert edit_ad_data['message'] == WRONG_AUTHORIZATION_MESSAGE
