import pytest
import requests
from urls import TestAPI_URL

@pytest.fixture
def cleanup_courier():
    yield
    requests.delete (TestAPI_URL.courier_creation_api)

@pytest.fixture
def cleanup_orders():
    yield
    requests.delete(TestAPI_URL.order_creation_api)