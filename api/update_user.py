import requests

from config import BASE_URL, ENDPOINTS
from data.logger import log_response


class UpdateUser:
    def __init__(self):
        self.response = None

    def update_user(self, payload, token=None):
        path = f"{BASE_URL}{ENDPOINTS['UPDATE_USER']}"
        headers = {}
        if token:
            headers['Authorization'] = token

        self.response = requests.patch(path, headers=headers if headers else None, json=payload)

        log_response(self.response)

        return self.response