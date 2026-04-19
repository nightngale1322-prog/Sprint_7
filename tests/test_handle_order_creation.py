#POST /api/v1/orders

import requests
import allure
import pytest
from urls import TestAPI_URL
from data import TestData


@allure.title ('Проверка кода ответа при создании заказа')
@allure.step ('Отправка запроса для проверки статуса ответа при создании заказа')
def test_create_order_all_required_fields_status_201(cleanup_orders):
    order_data = TestData.full_order
    response = requests.post (TestAPI_URL.order_creation_api, json=order_data)
    assert response.status_code == 201

@allure.title ('Проверка текста ответа при создании заказа')
@allure.step ('Отправка запроса для проверки текста ответа при создании заказа')
def test_create_order_all_required_fields_response_text_success(cleanup_orders):
    order_data = TestData.full_order
    response = requests.post (TestAPI_URL.order_creation_api, json=order_data)
    assert response.json()['track'] 


colors = [
    ["BLACK"], ["WHITE"], [["BLACK","WHITE"]]
    ]

@allure.title ('Проверка выбора цвета(ов) самоката')
@allure.step ('Отправка запроса для проверки статуса ответа при выборе разных цветов самоката')
@pytest.mark.parametrize('color', colors)
def test_create_order_different_colors_success(color, cleanup_orders):
    order = TestData.base_order_no_color
    order["color"] = color
    response = requests.post (TestAPI_URL.order_creation_api, json=order)
    assert response.status_code == 201