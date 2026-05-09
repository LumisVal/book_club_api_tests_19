import uuid

import allure
from jsonschema import validate

from api_client import request_with_retry
from config import REGISTER_URL, LOGIN_URL, CLUBS_URL
from helpers import random_username
from schemas.club_schemas import club_list_schema, club_schema


def create_and_login_user():
    username = random_username()
    password = "12345"

    register_payload = {
        "username": username,
        "password": password
    }

    register_response = request_with_retry("POST", REGISTER_URL, json=register_payload)
    assert register_response.status_code in (200, 201), register_response.text

    login_payload = {
        "username": username,
        "password": password
    }

    login_response = request_with_retry("POST", LOGIN_URL, json=login_payload)
    assert login_response.status_code == 200, login_response.text

    token = login_response.json()["access"]
    headers = {
        "Authorization": f"Bearer {token}"
    }

    return username, password, headers


def unique_suffix():
    return uuid.uuid4().hex[:8]


def club_payload(name_prefix="Leo Test Club"):
    suffix = unique_suffix()

    return {
        "name": f"{name_prefix} {suffix}",
        "bookTitle": f"Clean Code {suffix}",
        "bookAuthors": f"Robert C. Martin {suffix}",
        "publicationYear": 2008,
        "description": f"Клуб для обсуждения книги Clean Code {suffix}",
        "telegramChatLink": f"https://t.me/test_club_{suffix}"
    }


@allure.title("Получение списка клубов")
def test_get_clubs_list():
    response = request_with_retry("GET", CLUBS_URL)

    assert response.status_code == 200, response.text
    validate(response.json(), club_list_schema)


@allure.title("Получение одного клуба")
def test_get_single_club():
    list_response = request_with_retry("GET", CLUBS_URL)
    assert list_response.status_code == 200, list_response.text

    results = list_response.json()["results"]
    assert len(results) > 0, "Список клубов пуст"

    club_id = results[0]["id"]

    response = request_with_retry("GET", f"{CLUBS_URL}{club_id}/")

    assert response.status_code == 200, response.text
    validate(response.json(), club_schema)
    assert response.json()["id"] == club_id


@allure.title("Создание нового клуба")
def test_create_club():
    _, _, headers = create_and_login_user()

    payload = club_payload("Leo Test Club")

    response = request_with_retry(
        "POST",
        CLUBS_URL,
        json=payload,
        headers=headers
    )

    assert response.status_code in (200, 201), response.text
    validate(response.json(), club_schema)
    assert response.json()["bookTitle"] == payload["bookTitle"]


@allure.title("Полный CRUD клуба")
def test_full_club_crud():
    _, _, headers = create_and_login_user()

    # CREATE
    create_payload = club_payload("Leo CRUD Club")

    create_response = request_with_retry(
        "POST",
        CLUBS_URL,
        json=create_payload,
        headers=headers
    )
    assert create_response.status_code in (200, 201), create_response.text

    created_club = create_response.json()
    club_id = created_club["id"]

    # READ
    get_response = request_with_retry("GET", f"{CLUBS_URL}{club_id}/", headers=headers)
    assert get_response.status_code == 200, get_response.text
    assert get_response.json()["bookTitle"] == create_payload["bookTitle"]

    # UPDATE
    update_suffix = unique_suffix()
    update_payload = {
        "name": f"Leo Updated Club {update_suffix}",
        "bookTitle": f"Refactoring {update_suffix}",
        "bookAuthors": f"Martin Fowler {update_suffix}",
        "publicationYear": 1999,
        "description": f"Обновленное описание клуба {update_suffix}",
        "telegramChatLink": f"https://t.me/updated_test_club_{update_suffix}"
    }

    update_response = request_with_retry(
        "PUT",
        f"{CLUBS_URL}{club_id}/",
        json=update_payload,
        headers=headers
    )
    assert update_response.status_code in (200, 202), update_response.text
    assert update_response.json()["bookTitle"] == update_payload["bookTitle"]

    # DELETE
    delete_response = request_with_retry(
        "DELETE",
        f"{CLUBS_URL}{club_id}/",
        headers=headers
    )
    assert delete_response.status_code in (200, 204), delete_response.text

    # CHECK DELETE
    final_get_response = request_with_retry(
        "GET",
        f"{CLUBS_URL}{club_id}/",
        headers=headers
    )
    assert final_get_response.status_code == 404, final_get_response.text