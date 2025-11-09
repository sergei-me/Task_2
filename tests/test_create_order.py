import allure
import random
import string

def random_id(length=24):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

class TestCreateOrder:

    @allure.title('Создание заказа авторизованным пользователем')
    def test_create_order_authorized_user(self, api, create_user, ingredients):
    # этот же тест на пункт задания "создание заказа с ингредиентами"
        user_data, token = create_user
        
        ingredient_ids = [ingredients[0]['_id'], ingredients[1]['_id']]

        with allure.step('Отправляем запрос на создание заказа с авторизацией'):
            response = api.create_order(ingredient_ids, token)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        with allure.step('Проверяем тело ответа'):
            assert data.get('success') is True, 'success должно быть True'
            assert data.get('order', {}).get('number'), 'Номер заказа не вернулся'
            assert data.get('name'), 'Название заказа отсутствует'

    @allure.title('Создание заказа неавторизованным пользователем')
    def test_create_order_unauthorized_user(self, api, ingredients):
        ingredient_ids = [ingredients[0]['_id'], ingredients[1]['_id']]

        with allure.step('Отправляем запрос на создание заказа с авторизацией'):
            response = api.create_order(ingredient_ids)
            print(response.request.headers)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 401, f"Ожидался 401, получен {response.status_code}"
        # Тест падает, так как сервер разрешает неавторизованному пользователю делать заказ.
        # В докементации сказано, что "Только авторизованные пользователи могут делать заказы". Это баг.

        with allure.step('Проверяем тело ответа'):
            assert "message" in data, 'Сообщение об ошибке должно быть в ответе'
            # в документации не указано тело ответа на запрос на создание заказа неавторизованным пользователем


    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients(self, api, create_user):
        user_data, token = create_user
        
        ingredient_ids = []

        with allure.step('Отправляем запрос на создание заказа'):
            response = api.create_order(ingredient_ids, token)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 400, f"Ожидался 400, получен {response.status_code}"

        with allure.step('Проверяем тело ответа'):
            assert data.get('success') is False, 'success должно быть False'
            assert data.get('message') == 'Ingredient ids must be provided', 'текст сообщения другой'

    @allure.title('Создание заказа с невалидным хешем ингредиентов')
    def test_create_order_with_unvalid_ingredients(self, api, create_user):
        user_data, token = create_user
        
        ingredient_ids = [random_id()]

        with allure.step('Отправляем запрос на создание заказа'):
            response = api.create_order(ingredient_ids, token)

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 500, f"Ожидался 500, получен {response.status_code}"

        with allure.step('Проверяем тело ответа'):
            assert "Internal Server Error" in response.text, "Ожидалось сообщение об ошибке в теле ответа"
