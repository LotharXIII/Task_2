import requests

from config import BASE_URL, ENDPOINTS
from data.logger import log_response


class GetUserOrders:
    def __init__(self):
        self.response = None

    def get_user_orders(self, token=None):
        path = f"{BASE_URL}{ENDPOINTS['GET_USER_ORDERS']}"
        headers = {}
        if token:
            headers['Authorization'] = token

        self.response = requests.get(path, headers=headers if headers else None)

        log_response(self.response)

        return self.response