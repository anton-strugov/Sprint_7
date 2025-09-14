import allure

from http_client import Client
from scooter_api import ScooterAPI


class TestGetOrderList:
    @allure.title('Получить список заказов, позитивный кейс')
    def test_get_order_list(self, client: Client) -> None:
        api = ScooterAPI(client)
        status_code, json = api.get_order_list()
        assert status_code == 200
        assert json.get('orders') is not None
