#POST /api/v1/courier/login

import requests
import allure

@allure.title ('Проверка авторизации созданного курьера')
def test_courier_login_status_code_200():
    courier_data = {
            "login": "stepka",
            "password": "Mitrofan"
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier/login', data = courier_data)
    assert response.status_code == 200

@allure.title ('Проверка возврата в ответе id при успешном логине')
def test_courier_login_success_message_has_id():
    courier_data = {
            "login": "stepka",
            "password": "Mitrofan"
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier/login', data = courier_data)
    assert response.json()['id']

@allure.title ('Проверка статуса ответа при залогине несуществующим курьером')
def test_non_existing_courier_error_404():
    courier_data = {
            "login": "micha0001234",
            "password": "qwer1234"
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier/login', data = courier_data)
    assert response.status_code == 404

@allure.title ('Проверка текста ответа при залогине несуществующим курьером')
def test_non_existing_courier_error_text():
    courier_data = {
            "login": "micha0001234",
            "password": "qwer1234"
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier/login', data = courier_data)
    assert response.json()['message'] == "Учетная запись не найдена"

@allure.title ('Проверка статуса ответа при передаче логина без пароля')
def test_login_without_user_login_error_400():
    courier_data = {
            "login": None,
            "password": "qwe1234"
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier/login', data = courier_data)
    assert response.status_code == 400

@allure.title ('Проверка статуса ответа при передаче пароля без логина')
def test_login_without_password_error_504():
    courier_data = {
            "login": "micha0001234",
            "password": None
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier/login', data = courier_data)
    assert response.status_code == 504

@allure.title ('Проверка текста ответа непередаче обязательного параметра при залогине')
def test_login_without_required_field_text():
    courier_data = {
            "login": None,
            "password": "qwer1234"
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier/login', data = courier_data)
    assert response.json()['message'] == "Недостаточно данных для входа"