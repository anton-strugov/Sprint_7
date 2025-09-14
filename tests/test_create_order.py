from typing import List

import allure
import pytest

from http_client import Client
from scooter_api import ScooterAPI
from test_data.create_order_data import ORDER_FIELDS


class TestCreateOrder:
    @allure.title('Создать заказ, позитивный кейс')
    @pytest.mark.parametrize(
        (
            'first_name, last_name, address, metro_station, phone, rent_time,'
            'delivery_date, comment, color'
        ),
        ORDER_FIELDS,
    )
    def test_create_order(
        self,
        logged_in_new_user_client: Client,
        first_name: str,
        last_name: str,
        address: str,
        metro_station: int,
        phone: str,
        rent_time: int,
        delivery_date: str,
        comment: str,
        color: List[str] | None,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        status_code, json = api.create_order(
            first_name,
            last_name,
            address,
            metro_station,
            phone,
            rent_time,
            delivery_date,
            comment,
            color,
        )
        assert status_code == 201
        assert json.get('track') is not None
