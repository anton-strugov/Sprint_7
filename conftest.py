import random
import string
from typing import Tuple, Generator

import pytest

from http_client import Client
from scooter_api import ScooterAPI
from config import Config


@pytest.fixture
def client() -> Client:
    return Client(Config.BASE_URL)


@pytest.fixture
def random_user_creds(
    client: Client,
) -> Generator[Tuple[str, str, str], None, None]:
    def generate_random_string(length: int):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    yield login, password, first_name
    api = ScooterAPI(client)
    _, json = api.login_courier(login, password)
    id = json.get('id')
    if id is not None:
        api.delete_courier(json['id'])


@pytest.fixture
def registered_new_user(
    client: Client,
    random_user_creds: Tuple[str, str, str],
) -> Tuple[str, str, str]:
    api = ScooterAPI(client)
    status_code, json = api.create_courier(*random_user_creds)
    if status_code != 201:
        raise Exception('Ошибка при создании курьера в фикстуре')
    return random_user_creds


@pytest.fixture
def logged_in_new_user_client(
    client: Client,
    registered_new_user: Tuple[str, str, str],
) -> Client:
    api = ScooterAPI(client)
    status_code, json = api.login_courier(
        registered_new_user[0],
        registered_new_user[1],
    )
    if status_code != 200:
        raise Exception(
            'Ошибка авторизации созданного в фикстуре пользователя',
        )
    client.logged_in_user_login = registered_new_user[0]
    client.logged_in_user_password = registered_new_user[1]
    client.logged_in_user_id = json['id']
    return client


@pytest.fixture
def new_order(client: Client) -> Generator[int, None, None]:
    api = ScooterAPI(client)
    status_code, json = api.create_order(
        'Тестовый заказ имя',
        'Тестовый заказ фамилия',
        'Тестовый заказ адрес',
        20,
        '88005553535',
        10,
        '2025-12-31',
        'Тестовый заказ комментарий',
        ['BLACK', 'GREY'],
    )
    if status_code != 201:
        raise Exception('Ошибка создания заказа в фиксуре')
    track = json['track']
    yield track
    api.cancel_order(track)
