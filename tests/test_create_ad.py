import allure
from helpers import create_ad_request
from data import CREATE_AD_PAYLOAD

class TestCreateAd:
      
    @allure.title('Проверка успешного создания объявления')
    def test_create_ad_success(self, existing_user, ad_for_delete):
        payload = CREATE_AD_PAYLOAD
        token = existing_user['access_token'] 

        response = create_ad_request(payload, token)
        response_data = response.json()

        ad_id = response_data['id']
        ad_for_delete.append(ad_id)
    
        assert response.status_code == 201
        assert 'id' in response_data
        assert response_data['name'] == payload['name']
        assert response_data['category'] == payload['category']
        assert response_data['condition'] == payload['condition']
        assert response_data['city'] == payload['city']
        assert response_data['description'] == payload['description']
        assert response_data['price'] == payload['price']
        assert response_data['owner'] == existing_user['id'] 
        assert 'updatedAt' in response_data
        assert 'createdAt' in response_data

