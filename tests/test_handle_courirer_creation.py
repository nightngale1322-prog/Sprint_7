#POST /api/v1/courier

import requests
import random as r
import allure

@allure.title ('Проверка кода ответа создания нового курьера')
def test_courier_creation_all_fields_status_code_201(cleanup_courier):
    login = login = f"{r.choice(['stepan', 'evdokim', 'evgeny', 'pavel', 'timofey', 'andrey'])}_{r.randint(1000, 9999)}"
    password = str(r.randint(10000000,99999999))
    courier_data = {
            "login": login,
            "password": password,
            "firstName": 'Pavlusha'
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier', data = courier_data)

    assert response.status_code == 201
    

@allure.title ('Проверка текста ответа создания нового курьера')
def test_courier_creation_all_fields_response_success(cleanup_courier):
    login = login = f"{r.choice(['stepan', 'evdokim', 'evgeny', 'pavel', 'timofey', 'andrey'])}_{r.randint(1000, 9999)}"
    password = str(r.randint(10000000,99999999))
    courier_data = {
            "login": login,
            "password": password,
            "firstName": 'Pavlusha'
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier', data = courier_data)

    assert response.json()['ok'] == True

@allure.title ('Повторное создание уже созданного курьера')
def test_same_courier_creation_error():
    courier_data = {
            "login": "stepka",
            "password": "Mitrofan",
            "firstName": "Степан"
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier', data = courier_data)
    assert response.status_code == 409

@allure.title ('Проверка кода ответа при создании курьера без обязательного поля пароль')
def test_missing_password_status_code_400():
     courier_data = {
            "login": "stepka",
            "password": None,
            "firstName": "Степан"
    }
     response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier', data = courier_data)
     assert response.status_code == 400

@allure.title ('Проверка кода ответа при создании курьера без обязательного поля логин')
def test_missing_login_status_code_400():
     courier_data = {
            "login": None,
            "password": "Mitrofan",
            "firstName": "Степан"
    }
     response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier', data = courier_data)
     assert response.status_code == 400
    
@allure.title ('Проверка кода ответа при создании курьера с уже существующим логином без поля имя')
def test_same_login_registration_error_409():
     courier_data = {
            "login": "stepka",
            "password": "Mitrofan"
    }
     response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier', data = courier_data)
     assert response.status_code == 409

@allure.title ('Проверка кода ответа при создании нового курьера без поля имени')
def test_courier_creation_two_required_fields_status_code_201(cleanup_courier):
    login = f"{r.choice(['stepan', 'evdokim', 'evgeny', 'pavel', 'timofey', 'andrey'])}_{r.randint(1000, 9999)}"
    password = str(r.randint(10000000,99999999))
    courier_data = {
            "login": login,
            "password": password,
    }
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/courier', data = courier_data)

    assert response.status_code == 201