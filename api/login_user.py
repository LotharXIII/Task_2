import requests

from config import BASE_URL, ENDPOINTS
from data.logger import log_response


class LoginUser:
    def __init__(self):
        self.response = None

    def login_user(self, payload) -> requests.Response:
        path = f"{BASE_URL}{ENDPOINTS['LOGIN_USER']}"
        self.response = requests.post(path, json=payload)

        log_response(self.response)

        return self.response