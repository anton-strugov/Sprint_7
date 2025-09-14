from typing import Tuple

import allure
import pytest

from http_client import Client
from scooter_api import ScooterAPI
from test_data.login_courier_data import NO_REQUIRED_FIELD_CASE_DATA


class TestLoginCourier:
    @allure.title('Авторизация курьера, позитивный кейс')
    def test_login_courier(
        self,
        client: Client,
        registered_new_user: Tuple[str, str, str],
    ) -> None:
        api = ScooterAPI(client)
        status_code, json = api.login_courier(
            registered_new_user[0],
            registered_new_user[1]
        )
        assert status_code == 200
        assert json.get('id') is not None

    @allure.title('Авторизация курьера, остутствует обязательное поле')
    @pytest.mark.parametrize('login, password', NO_REQUIRED_FIELD_CASE_DATA)
    def test_login_courier_no_required_field(
        self,
        client: Client,
        login: str | None,
        password: str | None,
    ) -> None:
        api = ScooterAPI(client)
        status_code, json = api.login_courier(login, password)
        assert status_code == 400
        assert json['message'] == 'Недостаточно данных для входа'

    @allure.title('Авторизация курьера, курьер не существует')
    def test_login_not_existing_courier(
        self,
        logged_in_new_user_client: Client,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        api.delete_courier(str(api.client.logged_in_user_id))
        status_code, json = api.login_courier(
            api.client.logged_in_user_login,
            api.client.logged_in_user_password,
        )
        assert status_code == 404
        assert json['message'] == 'Учетная запись не найдена'
