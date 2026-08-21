import requests
from data.urls import BASE_URL


class ApiOrder:
  
    @staticmethod
    def create_order(payload):
        return requests.post(f'{BASE_URL}/orders', json=payload)

    @staticmethod
    def get_orders_list(params=None):
        return requests.get(f'{BASE_URL}/orders', params=params)
