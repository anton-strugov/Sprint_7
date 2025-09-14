import allure

from http_client import Client
from scooter_api import ScooterAPI


class TestAcceptOrder:
    @allure.title('Принять заказ, позитивный кейс')
    def test_accept_order(
        self,
        logged_in_new_user_client: Client,
        new_order: int,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        status_code, json = api.accept_order(
            new_order,
            api.client.logged_in_user_id,
        )
        assert status_code == 200
        assert json['ok'] is True

    @allure.title('Принять заказ, отсутствует идентификатор заказа')
    def test_accept_order_no_track(
        self,
        logged_in_new_user_client: Client,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        status_code, json = api.accept_order(
            None,
            api.client.logged_in_user_id,
        )
        assert status_code == 400
        assert json['message'] == 'Недостаточно данных для поиска'

    @allure.title('Принять заказ, отсутствует идентификатор курьера')
    def test_accept_order_no_courier_id(
        self,
        logged_in_new_user_client: Client,
        new_order: int,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        status_code, json = api.accept_order(
            new_order,
            None,
        )
        assert status_code == 400
        assert json['message'] == 'Недостаточно данных для поиска'

    @allure.title('Принять заказ, некорректный идентификатор курьера')
    def test_accept_order_invalid_courier_id(
        self,
        logged_in_new_user_client: Client,
        new_order: int,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        status_code, json = api.accept_order(
            new_order,
            123,
        )
        assert status_code == 404
        assert json['message'] == 'Курьера с таким id не существует'

    @allure.title('Принять заказ, некорректный идентификатор заказа')
    def test_accept_order_invalid_track(
        self,
        logged_in_new_user_client: Client,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        status_code, json = api.accept_order(
            123,
            api.client.logged_in_user_id,
        )
        assert status_code == 404
        assert json['message'] == 'Заказа с таким id не существует'
