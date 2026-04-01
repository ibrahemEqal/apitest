import os
import pytest
import random
import string

from api.users_api import create_user
from api.validators import validate_create_user_response


def generate_random_string():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))


test_cases = [
    {
        "id": "Verify the creation of a new user with all required fields and using email not exist on the system before",
        "status_code": 200,
        "payload": {
            "access_types": ["SOURCE_HIRE", "TEAM_LIVE"],
            "brands": [{"id": "10145225"}],
            "first_name": generate_random_string(),
            "last_name": generate_random_string(),
            "email": f"{generate_random_string()}.{generate_random_string()}@test.com",
        },
        "brand_id": "10145225"
    },
    {
        "id": "Verify the creation of a new user with all required fields and using email already exist on the system",
        "status_code": 400,
        "payload": {
            "access_types": ["SOURCE_HIRE", "TEAM_LIVE"],
            "brands": [{"id": "10145225"}],
            "first_name": "huz",
            "last_name": "gp4",
            "email": "huz@gp4.com",
        },
        "brand_id": "10145225"
    },
]


@pytest.mark.parametrize(
    "test_case", test_cases, ids=[case["id"] for case in test_cases]
)
def test_create_user(base_url, api_headers, test_case):
    response = create_user(
        base_url=base_url,
        headers=api_headers,
        brand_id=test_case.get("brand_id"),
        payload=test_case.get("payload")
    )

    validate_create_user_response(
        response,
        test_case.get("payload"),
        status_code=test_case.get("status_code")
    )