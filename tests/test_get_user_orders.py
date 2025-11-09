import allure

class TestGetUserOrders:

    @allure.title('Получение заказов конкретного авторизованного пользователя')
    def test_get_authorized_user_orders(self, api, create_user):
        user_data, token = create_user

        with allure.step('Отправляем запрос на получение заказов пользователя с авторизацией'):
            response = api.get_orders(token)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 200, f'Ожидался 200, получен {response.status_code}'

        with allure.step('Проверяем содержание ответа'):
            assert data.get('success') is True
            assert 'orders' in data
        for order in data['orders']:
            assert 'id' in order
            assert 'ingredients' in order


    @allure.title('Получение заказов конкретного неавторизованного пользователя')
    def test_get_unauthorized_user_orders(self, api):
        
        with allure.step('Отправляем запрос на получение заказов пользователя без авторизации'):
            response = api.get_orders()
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 401, f'Ожидался 401, получен {response.status_code}'

        with allure.step('Проверяем содержание ответа'):
            assert data.get('success') is False
            assert 'should be authorised'in data.get('message', '').lower(), 'Сообщение должно содержать информацию об необходимости авторизации'

