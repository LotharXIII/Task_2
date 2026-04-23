import requests

from config import BASE_URL, ENDPOINTS
from data.logger import log_response


class CreateOrder:
    def __init__(self):
        self.response = None

    def create_order(self, payload, token=None) -> requests.Response:
        path = f"{BASE_URL}{ENDPOINTS['CREATE_ORDER']}"
        headers = {}

        if token:
            headers['Authorization'] = token

        self.response = requests.post(path, headers=headers if headers else None, json=payload)

        log_response(self.response)

        return self.response