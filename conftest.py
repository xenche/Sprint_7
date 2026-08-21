import pytest
import random
import string

import requests


def generate_random_string(length=10):
    """Генерирует случайную строку из букв нижнего регистра."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def register_new_courier_and_return_login_password():
    """
    Метод регистрации нового курьера возвращает список из логина и пароля.
    Если регистрация не удалась, возвращает пустой список.
    """
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    #response = ApiCourier.create_courier(login, password, first_name)
    response = requests.post('https://qa-scooter.education-services.ru/api/v1/courier', json=payload)

    if response.status_code == 201:
        return [login, password, first_name]

    return []


def get_order_payload(color=None):
    """
    Вспомогательная функция для генерации данных заказа.

    :param color: Список цветов заказа (BLACK, GREY) или None
    :return: Словарь с данными заказа
    """
    first_name = generate_random_string(5)
    last_name = generate_random_string(5)
    address = generate_random_string(10)
    metro_station = random.randint(1, 200)
    phone = generate_random_string(10)
    rent_time = random.randint(1, 10)
    delivery_date = "2026-09-01T12:00:00.000Z"
    comment = generate_random_string(10)

    payload = {
        "firstName": first_name,
        "lastName": last_name,
        "address": address,
        "metroStation": str(metro_station),
        "phone": phone,
        "rentTime": rent_time,
        "deliveryDate": delivery_date,
        "comment": comment
    }

    if color:
        payload["color"] = color

    return payload


@pytest.fixture
def new_courier():
    """Фикстура для создания нового курьера."""
    credentials = register_new_courier_and_return_login_password()
    return {
        "login": credentials[0],
        "password": credentials[1],
        "firstName": credentials[2]
    }
