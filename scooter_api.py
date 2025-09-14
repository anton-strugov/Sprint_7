from typing import Tuple, Dict, Any, List

import allure

from http_client import Client
from utils import del_keys_with_none_value


class ScooterAPI:
    def __init__(self, client: Client) -> None:
        self.client = client

    @allure.step('Создать курьера')
    def create_courier(
            self,
            login: str | None,
            password: str | None,
            first_name: str | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {
            'login': login,
            'password': password,
            'firstName': first_name,
        }
        status_code, json = self.client.send_request(
            '/api/v1/courier',
            'POST',
            del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Удалить курьера')
    def delete_courier(self, id: str | None) -> Tuple[int, Dict[Any, Any]]:
        payload = {'id': id}
        status_code, json = self.client.send_request(
            f'/api/v1/courier/{id if id is not None else ''}',
            'DELETE',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Авторизация курьера')
    def login_courier(
        self,
        login: str | None,
        password: str | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {'login': login, 'password': password}
        status_code, json = self.client.send_request(
            '/api/v1/courier/login',
            'POST',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Получить количество заказов курьера')
    def get_orders_count(self, id: int | None) -> Tuple[int, Dict[Any, Any]]:
        status_code, json = self.client.send_request(
            '/api/v1/courier/{}/ordersCount'.format(
                id if id is not None else '',
            ),
            'GET',
        )
        return status_code, json

    @allure.step('Завершить заказ')
    def finish_order(self, id: int | None) -> Tuple[int, Dict[Any, Any]]:
        payload = {'id': id}
        status_code, json = self.client.send_request(
            f'/api/v1/orders/finish/{id if id is not None else ''}',
            'PUT',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Получить список заказов')
    def get_order_list(
        self,
        courier_id: int | None = None,
        nearest_station: List[str] | None = None,
        limit: int | None = None,
        page: int | None = None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {
            'courierId': courier_id,
            'nearestStation': nearest_station,
            'limit': limit,
            'page': page,
        }
        status_code, json = self.client.send_request(
            '/api/v1/orders',
            'GET',
            params=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Получить заказ по номеру')
    def get_order_by_id(self, track: int | None) -> Tuple[int, Dict[Any, Any]]:
        payload = {'t': track}
        status_code, json = self.client.send_request(
            '/api/v1/orders/track',
            'GET',
            params=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Принять заказ')
    def accept_order(
        self,
        track: int | None,
        courier_id: int | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {'courierId': courier_id}
        status_code, json = self.client.send_request(
            f'/api/v1/orders/accept/{track if track is not None else ''}',
            'PUT',
            params=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Отменить заказ')
    def cancel_order(self, track: int) -> Tuple[int, Dict[Any, Any]]:
        payload = {'track': str(track)}
        status_code, json = self.client.send_request(
            '/api/v1/orders/cancel',
            'PUT',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json

    @allure.step('Создать заказ')
    def create_order(
        self,
        first_name: str,
        last_name: str,
        address: str,
        metro_station: int,
        phone: str,
        rent_time: int,
        delivery_date: str,
        comment: str,
        color: List[str] | None,
    ) -> Tuple[int, Dict[Any, Any]]:
        payload = {
            'firstName': first_name,
            'lastName': last_name,
            'address': address,
            'metroStation': metro_station,
            'phone': phone,
            'rentTime': rent_time,
            'deliveryDate': delivery_date,
            'comment': comment,
            'color': color,
        }
        status_code, json = self.client.send_request(
            '/api/v1/orders',
            'POST',
            json=del_keys_with_none_value(payload),
        )
        return status_code, json
