import allure
import pytest
import requests
from data.urls import BASE_URL
from api_methods.api_courier import ApiCourier
from conftest import generate_random_string, register_new_courier_and_return_login_password


class TestCreateCourier:

    @allure.title("Создание курьера - статус 201")
    @allure.description("Проверка: курьера можно создать, статус код 201")
    def test_create_courier_success_status_201(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        response = ApiCourier.create_courier(login, password, first_name)
        assert response.status_code == 201, f"Ожидался статус 201, получен {response.status_code}"
        ApiCourier.delete_courier(login, password)

    @allure.title("Создание курьера - 'ok': True")
    @allure.description("Проверка: курьера можно создать, в ответе приходит 'ok': True")
    def test_create_courier_success_return_ok(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        response = ApiCourier.create_courier(login, password, first_name)
        assert response.json() == {"ok": True}, "Ожидался ответ {'ok': True}"
        ApiCourier.delete_courier(login, password)

    @allure.title("Создание двух одинаковых курьеров - статус 409")
    @allure.description("Проверка: нельзя создать двух одинаковых курьеров, статус код 409")
    def test_create_two_identical_couriers(self):
        credentials = register_new_courier_and_return_login_password()
        login = credentials[0]
        password = credentials[1]
        first_name = credentials[2]
        response2 = ApiCourier.create_courier(login, password, first_name)
        assert response2.status_code == 409, "Ожидался статус 409 Conflict"
        assert response2.json() == {"code":409,"message":"Этот логин уже используется. Попробуйте другой."}, 'Ожидался ответ {"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'
        ApiCourier.delete_courier(login, password)

    @allure.title("Создание курьера без логина - статус 400")
    @allure.description("Проверка: чтобы создать курьера, нужно передать все обязательные поля, проверка без логина - статус код 400")
    def test_create_courier_without_login(self):
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {
            "password": password,
            "firstName": first_name
        }
        response = requests.post(f'{BASE_URL}/courier', json=payload)
        assert response.status_code == 400, "Ожидался статус 400 Bad Request"
        assert response.json() == {"code":400,"message":"Недостаточно данных для создания учетной записи"}, 'Ожидался ответ {"code":400,"message":"Недостаточно данных для создания учетной записи"}'

    @allure.title("Создание курьера без пароля - статус 400")
    @allure.description("Проверка: чтобы создать курьера, нужно передать все обязательные поля, проверка без пароля - статус код 400")
    def test_create_courier_without_password(self):
        login = generate_random_string(10)
        first_name = generate_random_string(10)
        payload = {
            "login": login,
            "firstName": first_name
        }
        response = requests.post(f'{BASE_URL}/courier', json=payload)
        assert response.status_code == 400, "Ожидался статус 400 Bad Request"
        assert response.json() == {"code":400,"message":"Недостаточно данных для создания учетной записи"}, 'Ожидался ответ {"code":400,"message":"Недостаточно данных для создания учетной записи"}'

    @allure.title("Создание курьера с существующим логином - статус 409")
    @allure.description("Проверка: если создать пользователя с логином, который уже есть - статус код 409")
    def test_create_courier_with_existing_login(self):
        credentials = register_new_courier_and_return_login_password()
        existing_login = credentials[0]
        existing_password = credentials[1]
        response2 = ApiCourier.create_courier(login=existing_login)
        assert response2.status_code == 409, "Ожидался статус 409 Conflict"
        assert response2.json() == {"code":409,"message":"Этот логин уже используется. Попробуйте другой."}, 'Ожидался ответ {"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'
        ApiCourier.delete_courier(existing_login, existing_password)


class TestCourierLogin:

    @allure.title("Авторизация курьера - статус 200")
    @allure.description("Проверка: курьер может авторизоваться - статус код 200")
    def test_courier_login_success(self, new_courier):
        response = ApiCourier.login_courier(new_courier["login"], new_courier["password"])
        assert response.status_code == 200, f"Ожидался статус 200, получен {response.status_code}"
        ApiCourier.delete_courier(new_courier["login"], new_courier["password"])

    @allure.title("Авторизация курьера - id в ответе")
    @allure.description("Проверка: курьер может авторизоваться - есть id в ответе")
    def test_courier_login_success_with_id(self, new_courier):
        response = ApiCourier.login_courier(new_courier["login"], new_courier["password"])
        assert "id" in response.json(), "Ожидался id в ответе"
        ApiCourier.delete_courier(new_courier["login"], new_courier["password"])

    @allure.title("Авторизация курьера без логина - статус 400")
    @allure.description("Проверка: для авторизации нужно передать все обязательные поля, без логина - статус код 400")
    def test_login_requires_all_fields_without_login(self):
        response = requests.post(f'{BASE_URL}/courier/login', json={"password": "test"})
        assert response.status_code == 400, "Ожидался статус 400 Bad Request"
        assert response.json() == {"code":400,"message":"Недостаточно данных для входа"}, 'Ожидался ответ {"code":400,"message":"Недостаточно данных для входа"}'

    @allure.title("Авторизация курьера без пароля - статус 400")
    @allure.description("Проверка: для авторизации нужно передать все обязательные поля, без пароля - статус код 400")
    @pytest.mark.skip(reason="504 Gateway Timeout")
    def test_login_requires_all_fields_without_password(self):
        response = requests.post(f'{BASE_URL}/courier/login', json={"login": "test"})
        assert response.status_code == 400, "Ожидался статус 400 Bad Request"
        assert response.json() == {"code":400,"message":"Недостаточно данных для входа"}, 'Ожидался ответ {"code":400,"message":"Недостаточно данных для входа"}'

    @allure.title("Авторизация курьера с неправильным паролем - статус 404")
    @allure.description("Проверка: если неправльно указать пароль - статус код 404")
    def test_login_with_wrong_password(self, new_courier):
        response = ApiCourier.login_courier(new_courier["login"], "wrong_password")
        assert response.status_code == 404, "Ожидался статус 404 Not Found"
        assert response.json() == {"code":404,"message":"Учетная запись не найдена"}, 'Ожидался ответ {"code":404,"message":"Учетная запись не найдена"}'
        ApiCourier.delete_courier(new_courier["login"], new_courier["password"])

    @allure.title("Авторизация курьера с неправильным логином - статус 404")
    @allure.description("Проверка: если неправльно указать логин - статус код 404")
    def test_login_with_wrong_login(self, new_courier):
        response = ApiCourier.login_courier("nonexistent_login", new_courier["password"])
        assert response.status_code == 404, "Ожидался статус 404 Not Found"
        assert response.json() == {"code":404,"message":"Учетная запись не найдена"}, 'Ожидался ответ {"code":404,"message":"Учетная запись не найдена"}'
        ApiCourier.delete_courier(new_courier["login"], new_courier["password"])
 
    @allure.title("Авторизация курьера с несуществующим пользователем - статус 404")
    @allure.description("Проверка: если несуществующие логин и пароль - статус код 404")
    def test_login_nonexistent_user(self):
        response = ApiCourier.login_courier(generate_random_string(10), generate_random_string(10))
        assert response.status_code == 404, "Ожидался статус 404 Not Found"
        assert response.json() == {"code":404,"message":"Учетная запись не найдена"}, 'Ожидался ответ {"code":404,"message":"Учетная запись не найдена"}'
