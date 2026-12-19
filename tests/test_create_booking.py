
import pytest

from config.config import BOOKING_ENDPOINT


@pytest.mark.smoke
@pytest.mark.regression
def test_create_booking(api_client, booking_data):

    # Get valid booking data
    payload = booking_data["valid_booking"]

    # Send POST request
    response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    # Validate status code
    assert response.status_code == 200

    # Validate response body
    response_data = response.json()

    assert "bookingid" in response_data
    assert isinstance(response_data["bookingid"], int)

    # Validate booking details
    booking_details = response_data["booking"]

    assert booking_details["firstname"] == payload["firstname"]
    assert booking_details["lastname"] == payload["lastname"]
    assert booking_details["totalprice"] == payload["totalprice"]
    assert booking_details["depositpaid"] == payload["depositpaid"]


@pytest.mark.regression
def test_create_booking_with_invalid_data(api_client, booking_data):

    # Get invalid booking data
    payload = booking_data["invalid_booking"]

    # Send POST request
    response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    # Validate API response
    assert response.status_code == 200

    response_data = response.json()

    assert "bookingid" in response_data
    assert "booking" in response_data


@pytest.mark.regression
@pytest.mark.parametrize(
    "firstname, lastname, totalprice, depositpaid",
    [
        ("Siva", "Tester", 1500, True),
        ("Ravi", "Developer", 2000, False),
        ("Krishna", "Automation", 3000, True)
    ]
)
def test_create_booking_with_multiple_data(
    api_client,
    auth_headers,
    firstname,
    lastname,
    totalprice,
    depositpaid
):

    payload = {
        "firstname": firstname,
        "lastname": lastname,
        "totalprice": totalprice,
        "depositpaid": depositpaid,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post(
        BOOKING_ENDPOINT,
        json=payload
    )

    assert response.status_code == 200

    response_data = response.json()

    assert "bookingid" in response_data

    booking_id = response_data["bookingid"]

    try:
        booking_details = response_data["booking"]

        assert booking_details["firstname"] == firstname
        assert booking_details["lastname"] == lastname
        assert booking_details["totalprice"] == totalprice
        assert booking_details["depositpaid"] == depositpaid

    finally:
        delete_response = api_client.delete(
            f"{BOOKING_ENDPOINT}/{booking_id}",
            headers=auth_headers
        )

        assert delete_response.status_code == 201
