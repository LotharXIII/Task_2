import requests

from config import BASE_URL, ENDPOINTS
from data.logger import log_response


class DeleteUser:
    def __init__(self):
        self.response = None

    def delete_user(self, token=None):
        path = f"{BASE_URL}{ENDPOINTS['DELETE_USER']}"
        headers = {}
        if token:
            headers['Authorization'] = token
        self.response = requests.delete(path, headers=headers if headers else None)

        log_response(self.response)

        return self.response