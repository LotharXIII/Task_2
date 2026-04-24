import pytest
import allure

from data.data_generator import generate_user_payload
from data.data_text_errors import CREATE_USER_MESSAGE_ERRORS


@allure.suite('Создание пользователя POST /api/auth/register')
class TestCreateUser:

    @allure.title('Проверка создания пользователя с корректно заполненными полями в запросе')
    def test_create_user_with_valid_credentials(self, create_user_api, delete_user):
        payload = generate_user_payload()
        with allure.step(
                f'Отправляем запрос POST /api/auth/register на создание пользователя с email "{payload['email']}", паролем "{payload['password']}"'):
            r = create_user_api.create_user(payload=payload)
            r_json = r.json()
            token = r_json['accessToken']

        with allure.step(f'Проверяем код ответа 200'):
            assert r.status_code == 200

        with allure.step(f'Проверяем, что в ответе приходит "success": true'):
            assert r_json['success'] is True

        with allure.step(f'Проверяем, что в ответе приходит email такой же, как в запросе'):
            assert r_json['user']['email'] == payload['email']

        with allure.step(f'Проверяем, что в ответе приходит name такой же, как в запросе'):
            assert r_json['user']['name'] == payload['name']

        with allure.step(f'Проверяем, что в ответе есть "accessToken"'):
            assert 'accessToken' in r_json

        with allure.step(f'Проверяем, что в ответе есть "refreshToken"'):
            assert 'refreshToken' in r_json

        delete_user.append(token)

    @allure.title('Проверка, что нельзя создать двух пользователей с одинаковым email')
    def test_cannot_create_two_users_with_same_email(self, user_for_test, create_user_api):
        email = user_for_test['email']
        payload = generate_user_payload()
        payload['email'] = email

        with allure.step(
                f'Отправляем еще раз запрос POST /api/auth/register на создание пользователя с тем же email "{payload['email']}"'):
            r = create_user_api.create_user(payload=payload)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 403'):
            assert r.status_code == 403

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == CREATE_USER_MESSAGE_ERRORS['403_already_exist']

    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_validates_required_fields(self, create_user_api, missing_field):
        allure.dynamic.title(f'Проверка, что поле "{missing_field}" является обязательным')
        payload = generate_user_payload()
        payload.pop(missing_field)
        with allure.step(
                f'Отправляем запрос POST /api/auth/register на создание пользователя без параметра "{missing_field}"'):
            r = create_user_api.create_user(payload=payload)
            r_json = r.json()

        with allure.step(f'Проверяем код ответа 400'):
            assert r.status_code == 403

        with allure.step(f'Проверяем, что в ответе приходит "success": false'):
            assert r_json['success'] is False

        with allure.step(f'Проверяем текст ошибки'):
            assert r_json['message'] == CREATE_USER_MESSAGE_ERRORS['403_required_field']