import allure

class TestUpdateUser:

    @allure.title('Изменение данных пользователя с авторизацией')
    def test_update_user_data_authorized(self, api, create_user):
        user_data, token = create_user
        
        new_data = {
            'email': f'updated_{user_data['email']}',
            'name': f'Updated{user_data['name']}'
        }

        with allure.step('Отправляем запрос на изменение данных с токеном'):
            response = api.update_user(new_data, token)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        with allure.step('Проверяем, что данные обновились'):
            assert data.get('success') is True
            assert data.get('user', {}).get('email') == new_data['email'], 'Email не обновился'
            assert data.get('user', {}).get('name') == new_data['name'], 'Имя не обновилось'


    @allure.title('Изменение данных пользователя без авторизации')
    def test_update_user_data_unauthorized(self, api, create_user):
        user_data, token = create_user
        
        new_data = {
            'email': f"updated_{user_data['email']}",
            'name': f"Updated{user_data['name']}"
        }

        with allure.step('Отправляем запрос на изменение данных без токена'):
            response = api.update_user(new_data, token=None)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code in [401, 403] , f'Ожидался 401 или 403, получен {response.status_code}'

        with allure.step('Проверяем содержание ответа'):
            assert data.get('success') is False
            assert 'should be authorised' in data.get('message', '').lower()
