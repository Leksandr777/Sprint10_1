import allure
from helpers import create_ad_request, delete_ad_request
from data import CREATE_AD_PAYLOAD
from messages import SUCSESS_DELETE_MESSAGE

class TestDeleteAd:

    @allure.title('Проверка успешного удаления объявления')
    def test_delete_ad_success(self, existing_user):
        token = existing_user['access_token'] 
        create_response = create_ad_request(CREATE_AD_PAYLOAD, token)
        order_id = create_response.json()['id']

        delete_response = delete_ad_request(token, order_id)
        delete_response_data = delete_response.json()

        assert delete_response.status_code == 200
        assert delete_response_data['message'] == SUCSESS_DELETE_MESSAGE
