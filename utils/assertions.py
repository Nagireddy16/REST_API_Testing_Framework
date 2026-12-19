
import time


def assert_status_code(response, expected_status_code):
    """Validate HTTP response status code."""

    assert response.status_code == expected_status_code, (
        f"Expected status code {expected_status_code}, "
        f"but received {response.status_code}"
    )


def assert_json_keys(response, expected_keys):
    """Validate that expected keys exist in JSON response."""

    response_data = response.json()

    for key in expected_keys:
        assert key in response_data, (
            f"Expected key '{key}' was not found in response"
        )


def assert_json_data_type(response_data, key, expected_type):
    """Validate the data type of a JSON response field."""

    assert key in response_data, (
        f"Expected key '{key}' was not found in response"
    )

    assert isinstance(response_data[key], expected_type), (
        f"Expected '{key}' to be {expected_type.__name__}, "
        f"but received {type(response_data[key]).__name__}"
    )


def assert_content_type(response):
    """Validate that response content type is JSON."""

    content_type = response.headers.get("Content-Type", "")

    assert "application/json" in content_type, (
        f"Expected application/json, but received {content_type}"
    )


def assert_response_time(response, max_time=3.0):
    """Validate API response time."""

    assert response.elapsed.total_seconds() <= max_time, (
        f"Response time exceeded {max_time} seconds. "
        f"Actual time: {response.elapsed.total_seconds():.2f} seconds"
    )


def assert_response_contains_key(response_data, key):
    """Validate that a specific key exists in response data."""

    assert key in response_data, (
        f"Expected key '{key}' was not found in response"
    )


def assert_response_value(response_data, key, expected_value):
    """Validate a specific value in JSON response."""

    assert key in response_data, (
        f"Expected key '{key}' was not found in response"
    )

    assert response_data[key] == expected_value, (
        f"Expected {key} to be {expected_value}, "
        f"but received {response_data[key]}"
    )


def assert_response_is_json(response):
    """Validate JSON response content type."""

    assert_content_type(response)


def assert_response_is_list(response_data):
    """Validate that response data is a list."""

    assert isinstance(response_data, list), (
        f"Expected a list, but received {type(response_data).__name__}"
    )


def assert_response_is_dict(response_data):
    """Validate that response data is a dictionary."""

    assert isinstance(response_data, dict), (
        f"Expected a dictionary, but received "
        f"{type(response_data).__name__}"
    )
