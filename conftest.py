import pytest
from helpers import register_user, delete_ad_request

@pytest.fixture(scope="function")
def existing_user():
    user_data = register_user()
    
    yield user_data

@pytest.fixture(scope="function")
def ad_for_delete(existing_user):
    token = existing_user['access_token']
    ad_ids = []
    yield ad_ids

    for ad_id in ad_ids:
        try:
            delete_ad_request(token, ad_id)
        except Exception as e:
            print(f"Не удалось удалить заказ {ad_id}: {e}")
