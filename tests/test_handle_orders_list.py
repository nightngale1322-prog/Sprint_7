#GET /api/v1/orders

import requests
import allure
from urls import TestAPI_URL

@allure.title ('Проверка возврата списка заказов без ввода опциональных параметров')
@allure.step ('Отправка запроса для проверки статуса ответа без опциональных параметров')
def get_orders_list_no_optional_parameters_success():
    response = requests.get(TestAPI_URL.order_list_api)
    assert response.status_code == 200

@allure.title ('Проверка возврата всех ключей orders в ответе')
@allure.step ('Отправка запроса для проверки возврата ключей orders')
def get_orders_list_no_optional_parameters_response_orders_key_values():
    orders_value = ["id", "courierId", "firstName", "lastName", "address", "metroStation", "phone", "rentTime", "deliveryDate", "track", "color", "comment", "createdAt", "updatedAt", "status"]
    response = requests.get(TestAPI_URL.order_list_api)
    assert response.json()['orders'] == orders_value

@allure.title ('Проверка возврата всех ключей pageInfo в ответе')
@allure.step ('Отправка запроса для проверки возврата ключей pageInfo')
def get_orders_list_no_optional_parameters_response_pageInfo_key_values():
    pageInfo_value = ["page", "total", "limit"]
    response = requests.get(TestAPI_URL.order_list_api)
    assert response.json()['pageInfo'] == pageInfo_value

@allure.title ('Проверка возврата всех ключей availableStations в ответе')
@allure.step ('Отправка запроса для проверки возврата ключей availableStations')
def get_orders_list_no_optional_parameters_response_availableStations_key_values():
    availableStations_value = ["name", "number", "color"]
    response = requests.get(TestAPI_URL.order_list_api)
    assert response.json()['availableStations'] == availableStations_value