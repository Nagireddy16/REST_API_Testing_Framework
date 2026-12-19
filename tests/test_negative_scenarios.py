import pytest
from config.config import (
    BOOKING_ENDPOINT,
    AUTH_ENDPOINT,
    AUTH_USERNAME,
    AUTH_PASSWORD
)


@pytest.mark.negative
@pytest.mark.parametrize(
    "booking_id",
    [
        999999999,
        888888888,
        777777777
    ]
)
def test_get_booking_invalid_id(api_client, booking_id):

    response = api_client.get(
        f"{BOOKING_ENDPOINT}/{booking_id}"
    )

    assert response.status_code == 404

@pytest.mark.negative
def test_create_booking_missing_field(api_client, booking_data):

    payload = booking_data["valid_booking"].copy()
    payload.pop("lastname")

    response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    assert response.status_code == 500



@pytest.mark.negative
def test_create_booking_invalid_data_type(api_client, booking_data):

    # Step 1: Prepare booking data
    payload = booking_data["valid_booking"].copy()

    # Step 2: Provide incorrect data type
    payload["totalprice"] = "invalid_price"

    # Step 3: Send POST request
    response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    # Step 4: Validate response status
    assert response.status_code == 200

    # Step 5: Validate response structure
    response_data = response.json()

    assert "bookingid" in response_data
    assert "booking" in response_data

    # Step 6: Validate actual API behavior
    assert response_data["booking"]["totalprice"] is None


@pytest.mark.negative
def test_update_booking_without_auth(api_client, booking_data):

    payload = booking_data["valid_booking"]

    create_response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    update_payload = payload.copy()
    update_payload["firstname"] = "Updated Tester"

    update_response = api_client.put(
        f"{BOOKING_ENDPOINT}/{booking_id}",
        json=update_payload
    )

    assert update_response.status_code == 403

@pytest.mark.negative
def test_delete_booking_invalid_id(api_client, auth_headers):

    response = api_client.delete(
        f"{BOOKING_ENDPOINT}/999999999",
        headers=auth_headers
    )

    assert response.status_code == 405