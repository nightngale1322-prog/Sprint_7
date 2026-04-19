import random as r
from courier_login_info_creation import LoginInfoCreation

class TestData:

    created_courier_data = {
            "login": "stepka",
            "password": "Mitrofan"
    }

    non_existed_courier = {
            "login": "micha0001234",
            "password": "qwer1234"
    }

    courier_no_login = {
            "login": None,
            "password": "qwe1234"
    }

    courier_no_password = {
            "login": "micha0001234",
            "password": None
    }

    existing_courier = {
            "login": "stepka",
            "password": "Mitrofan",
            "firstName": "Степан"
    }

    courier_create_no_password = {
            "login": "stepka",
            "password": None,
            "firstName": "Степан"
    }

    courier_create_no_login = {
            "login": None,
            "password": "Mitrofan",
            "firstName": "Степан"
    }

    existing_courier_creation = {
            "login": "stepka",
            "password": "Mitrofan"
    }


    full_order = {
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
    base_order_no_color = {
    "firstName": "Саша",
    "lastName": "Калинин",
    "address": "Мира дом 1-12",
    "metroStation": 2,
    "phone": "8 917 555 35 35",
    "rentTime": 1,
    "deliveryDate": "2026-05-06",
    "comment": "Пожалуйста, не звоните в дверь - я сплю"
}
    
    