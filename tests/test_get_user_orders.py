import allure

from data.data_text_errors import GET_USER_ORDERS_MESSAGE_ERRORS
from data.data_order import VALID_INGREDIENTS


@allure.suite('Получение списка заказов пользователя GET /api/orders')
class TestGetOrderUser:

    @allure.title('Проверка получения списка заказов авторизованным пользователем')
    def test_get_user_orders_authorized_user(self, user_for_test, create_order_api, get_user_orders_api):
        token = user_for_test['token']
        payload = VALID_INGREDIENTS

        with allure.step(
                f'Отправляем запрос POST /api/orders на создание заказа'):
            r_create_order = create_order_api.create_order(payload=payload, token=token)
            expected_last_order = r_create_order.json()["order"]["number"]

        with allure.step(
                f'Отправляем запрос GET /api/orders на получение списка заказов пользователя'):
            r_get_user_orders = get_user_orders_api.get_user_orders(token=token)
            r_json = r_get_user_orders.json()
            actual_last_order = r_json["orders"][0]["number"]

        with allure.step(f'Проверяем код ответа 200'):
            assert r_get_user_orders.status_code == 200

        with allure.step(f'Проверяем, что в ответе приходит "success": true'):
            assert r_json['success'] is True

        with allure.step(f'Проверяем, что номер первого в списке заказов равен номеру последнего созданного заказа'):
            assert actual_last_order == expected_last_order

    @allure.title('Проверка, что нельзя получить список заказов неавторизованным пользователем')
    def test_cannot_get_user_orders_unauthorized_user(self, get_user_orders_api):
        with allure.step(
                f'Отправляем запрос GET /api/orders на получение списка заказов без токена'):
            r = get_user_orders_api.get_user_orders()
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 401'):
            assert r.status_code == 401

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == GET_USER_ORDERS_MESSAGE_ERRORS['401']