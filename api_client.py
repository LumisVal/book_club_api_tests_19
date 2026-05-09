import time
import pytest
import requests


def request_with_retry(method, url, retries=3, delay=2, **kwargs):
    response = None

    for attempt in range(retries):
        response = requests.request(method, url, **kwargs)

        if response.status_code not in (502, 503):
            return response

        if attempt < retries - 1:
            time.sleep(delay)

    pytest.skip(f"Сервис временно недоступен: {response.status_code}")