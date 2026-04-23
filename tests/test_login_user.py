import pytest
import allure

from data.data_text_errors import LOGIN_USER_MESSAGE_ERRORS
from data.data_user import USER_DATA


@allure.suite('Авторизация пользователя POST /api/auth/login')
class TestLoginUser:

    @allure.title('Проверка успешной авторизации пользователя в системе')
    def test_login_user_with_valid_login_and_password(self, user_for_test, login_user_api):
        payload = {
            "email": user_for_test['email'],
            "password": user_for_test['password']
        }
        with allure.step(f'Отправляем запрос POST /api/auth/login на авторизацию пользователя'):
            r = login_user_api.login_user(payload=payload)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200

        with allure.step(f'Проверяем, что в ответе приходит "success": true'):
            assert r_json['success'] is True

        with allure.step(f'Проверяем, что в ответе приходит email такой же, как в запросе'):
            assert r_json['user']['email'] == payload['email']

        with allure.step(f'Проверяем, что в ответе есть accessToken'):
            assert 'accessToken' in r_json

        with allure.step(f'Проверяем, что в ответе есть refreshToken'):
            assert 'refreshToken' in r_json

    @pytest.mark.parametrize("missing_field", ["email", "password"])
    def test_login_user_validates_required_fields(self, user_for_test, login_user_api, missing_field):
        allure.dynamic.title(f'Проверка, что параметр "{missing_field}" является обязательным')
        payload = {
            "email": user_for_test['email'],
            "password": user_for_test['password']
        }
        payload.pop(missing_field)
        with allure.step(
                f'Отправляем запрос POST /api/auth/login на авторизацию пользователя без параметра "{missing_field}"'):
            r = login_user_api.login_user(payload=payload)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 401'):
            assert r.status_code == 401

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == LOGIN_USER_MESSAGE_ERRORS['401']

    @pytest.mark.parametrize("invalid_field", ["email", "password"])
    def test_cannot_login_user_with_invalid_credentials(self, user_for_test, login_user_api, invalid_field):
        allure.dynamic.title(f'Проверка, что нельзя авторизоваться с неверным или несуществующим "{invalid_field}"')
        payload = {
            "email": user_for_test['email'],
            "password": user_for_test['password']
        }

        with allure.step(
                f'Изменим в запросе на авторизацию "{invalid_field}" на невалидный'):
            payload[invalid_field] = USER_DATA['invalid_field_value']

        with allure.step(
                f'Отправляем запрос POST /api/auth/login на авторизацию пользователя c невалидным "{invalid_field}" == "{payload[invalid_field]}"'):
            r = login_user_api.login_user(payload=payload)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 401'):
            assert r.status_code == 401

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == LOGIN_USER_MESSAGE_ERRORS['401']