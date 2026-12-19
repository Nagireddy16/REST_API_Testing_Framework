
import pytest

from config.config import BOOKING_ENDPOINT

from utils.assertions import (
    assert_status_code,
    assert_response_contains_key
)
@pytest.mark.smoke
@pytest.mark.regression
def test_get_all_bookings(api_client):

    response = api_client.get(BOOKING_ENDPOINT)

    # Validate HTTP status code
    assert_status_code(response, 200)

    # Validate response content type
    assert "application/json" in response.headers.get(
        "Content-Type", ""
    )

    # Validate response body
    booking_data = response.json()

    assert isinstance(booking_data, list)

    # Validate booking IDs
    for booking in booking_data:
        assert "bookingid" in booking
        assert isinstance(booking["bookingid"], int)


@pytest.mark.regression
def test_get_booking_with_invalid_id(api_client):

    response = api_client.get(
        f"{BOOKING_ENDPOINT}/999999999"
    )

    # Invalid booking ID should return 404
    assert_status_code(response, 404)


@pytest.mark.smoke
@pytest.mark.regression
def test_get_booking_by_id(api_client, created_booking):

    # Retrieve an existing booking
    response = api_client.get(
        f"{BOOKING_ENDPOINT}/{created_booking}"
    )

    # Validate status code
    assert_status_code(response, 200)

    # Validate response data
    response_data = response.json()

    assert_response_contains_key(response_data, "firstname")
    assert_response_contains_key(response_data, "lastname")
    assert_response_contains_key(response_data, "totalprice")
    assert_response_contains_key(response_data, "bookingdates")
