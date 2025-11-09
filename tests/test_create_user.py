import allure

class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user(self, api, unique_user_payload):
        payload = unique_user_payload.copy()

        with allure.step('Отправляем запрос на создание пользователя'):
            response = api.create_user(payload)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 200, f'Ожидался 200, получен {response.status_code}'

        with allure.step('Проверяем содержание ответа'):
            assert data.get('success') is True, 'Пользователь не был создан'
            assert data.get('user', {}).get("email") == payload['email'], 'Email в ответе не совпадает'
            assert 'accessToken' in data, 'В ответе нет accessToken'
    
    
    @allure.title('Создание уже зарегистрированного пользователя')
    def test_create_existing_user(self, api, unique_user_payload):
        payload = unique_user_payload.copy()

        with allure.step('Создаем пользователя первый раз'):
            response1 = api.create_user(payload)
            assert response1.status_code == 200

        with allure.step('Создаем того же пользователя снова'):
            response2 = api.create_user(payload)
            data = response2.json()

        with allure.step('Проверяем статус ответа'):
            assert response2.status_code == 403, f"Ожидался 403, получен {response2.status_code}"

        with allure.step("Проверяем содержание ответа"):
            assert data.get('success') is False, 'Пользователь был создан'
            assert 'already' in data.get('message', '').lower(), 'Сообщение должно содержать информацию о существующем пользователе'


    @allure.title('Создание пользователя с пропуском обязательного поля')
    def test_create_user_missing_field(self, api, unique_user_payload):
        payload = unique_user_payload.copy()
        payload['name'] = ''

        with allure.step('Отправляем запрос на создание пользователя с пустым полем "имя"'):
            response = api.create_user(payload)
            data = response.json()

        with allure.step('Проверяем статус ответа'):
            assert response.status_code == 403, f'Ожидался 403, получен {response.status_code}'

        with allure.step('Проверяем содержание ответа'):
            assert data.get('success') is False, 'Пользователь был создан'
            assert 'required' in data.get('message', '').lower(), 'Сообщение должно содержать информацию об обязательных полях'
