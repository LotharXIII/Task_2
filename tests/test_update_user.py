import pytest
import allure

from data.data_text_errors import UPDATE_USER_MESSAGE_ERRORS
from data.data_generator import generate_user_payload


@allure.suite('Изменение данных пользователя PATCH /api/auth/user')
class TestUpdateUser:

    @pytest.mark.parametrize("changing_field", ["email", "name"])
    def test_update_email_and_name_user_with_authorization(self, user_for_test, update_user_api, changing_field):
        allure.dynamic.title(f'Проверка, что "{changing_field}" у авторизованного пользователя можно изменить')
        new_value = generate_user_payload()[changing_field]
        payload = {
            changing_field: new_value
        }
        with allure.step(f'Отправляем запрос PATCH /api/auth/user на изменение "{changing_field}"'):
            token = user_for_test['token']
            r = update_user_api.update_user(payload=payload, token=token)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200

        with allure.step(f'Проверяем, что в ответе приходит "success": true'):
            assert r_json['success'] is True

        with allure.step(
                f'Проверяем, что в ответе приходит значение "{changing_field}" такое же, как в запросе на изменение'):
            assert r_json['user'][changing_field] == new_value

    @allure.title('Проверка, что "password" у авторизованного пользователя можно изменить')
    def test_update_password_user_with_authorization(self, user_for_test, update_user_api):
        new_value = generate_user_payload()["password"]
        payload = {
            "password": new_value
        }
        with allure.step(f'Отправляем запрос PATCH /api/auth/user на изменение "password"'):
            token = user_for_test['token']
            r = update_user_api.update_user(payload=payload, token=token)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200

        with allure.step(f'Проверяем, что в ответе приходит "success": true'):
            assert r_json['success'] is True

    @pytest.mark.parametrize("changing_field", ["email", "password", "name"])
    def test_cannot_update_user_without_authorization(self, user_for_test, update_user_api, changing_field):
        allure.dynamic.title(f'Проверка, что "{changing_field}" у неавторизованного пользователя нельзя изменить')
        new_value = generate_user_payload()[changing_field]
        payload = {
            changing_field: new_value
        }
        with allure.step(f'Отправляем запрос PATCH /api/auth/user на изменение "{changing_field}" без токена'):
            r = update_user_api.update_user(payload=payload)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 401'):
            assert r.status_code == 401

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == UPDATE_USER_MESSAGE_ERRORS['401']

    @allure.title('Проверка, что нельзя передать в email почту другого пользователя')
    def test_cannot_update_email_to_existing_user_email(self, user_for_test, create_user_api, update_user_api,
                                                        delete_user):
        name = user_for_test['name']
        token = user_for_test['token']

        payload_new_user = generate_user_payload()
        with allure.step(
                f'Создадим нового пользователя name = "{payload_new_user['name']}" и email = "{payload_new_user['email']}"'):
            r = create_user_api.create_user(payload=payload_new_user)
            token_new_user = r.json()['accessToken']

        with allure.step(
                f'Отправим запрос PATCH /api/auth/user по пользователю "{name}", передав в email почту пользователя "{payload_new_user['name']}"'):
            payload = {
                "email": payload_new_user['email']
            }
            r = update_user_api.update_user(payload=payload, token=token)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 403'):
            assert r.status_code == 403

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == UPDATE_USER_MESSAGE_ERRORS['403']

        delete_user.append(token_new_user)