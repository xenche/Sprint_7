import allure
import pytest
from api_methods.api_order import ApiOrder
from conftest import get_order_payload


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета - статус 201")
    @allure.description("Проверка: можно создать заказ с любым цветом, с обоими цветами или без цвета - статус код 201")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_colors(self, color):
        payload = get_order_payload(color=color)
        response = ApiOrder.create_order(payload)
        assert response.status_code == 201, f"Ожидался статус 201, получен {response.status_code}"

    @allure.title("Создание заказа - есть track в ответе")
    @allure.description("Проверка: при создании заказа в ответе есть track")
    def test_create_order_return_track(self):
        payload = get_order_payload()
        response = ApiOrder.create_order(payload)
        assert "track" in response.json(), "Тело ответа должно содержать track"


class TestGetOrdersList:
    
    @allure.title("Получение списка заказов")
    @allure.description("Проверка: в тело ответа возвращается список заказов")
    def test_get_orders_list_returns_orders(self):
        response = ApiOrder.get_orders_list()
        assert response.status_code == 200, f"Ожидался статус 200, получен {response.status_code}"
        assert "orders" in response.json(), "Ответ должен содержать поле 'orders'"
