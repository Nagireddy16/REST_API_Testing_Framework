
from config.config import BOOKING_ENDPOINT

from utils.assertions import (
    assert_status_code,
    assert_json_keys,
    assert_json_data_type,
    assert_content_type,
    assert_response_time
)


def test_booking_response_validation(api_client, booking_data):

    # Step 1: Prepare booking data
    payload = booking_data["valid_booking"]

    # Step 2: Send POST request
    response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    # Step 3: Validate status code
    assert_status_code(response, 200)

    # Step 4: Validate JSON response structure
    assert_json_keys(
        response,
        ["bookingid", "booking"]
    )

    response_data = response.json()

    # Step 5: Validate booking ID data type
    assert_json_data_type(
        response_data,
        "bookingid",
        int
    )

    # Step 6: Validate booking object data type
    assert_json_data_type(
        response_data,
        "booking",
        dict
    )

    booking = response_data["booking"]

    # Step 7: Validate individual booking fields
    assert_json_data_type(booking, "firstname", str)
    assert_json_data_type(booking, "lastname", str)
    assert_json_data_type(booking, "totalprice", int)
    assert_json_data_type(booking, "depositpaid", bool)
    assert_json_data_type(booking, "bookingdates", dict)

    # Step 8: Validate response headers
    assert_content_type(response)

    # Step 9: Validate response time
    assert_response_time(response, max_time=3.0)

    # Step 10: Validate nested booking dates
    assert "checkin" in booking["bookingdates"]
    assert "checkout" in booking["bookingdates"]

    # Step 11: Validate actual response values
    assert booking["firstname"] == payload["firstname"]
    assert booking["lastname"] == payload["lastname"]
    assert booking["totalprice"] == payload["totalprice"]
    assert booking["depositpaid"] == payload["depositpaid"]

