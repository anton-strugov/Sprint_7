from typing import Dict, Tuple, Any

from requests import Session
from requests.exceptions import JSONDecodeError
import allure


class Client:
    def __init__(self, base_url: str) -> None:
        self.session = Session()
        self.base_url = base_url
        self.logged_in_user_login: str | None = None
        self.logged_in_user_password: str | None = None
        self.logged_in_user_id: int | None = None

    @allure.step('Отпрвить http-запрос')
    def send_request(
        self,
        url: str,
        method: str,
        json: Dict[Any, Any] | None = None,
        data: str | None = None,
        params: Dict[Any, Any] | None = None,
    ) -> Tuple[int, Dict[Any, Any]]:
        response = self.session.request(
            method,
            f'{self.base_url}{url}',
            params=params,
            json=json,
            data=data,
        )
        try:
            json = response.json()
        except JSONDecodeError:
            raise Exception(
                'Ошибка обработки ответа сервера\nStatus: {}\nBody: {}'.format(
                    response.status_code,
                    response.text,
                )
            )
        return response.status_code, response.json()
