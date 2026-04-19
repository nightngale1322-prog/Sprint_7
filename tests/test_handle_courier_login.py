#POST /api/v1/courier/login

import requests
import allure
from urls import TestAPI_URL
from data import TestData

@allure.title ('Проверка авторизации созданного курьера')
@allure.step ('Отправка запроса для авторизации созданным курьером')
def test_courier_login_status_code_200():
    courier_data = TestData.created_courier_data
    response = requests.post (TestAPI_URL.courier_login_api, data = courier_data)
    assert response.status_code == 200

@allure.title ('Проверка возврата в ответе id при успешном логине')
@allure.step ('Отправка запроса для проверки возврата id')
def test_courier_login_success_message_has_id():
    courier_data = TestData.created_courier_data
    response = requests.post (TestAPI_URL.courier_login_api, data = courier_data)
    assert response.json()['id']

@allure.title ('Проверка статуса ответа при залогине несуществующим курьером')
@allure.step ('Отправка запроса для проверки ошибки при логине несуществующим курьером')
def test_non_existing_courier_error_404():
    courier_data = TestData.non_existed_courier
    response = requests.post (TestAPI_URL.courier_login_api, data = courier_data)
    assert response.status_code == 404

@allure.title ('Проверка текста ответа при залогине несуществующим курьером')
@allure.step ('Отправка запроса для проверки текста ошибки при логине несуществующим курьером')
def test_non_existing_courier_error_text():
    courier_data = TestData.non_existed_courier
    response = requests.post (TestAPI_URL.courier_login_api, data = courier_data)
    assert response.json()['message'] == "Учетная запись не найдена"

@allure.title ('Проверка статуса ответа при передаче логина без пароля')
@allure.step ('Отправка запроса для проверки ошибки авторизации без пароля')
def test_login_without_user_login_error_400():
    courier_data = TestData.courier_no_login
    response = requests.post (TestAPI_URL.courier_login_api, data = courier_data)
    assert response.status_code == 400

@allure.title ('Проверка статуса ответа при передаче пароля без логина')
@allure.step ('Отправка запроса для проверки ошибки авторизации без логина')
def test_login_without_password_error_504():
    courier_data = TestData.courier_no_password
    response = requests.post (TestAPI_URL.courier_login_api, data = courier_data)
    assert response.status_code == 504

@allure.title ('Проверка текста ответа непередаче обязательного параметра при залогине')
@allure.step ('Отправка запроса для проверки текста ошибки при логине без обязательного параметра')
def test_login_without_required_field_text():
    courier_data = TestData.courier_no_login
    response = requests.post (TestAPI_URL.courier_login_api, data = courier_data)
    assert response.json()['message'] == "Недостаточно данных для входа"