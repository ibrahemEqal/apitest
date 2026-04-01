from deepdiff import DeepDiff


def validate_create_user_response(response, expected_payload, status_code):
    """Validates the API response for creating a user against the expected payload."""
    assert response.status_code == status_code, (
        f"Invalid status code: expected {status_code}, got {response.status_code}: {response.text}"
    )

    if status_code == 200:
        response_data = response.json().get("data", {})

        actual = {
            "email": response_data.get("email"),
            "first_name": response_data.get("first_name"),
            "last_name": response_data.get("last_name"),
        }

        expected = {
            "email": expected_payload.get("email"),
            "first_name": expected_payload.get("first_name"),
            "last_name": expected_payload.get("last_name"),
        }

        diff = DeepDiff(expected, actual, ignore_order=True)
        assert not diff, f"Response does not match the expected payload. {diff}"


def validate_edit_user_response(response, expected_payload, status_code):
    """Validates the API response for editing a user against the expected payload."""
    assert response.status_code == status_code, (
        f"Invalid status code: expected {status_code}, got {response.status_code}: {response.text}"
    )

    response_json = response.json()

    if status_code == 200:
        response_data = response_json.get("data", {})

        actual = {
            "user_accesses": response_data.get("user_accesses"),
        }

        expected = {
            "user_accesses": expected_payload.get("access_types"),
        }

        diff = DeepDiff(expected, actual, ignore_order=True)
        assert not diff, (
            f"Response does not match the expected payload. "
            f"Diff: {diff}, Expected: {expected}, Actual: {actual}"
        )

    else:
        errors = response_json.get("errors", [])
        assert errors, f"Expected errors in response, got: {response_json}"

        actual_status = errors[0].get("status")
        assert int(actual_status) == status_code, (
            f"Expected error status {status_code}, got {actual_status}. Response: {response.text}"
        )
        
def validate_create_teamlive_user_response(response, expected_payload, status_code):
    expected_statuses = status_code if isinstance(status_code, (list, tuple, set)) else [status_code]

    assert response.status_code in expected_statuses, (
        f"Invalid status code: expected one of {expected_statuses}, "
        f"got {response.status_code}: {response.text}"
    )

# api/validators.py
from deepdiff import DeepDiff


def validate_create_teamlive_user_response(response, expected_payload, status_code):
    expected_statuses = status_code if isinstance(status_code, (list, tuple, set)) else [status_code]

    assert response.status_code in expected_statuses, (
        f"Invalid status code: expected one of {expected_statuses}, "
        f"got {response.status_code}: {response.text}"
    )

    if response.status_code == 200:
        response_json = response.json()
        response_data = response_json.get("data", {})

        actual = {
            "email": response_data.get("email"),
            "first_name": response_data.get("first_name"),
            "last_name": response_data.get("last_name"),
            "birth_date": response_data.get("date_of_birth"),   
        }

        expected = {
            "email": expected_payload.get("email"),
            "first_name": expected_payload.get("first_name"),
            "last_name": expected_payload.get("last_name"),
            "birth_date": expected_payload.get("birth_date"),
        }

        diff = DeepDiff(expected, actual, ignore_order=True)
        assert not diff, f"Response does not match expected payload. {diff}"

        diff = DeepDiff(expected, actual, ignore_order=True)
        assert not diff, f"Response does not match expected payload. {diff}"