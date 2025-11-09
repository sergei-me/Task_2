import requests
from helpers.urls import register_url, login_url, user_url, orders_url, ingredients_url

class ApiClient:

    def create_user(self, payload):
        return requests.post(register_url, json=payload)

    def login_user(self, payload):
        return requests.post(login_url, json=payload)

    def delete_user(self, token):
        return requests.delete(user_url, headers={"Authorization": token})

    def get_user(self, token):
        return requests.get(user_url, headers={"Authorization": token})

    def update_user(self, payload, token=None):
        headers = {}
        if token:
            headers['Authorization'] = token

        return requests.patch(user_url, json=payload, headers=headers)

    def create_order(self, ingredient_ids, token=None):
        headers = {}
        if token:
            headers['Authorization'] = token

        payload = {'ingredients': ingredient_ids}
        return requests.post(orders_url, json=payload, headers=headers)
    
    def get_ingredients(self):
        return requests.get(ingredients_url)

    def get_orders(self, token=None):
        headers = {"Authorization": token} if token else None
        return requests.get(orders_url, headers=headers)
