#POST /api/v1/orders

import requests
import allure
import pytest


@allure.title ('Проверка кода ответа при создании заказа')
def test_create_order_all_required_fields_status_201(cleanup_orders):
    order_data = {
    "firstName": "Саша",
    "lastName": "Калинин",
    "address": "Мира дом 1-12",
    "metroStation": 2,
    "phone": "8 917 555 35 35",
    "rentTime": 1,
    "deliveryDate": "2026-05-06",
    "comment": "Пожалуйста, не звоните в дверь - я сплю",
    "color": [
        "BLACK"
    ]
}
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/orders', json=order_data)
    assert response.status_code == 201

@allure.title ('Проверка текста ответа при создании заказа')
def test_create_order_all_required_fields_response_text_success(cleanup_orders):
    order_data = {
    "firstName": "Саша",
    "lastName": "Калинин",
    "address": "Мира дом 1-12",
    "metroStation": 2,
    "phone": "8 917 555 35 35",
    "rentTime": 1,
    "deliveryDate": "2026-05-06",
    "comment": "Пожалуйста, не звоните в дверь - я сплю",
    "color": [
        "BLACK"
    ]
}
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/orders', json=order_data)
    assert response.json()['track'] 


colors = [
    ["BLACK"], ["WHITE"], [["BLACK","WHITE"]]
    ]

base_data = {
    "firstName": "Саша",
    "lastName": "Калинин",
    "address": "Мира дом 1-12",
    "metroStation": 2,
    "phone": "8 917 555 35 35",
    "rentTime": 1,
    "deliveryDate": "2026-05-06",
    "comment": "Пожалуйста, не звоните в дверь - я сплю"
}
@allure.title ('Проверка выбора цвета(ов) самоката')
@pytest.mark.parametrize('color', colors)
def test_create_order_different_colors_success(color, cleanup_orders):
    order = base_data.copy()
    order["color"] = color
    response = requests.post ('http://qa-scooter.praktikum-services.ru/api/v1/orders', json=base_data)
    assert response.status_code == 201