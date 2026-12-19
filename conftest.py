
import pytest
import json
from pathlib import Path

from utils.api_client import APIClient

from config.config import (
    BASE_URL,
    TIMEOUT,
    AUTH_ENDPOINT,
    AUTH_USERNAME,
    AUTH_PASSWORD,
    BOOKING_ENDPOINT
)


@pytest.fixture
def api_client():
    client = APIClient(base_url=BASE_URL, timeout=TIMEOUT)
    yield client
    client.close()


@pytest.fixture
def booking_data():
    file_path = Path(__file__).parent / "test_data" / "booking_data.json"

    with open(file_path, "r") as file:
        data = json.load(file)

    return data


@pytest.fixture
def auth_token(api_client):
    payload = {
        "username": AUTH_USERNAME,
        "password": AUTH_PASSWORD
    }

    response = api_client.post(AUTH_ENDPOINT, json=payload)

    assert response.status_code == 200

    token = response.json()["token"]
    assert token

    return token


@pytest.fixture
def auth_headers(auth_token):
    return {"Cookie": f"token={auth_token}"}


@pytest.fixture
def created_booking(api_client, booking_data, auth_headers):

    # Setup: Create booking
    payload = booking_data["valid_booking"]

    response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    assert response.status_code == 200

    booking_id = response.json()["bookingid"]

    # Provide booking ID to test
    yield booking_id

    # Teardown: Delete booking only if it still exists
    get_response = api_client.get(
        f"{BOOKING_ENDPOINT}/{booking_id}"
    )

    if get_response.status_code == 200:

        delete_response = api_client.delete(
            f"{BOOKING_ENDPOINT}/{booking_id}",
            headers=auth_headers
        )

        assert delete_response.status_code == 201
