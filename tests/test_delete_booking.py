import pytest
from config.config import BOOKING_ENDPOINT

@pytest.mark.regression
def test_delete_booking(
    api_client,
    created_booking,
    auth_headers
):

    # Step 1: Get booking ID
    booking_id = created_booking

    # Step 2: Delete booking
    response = api_client.delete(
        f"{BOOKING_ENDPOINT}/{booking_id}",
        headers=auth_headers
    )

    # Step 3: Validate deletion
    assert response.status_code == 201

    # Step 4: Verify booking is deleted
    get_response = api_client.get(
        f"{BOOKING_ENDPOINT}/{booking_id}"
    )

    assert get_response.status_code == 404
