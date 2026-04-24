import pytest
import allure

from api.create_user import CreateUser
from api.delete_user import DeleteUser
from api.login_user import LoginUser
from api.update_user import UpdateUser
from api.create_order import CreateOrder
from api.get_user_order import GetUserOrders
from data.data_generator import generate_user_payload


@pytest.fixture
def create_user_api():
    return CreateUser()


@pytest.fixture
def delete_user_api():
    return DeleteUser()


@pytest.fixture
def login_user_api():
    return LoginUser()


@pytest.fixture
def update_user_api():
    return UpdateUser()


@pytest.fixture
def create_order_api():
    return CreateOrder()


@pytest.fixture
def get_user_orders_api():
    return GetUserOrders()


@pytest.fixture
def delete_user(delete_user_api):
    with allure.step(f'После теста - Удаляем пользователя'):
        tokens_to_delete = []
        yield tokens_to_delete
        for token in tokens_to_delete:
            delete_user_api.delete_user(token)


@pytest.fixture
def user_for_test(create_user_api, delete_user_api):
    user_payload = generate_user_payload()
    with allure.step(f'Создаём пользователя с email "{user_payload['email']}"'):
        response = create_user_api.create_user(payload=user_payload)
        token = response.json()['accessToken']
        email = user_payload['email']
        password = user_payload['password']
        name = user_payload['name']
    # Передача данных в тест
    yield {'token': token, 'email': email, 'password': password, 'name': name}

    # После теста удаляем пользователя
    with allure.step('После теста - Удаляем пользователя'):
        delete_user_api.delete_user(token)