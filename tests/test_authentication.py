
import pytest

from config.config import (
    AUTH_ENDPOINT,
    AUTH_USERNAME,
    AUTH_PASSWORD
)

@pytest.mark.authentication
def test_valid_authentication(api_client):

    # Step 1: Prepare valid credentials
    payload = {
        "username": AUTH_USERNAME,
        "password": AUTH_PASSWORD
    }

    # Step 2: Send authentication request
    response = api_client.post(
        AUTH_ENDPOINT,
        json=payload
    )

    # Step 3: Validate response
    assert response.status_code == 200

    response_data = response.json()

    assert "token" in response_data
    assert response_data["token"] is not None
    assert len(response_data["token"]) > 0


@pytest.mark.parametrize(
    "payload",
    [
        {
            "username": "wronguser",
            "password": AUTH_PASSWORD
        },
        {
            "username": AUTH_USERNAME,
            "password": "wrongpassword"
        },
        {
            "username": "",
            "password": AUTH_PASSWORD
        },
        {
            "username": AUTH_USERNAME,
            "password": ""
        },
        {}
    ]
)
@pytest.mark.authentication
def test_invalid_authentication(api_client, payload):

    # Step 1: Send invalid credentials
    response = api_client.post(
        AUTH_ENDPOINT,
        json=payload
    )

    # Step 2: Validate HTTP status
    assert response.status_code == 200

    # Step 3: Validate error response
    response_data = response.json()

    assert "reason" in response_data
    assert response_data["reason"] == "Bad credentials"
