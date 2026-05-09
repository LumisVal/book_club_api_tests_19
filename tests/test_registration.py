import requests
import allure
from jsonschema import validate

from config import REGISTER_URL
from helpers import random_username
from schemas.auth_schemas import registration_schema, error_schema


@allure.title("Успешная регистрация нового пользователя")
def test_successful_registration():
    username = random_username()

    response = requests.post(
        REGISTER_URL,
        json={
            "username": username,
            "password": "TestPass123"
        }
    )

    assert response.status_code == 201, response.text
    validate(response.json(), registration_schema)
    assert response.json()["username"] == username


@allure.title("Нельзя зарегистрировать пользователя с уже существующим username")
def test_registration_with_existing_username():
    username = random_username()

    first_response = requests.post(
        REGISTER_URL,
        json={
            "username": username,
            "password": "TestPass123"
        }
    )
    assert first_response.status_code == 201, first_response.text

    second_response = requests.post(
        REGISTER_URL,
        json={
            "username": username,
            "password": "TestPass123"
        }
    )

    assert second_response.status_code in (400, 409), second_response.text
    validate(second_response.json(), error_schema)