import requests
import allure
from jsonschema import validate

from config import REGISTER_URL, LOGIN_URL, WRONG_PASSWORD
from helpers import random_username
from schemas.auth_schemas import token_schema, error_schema


def create_user():
    username = random_username()
    password = "TestPass123"

    response = requests.post(
        REGISTER_URL,
        json={
            "username": username,
            "password": password
        }
    )
    assert response.status_code == 201, response.text
    return username, password


@allure.title("Успешная авторизация")
def test_successful_login():
    username, password = create_user()

    response = requests.post(
        LOGIN_URL,
        json={
            "username": username,
            "password": password
        }
    )

    assert response.status_code == 200, response.text
    validate(response.json(), token_schema)
    assert "access" in response.json()
    assert "refresh" in response.json()


@allure.title("Авторизация с неверным паролем")
def test_login_with_wrong_password():
    username, password = create_user()

    response = requests.post(
        LOGIN_URL,
        json={
            "username": username,
            "password": WRONG_PASSWORD
        }
    )

    assert response.status_code in (400, 401), response.text
    validate(response.json(), error_schema)


@allure.title("Авторизация с несуществующим username")
def test_login_with_non_existing_user():
    response = requests.post(
        LOGIN_URL,
        json={
            "username": "user_does_not_exist_123456",
            "password": "TestPass123"
        }
    )

    assert response.status_code in (400, 401), response.text
    validate(response.json(), error_schema)


@allure.title("Авторизация без пароля")
def test_login_without_password():
    response = requests.post(
        LOGIN_URL,
        json={
            "username": "some_user"
        }
    )

    assert response.status_code in (400, 401), response.text
    validate(response.json(), error_schema)


@allure.title("Авторизация с пустым телом запроса")
def test_login_with_empty_body():
    response = requests.post(LOGIN_URL, json={})

    assert response.status_code in (400, 401), response.text
    validate(response.json(), error_schema)