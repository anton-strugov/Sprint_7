from typing import Tuple

import pytest
import allure

from http_client import Client
from scooter_api import ScooterAPI
from test_data.create_courier_data import NO_REQUIRED_FIELD_CASE_DATA


class TestCreateCourier:
    @allure.title('Создать курьера, позитивный кейс')
    def test_create_courier(
        self,
        client: Client,
        random_user_creds: Tuple[str, str, str],
    ) -> None:
        api = ScooterAPI(client)
        status_code, json = api.create_courier(*random_user_creds)
        assert status_code == 201
        assert json['ok'] is True

    @allure.title('Создать курьера, отсутствует обязательное поле')
    @pytest.mark.parametrize(
        (
            'login, password, first_name, expected_status_code,'
            'expected_message'
        ),
        NO_REQUIRED_FIELD_CASE_DATA,
        )
    def test_create_courier_no_required_field(
        self,
        client: Client,
        login: str | None,
        password: str | None,
        first_name: str | None,
        expected_status_code: int,
        expected_message: str,
    ) -> None:
        api = ScooterAPI(client)
        status_code, json = api.create_courier(
            login,
            password,
            first_name,
        )
        assert status_code == expected_status_code
        assert json['message'] == expected_message

    @allure.title('Создать курьера, логин уже используется')
    def test_create_existing_courier(
        self,
        client: Client,
        random_user_creds: Tuple[str, str, str],
    ) -> None:
        api = ScooterAPI(client)
        status_code, json = api.create_courier(*random_user_creds)
        status_code, json = api.create_courier(*random_user_creds)
        assert status_code == 409
        assert json['message'] == 'Этот логин уже используется'
