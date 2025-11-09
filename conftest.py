import pytest
import uuid
from helpers.api_client import ApiClient


@pytest.fixture()
def api():
    return ApiClient()


@pytest.fixture()
def unique_user_payload():
    uniq = uuid.uuid4().hex[:8]
    return {
        'email': f'{uniq}@example.com',
        "password": 'P@ssw0rd!',
        'name': f'User{uniq}'
    }


@pytest.fixture()
def create_user(api, unique_user_payload):

    response = api.create_user(unique_user_payload)
    data = response.json()

    token = data.get('accessToken')

    yield unique_user_payload, token

    if token:
        api.delete_user(token)


@pytest.fixture
def ingredients(api):
    response = api.get_ingredients()
    assert response.status_code == 200, 'Не удалось получить ингредиенты'
    data = response.json()
    return data['data']
