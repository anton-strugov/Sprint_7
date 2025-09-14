import allure

from http_client import Client
from scooter_api import ScooterAPI


class TestGetOrderById:
    @allure.title('Получить заказ по идентификатору, позитивный кейс')
    def test_get_order_by_id(self, client: Client, new_order: int) -> None:
        api = ScooterAPI(client)
        status_code, json = api.get_order_by_id(new_order)
        assert status_code == 200
        assert json.get('order') is not None

    @allure.title('Получить заказ по идентификатору, ИД заказа отсутствует')
    def test_get_order_by_id_no_id(self, client: Client,) -> None:
        api = ScooterAPI(client)
        status_code, json = api.get_order_by_id(None)
        assert status_code == 400
        assert json['message'] == 'Недостаточно данных для поиска'

    @allure.title('Получить заказ по идентификатору, некорректный ИД заказа')
    def test_get_order_by_id_invalid_id(self, client: Client) -> None:
        api = ScooterAPI(client)
        status_code, json = api.get_order_by_id(123)
        assert status_code == 404
        assert json['message'] == 'Заказ не найден'
