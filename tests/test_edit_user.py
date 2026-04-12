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
    },
    {
        "id": "Verify updating a user with empty payload",
        "status_code": 500,
        "payload": {}
    },
    {
        "id": "Verify updating a user without access_types",
        "status_code": [400, 422],
        "payload": {
            "brands": [{"id": os.getenv("BRAND_ID")}]
        }
    },
    {
        "id": "Verify updating a user without brands",
        "status_code": 500,
        "payload": {
            "access_types": ["SOURCE_HIRE"]
        }
    },
    {
        "id": "Verify updating a user with empty brands list",
        "status_code": [400, 422],
        "payload": {
            "access_types": ["SOURCE_HIRE"],
            "brands": []
        }
    },
    {
        "id": "Verify updating a user with empty access_types list",
        "status_code": 200,
        "payload": {
            "access_types": [],
            "brands": [{"id": os.getenv("BRAND_ID")}]
        }
    },
    {
        "id": "Verify updating a user with invalid access type",
        "status_code": [400, 422],
        "payload": {
            "access_types": ["INVALID_ACCESS_TYPE"],
            "brands": [{"id": os.getenv("BRAND_ID")}]
        }
    },
    {
        "id": "Verify updating a user with null brand id",
        "status_code": 403,
        "payload": {
            "access_types": ["SOURCE_HIRE"],
            "brands": [{"id": None}]
        },
        "markers" : pytest.mark.edit_user
    }
]


@pytest.mark.edit_user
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