import allure

from http_client import Client
from scooter_api import ScooterAPI


class TestDeleteCourier:
    @allure.title('Удалить курьера, позитивный кейс')
    def test_delete_courier(
        self,
        logged_in_new_user_client: Client,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        status_code, json = api.delete_courier(
            str(api.client.logged_in_user_id),
        )
        assert status_code == 200
        assert json['ok'] is True

    @allure.title('Удалить курьера, отсутствует обязательный параметр')
    def test_delete_courier_no_required_field(self, client: Client) -> None:
        api = ScooterAPI(client)
        status_code, json = api.delete_courier(None)
        assert status_code == 400
        assert json['message'] == 'Недостаточно данных для удаления курьера'

    @allure.title('Удалить курьера, несуществующий курьер')
    def test_delete_not_existing_courier(
        self,
        logged_in_new_user_client: Client,
    ) -> None:
        api = ScooterAPI(logged_in_new_user_client)
        api.delete_courier(str(api.client.logged_in_user_id))
        status_code, json = api.delete_courier(
            str(api.client.logged_in_user_id),
        )
        assert status_code == 404
        assert json['message'] == 'Курьера с таким id нет'
