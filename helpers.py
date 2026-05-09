import random
import string
import requests

from config import LOGIN_URL


def random_string(length=8):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))


def random_username():
    return f"user_{random_string(8)}"


def get_access_token(username: str, password: str) -> str:
    response = requests.post(
        LOGIN_URL,
        json={
            "username": username,
            "password": password
        }
    )
    assert response.status_code == 200, f"Не удалось получить токен: {response.text}"
    return response.json()["access"]


def auth_headers(username: str, password: str) -> dict:
    token = get_access_token(username, password)
    return {
        "Authorization": f"Bearer {token}"
    }