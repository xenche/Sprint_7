import requests
from data.urls import BASE_URL
from conftest import generate_random_string


class ApiCourier:

    @staticmethod
    def create_courier(login=None, password=None, first_name=None):
        payload = {
            "login": login if login is not None else generate_random_string(10),
            "password": password if password is not None else generate_random_string(10),
            "firstName": first_name if first_name is not None else generate_random_string(10)
        }
        return requests.post(f'{BASE_URL}/courier', json=payload)

    @staticmethod
    def login_courier(login, password):
        payload = {
            "login": login,
            "password": password
        }
        return requests.post(f'{BASE_URL}/courier/login', json=payload)

    @staticmethod
    def delete_courier(login, password):
        payload = {
            "login": login,
            "password": password
        }
        return requests.delete(f'{BASE_URL}/courier', json=payload)
