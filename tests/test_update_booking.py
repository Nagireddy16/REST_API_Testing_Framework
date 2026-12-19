
import pytest
import copy

from config.config import (
    BOOKING_ENDPOINT,
    AUTH_ENDPOINT,
    AUTH_USERNAME,
    AUTH_PASSWORD
)


@pytest.mark.regression

def test_update_booking(
    api_client,
    booking_data,
    created_booking,
    auth_headers
):

    # Step 1: Get existing booking ID
    booking_id = created_booking

    # Step 2: Prepare updated booking data
    payload = booking_data["valid_booking"].copy()

    payload["firstname"] = "Updated Tester"

    # Step 3: Update booking
    response = api_client.put(
        f"{BOOKING_ENDPOINT}/{booking_id}",
        json=payload,
        headers=auth_headers
    )

    # Step 4: Validate response
    assert response.status_code == 200

    # Step 5: Verify updated booking
    get_response = api_client.get(
        f"{BOOKING_ENDPOINT}/{booking_id}"
    )

    assert get_response.status_code == 200

    assert (
        get_response.json()["firstname"]
        == "Updated Tester"
    )
