#POST /api/v1/courier

import requests
import random as r
import allure
from urls import TestAPI_URL
from data import TestData
from courier_login_info_creation import LoginInfoCreation


@allure.title ('Проверка кода ответа создания нового курьера')
@allure.step ('Отправка запроса для проверки ответа при создании курьера')
def test_courier_creation_all_fields_status_code_201(cleanup_courier):
    courier_data = {
            "login": LoginInfoCreation.login_create(),
            "password": LoginInfoCreation.password_create(),
            "firstName": "Evgeny"
    }
    response = requests.post (TestAPI_URL.courier_creation_api, data = courier_data)
    assert response.status_code == 201
    

@allure.title ('Проверка текста ответа создания нового курьера')
@allure.step ('Отправка запроса для проверки текста ответа при создании нового курьера')
def test_courier_creation_all_fields_response_success(cleanup_courier):
    courier_data = {
            "login": LoginInfoCreation.login_create(),
            "password": LoginInfoCreation.password_create(),
            "firstName": "Evgeny"
    }
    response = requests.post (TestAPI_URL.courier_creation_api, data = courier_data)

    assert response.json()['ok'] == True

@allure.title ('Повторное создание уже созданного курьера')
@allure.step ('Отправка запроса для проверки ошибки при создании уже существующего курьера')
def test_same_courier_creation_error():
    courier_data = TestData.existing_courier
    response = requests.post (TestAPI_URL.courier_creation_api, data = courier_data)
    assert response.status_code == 409

@allure.title ('Проверка кода ответа при создании курьера без обязательного поля пароль')
@allure.step ('Отправка запроса для проверки ошибки при отсутствии пароля')
def test_missing_password_status_code_400():
     courier_data = TestData.courier_create_no_password
     response = requests.post (TestAPI_URL.courier_creation_api, data = courier_data)
     assert response.status_code == 400

@allure.title ('Проверка кода ответа при создании курьера без обязательного поля логин')
@allure.step ('Отправка запроса для проверки ошибки при отсутствии логина')
def test_missing_login_status_code_400():
     courier_data = TestData.courier_create_no_login
     response = requests.post (TestAPI_URL.courier_creation_api, data = courier_data)
     assert response.status_code == 400
    
@allure.title ('Проверка кода ответа при создании курьера с уже существующим логином без поля имя')
@allure.step ('Отправка запроса для проверки ошибки при создании уже существующего курьера без поля имя')
def test_same_login_registration_error_409():
     courier_data = TestData.existing_courier_creation
     response = requests.post (TestAPI_URL.courier_creation_api, data = courier_data)
     assert response.status_code == 409

@allure.title ('Проверка кода ответа при создании нового курьера без поля имени')
@allure.step ('Отправка запроса для проверки кода ответа без отправки имени')
def test_courier_creation_two_required_fields_status_code_201(cleanup_courier):
    courier_data = courier_data = {
            "login": LoginInfoCreation.login_create(),
            "password": LoginInfoCreation.password_create()
    }
    response = requests.post (TestAPI_URL.courier_creation_api, data = courier_data)

    assert response.status_code == 201