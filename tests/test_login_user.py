import allure
import pytest

class TestLoginUser:

    @allure.title('Логин существующим пользователем')
    def test_login_existing_user(self, api, unique_user_payload):
        payload = unique_user_payload.copy()

        with allure.step('Отправляем запрос на создание пользователя'):
            response_create = api.create_user(payload)
            assert response_create.status_code == 200, f'Не удалось создать пользователя, статус {response_create.status_code}'
        
        with allure.step('Отправляем запрос на авторизацию'):
            login_payload = {
                'email': payload['email'],
                'password': payload['password']
            }
            response = api.login_user(login_payload)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 200, f'Ожидался 200, получен {response.status_code}'

        with allure.step('Проверяем содержание ответа'):
            assert data.get('success') is True, 'Пользователь не был аторизован'
            assert data.get('user', {}).get("email") == payload['email'], 'Email в ответе не совпадает'
            assert 'accessToken' in data, 'В ответе нет accessToken'
            assert 'refreshToken' in data, 'В ответе нет refreshToken'

    
    @allure.title('Логин с неверным логином и паролем')
    @pytest.mark.parametrize('login_payload',
        [
            {'email': 'wrong@example.com', 'password': 'ValidPass123!'},   # неправильный email
            {'email': 'notexisting@example.com', 'password': 'WrongPass'}, # вообще несуществующий пользователь
            {'email': None, 'password': 'ValidPass123!'},                 # email None
            {'email': '', 'password': 'ValidPass123!'},                   # пустой email
            {'email': 'valid@example.com', 'password': 'WrongPass'},     # неправильный пароль
        ]
    )
    def test_login_invalid_field_user(self, api, unique_user_payload, login_payload):
        payload = unique_user_payload.copy()

        with allure.step('Отправляем запрос на создание пользователя'):
            response_create = api.create_user(payload)
            assert response_create.status_code == 200, f'Не удалось создать пользователя, статус {response_create.status_code}'
        
        with allure.step('Отправляем запрос на авторизацию c ошибочным полем'):
            response = api.login_user(login_payload)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code in [401, 403], f'Ожидался 401 или 403, получен {response.status_code}'

        with allure.step('Проверяем содержание ответа'):
            assert data.get('success') is False
            assert 'incorrect' in data.get('message', '').lower()
