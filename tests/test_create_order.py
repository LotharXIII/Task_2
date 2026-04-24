import allure

from data.data_text_errors import CREATE_ORDER_MESSAGE_ERRORS
from data.data_order import *


@allure.suite('Создание заказа POST /api/orders')
class TestOrderUser:

    @allure.title('Проверка создания заказа авторизованным пользователем')
    def test_create_order_authorized_user(self, user_for_test, create_order_api):
        token = user_for_test['token']
        payload = VALID_INGREDIENTS

        with allure.step(
                f'Отправляем запрос POST /api/orders на создание заказа'):
            r = create_order_api.create_order(payload=payload, token=token)
            r_json = r.json()
            r_ingredient_ids = [ingredient["_id"] for ingredient in r_json["order"]["ingredients"]]

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200

        with allure.step(f'Проверяем, что в ответе приходит "success": true'):
            assert r_json['success'] is True

        with allure.step(f'Проверяем, что количество ингредиентов в ответе совпадает с запросом'):
            assert len(r_ingredient_ids) == len(VALID_INGREDIENTS["ingredients"])

        with allure.step(f'Проверяем, что все ожидаемые id ингредиентов есть в ответе'):
            assert set(r_ingredient_ids) == set(VALID_INGREDIENTS["ingredients"])

    @allure.title('Проверка, что нельзя создать заказ неавторизованным пользователем')
    def test_cannot_create_order_unauthorized_user(self, create_order_api):
        payload = VALID_INGREDIENTS

        with allure.step(
                f'Отправляем запрос POST /api/orders на создание заказа без токена'):
            r = create_order_api.create_order(payload=payload)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 401'):
            assert r.status_code == 401

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == CREATE_ORDER_MESSAGE_ERRORS['401']

    @allure.title('Проверка, что нельзя создать заказ без ингредиентов')
    def test_cannot_create_order_with_empty_list_ingredients(self, user_for_test, create_order_api):
        token = user_for_test['token']
        payload = EMPTY_LIST_INGREDIENTS

        with allure.step(
                f'Отправляем запрос POST /api/orders на создание заказа с пустым списком ингредиентов'):
            r = create_order_api.create_order(payload=payload, token=token)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 400'):
            assert r.status_code == 400

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == CREATE_ORDER_MESSAGE_ERRORS['400']

    @allure.title('Проверка, что нельзя создать заказ c указанием невалидных хешей ингредиента')
    def test_cannot_create_order_with_invalid_ingredients(self, user_for_test, create_order_api):
        token = user_for_test['token']
        payload = INVALID_INGREDIENTS

        with allure.step(
                f'Отправляем запрос POST /api/orders на создание заказа c невалидными ингредиентами'):
            r = create_order_api.create_order(payload=payload, token=token)

        with allure.step(f'Проверяем код ответа 500'):
            assert r.status_code == 500

        with allure.step(f'Проверяем текст ответа'):
            assert 'Internal Server Error' in r.text