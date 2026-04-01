import os
import pytest

from api.users_api import edit_user
from api.validators import validate_edit_user_response


test_cases = [
    {
        "id": "Verify updating a user's access type successfully",
        "status_code": 200,
        "payload": {
            "access_types": ["SOURCE_HIRE"],
            "brands": [{"id": os.getenv("BRAND_ID")}]
        }
    },
    {
        "id": "Verify updating a user with unauthorized brand id",
        "status_code": 403,
        "payload": {
            "access_types": ["SOURCE_HIRE"],
            "brands": [{"id": 999999}]
        }
    }
]


@pytest.mark.parametrize(
    "test_case", test_cases, ids=[case["id"] for case in test_cases]
)
def test_edit_user(base_url, api_headers, test_case):
    """Tests editing a user and validates the response."""

    response = edit_user(
        base_url=base_url,
        headers=api_headers,
        user_id=os.getenv("USER_ID"),
        brand_id=os.getenv("BRAND_ID"),
        payload=test_case.get("payload")
    )

    validate_edit_user_response(
        response,
        test_case.get("payload"),
        status_code=test_case.get("status_code")
    )