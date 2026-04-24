import requests

from config import BASE_URL, ENDPOINTS
from data.logger import log_response


class CreateUser:
    def __init__(self):
        self.response = None

    def create_user(self, payload) -> requests.Response:
        path = f"{BASE_URL}{ENDPOINTS['CREATE_USER']}"
        self.response = requests.post(path, json=payload)

        log_response(self.response)

        return self.response