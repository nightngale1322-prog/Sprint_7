import pytest
import requests

@pytest.fixture
def cleanup_courier():
    yield
    requests.delete ('http://qa-scooter.praktikum-services.ru/api/v1/courier')

@pytest.fixture
def cleanup_orders():
    yield
    requests.delete('http://qa-scooter.praktikum-services.ru/api/v1/orders')