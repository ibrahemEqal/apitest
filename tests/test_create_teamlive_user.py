import os
import pytest
import random
import string
from datetime import date

from api.users_api import create_teamlive_user
from api.validators import validate_create_teamlive_user_response


random_email = f"{''.join(random.choices(string.ascii_lowercase + string.digits, k=8))}@test.com"
under_18_birth_date = date(date.today().year - 17, date.today().month, date.today().day).isoformat()


test_cases = [
    {
        "id": "Verify creating TeamLive user successfully with full valid data",
        "status_code": 200,
        "brand_id": os.getenv("TEAMLIVE_BRAND_ID", "10947494"),
        "payload": {
            "location": {
                "country": {"code": "QA"},
                "street": "salfeet",
                "suite": "kifilharis",
                "city_as_text": "kifilhris",
                "postal_code": "233",
                "county": "dfds"
            },
            "gender": "MALE",
            "birth_date": "2004-11-30",
            "title": "DR",
            "first_name": "ibrahem",
            "middle_name": "M",
            "last_name": "test",
            "ssn": "123456789",
            "email": random_email,
            "pay_type": {
                "type": "HOURLY",
                "cross_location_edit_mode": "FIXED"
            },
            "is_scheduling_member": {
                "value": True
            },
            "schedulable": "REGULAR",
            "hire_date": "2026-02-17",
            "effective_date": "2026-02-17",
            "report_to": {
                "user_id": int(os.getenv("TEAMLIVE_REPORT_TO_USER_ID", "719484969"))
            },
            "known_as": "ibrahem",
            "max_weekly_hours": {
                "value": 8,
                "start_date": "2026-02-17",
                "working_pattern": {
                    "days_count": None,
                    "working_pattern_days": []
                }
            },
            "position": {
                "code": "performance-qa-engineer",
                "tipped": {
                    "is_tipped": True
                },
                "pay_rate": {
                    "rate": 40
                }
            },
            "is_tipped": {
                "name": "Yes",
                "value": True
            },
            "payroll_id": "112233",
            "bank_accounts": [
                {
                    "account_number": "1122",
                    "account_type": "CHECKING",
                    "routing_number": "1122",
                    "bank_name": "ibrahem"
                }
            ],
            "employment_type": "AGENCY_WORKER"
        }
    },
    {
        "id": "Verify creating TeamLive user with non-existing brand id",
        "status_code": [403, 404],
        "brand_id": "999999",
        "payload": {
            "location": {
                "country": {"code": "QA"},
                "street": "salfeet",
                "suite": "kifilharis",
                "city_as_text": "kifilhris",
                "postal_code": "233",
                "county": "dfds"
            },
            "gender": "MALE",
            "birth_date": "2004-11-30",
            "title": "DR",
            "first_name": "ibrahem",
            "middle_name": "M",
            "last_name": "test",
            "ssn": "123456789",
            "email": f"brand_{random.randint(1000,9999)}@test.com",
            "pay_type": {
                "type": "HOURLY",
                "cross_location_edit_mode": "FIXED"
            },
            "is_scheduling_member": {
                "value": True
            },
            "schedulable": "REGULAR",
            "hire_date": "2026-02-17",
            "effective_date": "2026-02-17",
            "report_to": {
                "user_id": int(os.getenv("TEAMLIVE_REPORT_TO_USER_ID", "719484969"))
            },
            "known_as": "ibrahem",
            "max_weekly_hours": {
                "value": 8,
                "start_date": "2026-02-17",
                "working_pattern": {
                    "days_count": None,
                    "working_pattern_days": []
                }
            },
            "position": {
                "code": "performance-qa-engineer",
                "tipped": {
                    "is_tipped": True
                },
                "pay_rate": {
                    "rate": 40
                }
            },
            "is_tipped": {
                "name": "Yes",
                "value": True
            },
            "payroll_id": "112233",
            "bank_accounts": [
                {
                    "account_number": "1122",
                    "account_type": "CHECKING",
                    "routing_number": "1122",
                    "bank_name": "ibrahem"
                }
            ],
            "employment_type": "AGENCY_WORKER"
        }
    },
    {
        "id": "Verify creating TeamLive user without email",
        "status_code": [200],
        "brand_id": os.getenv("TEAMLIVE_BRAND_ID", "10947494"),
        "payload": {
            "location": {
                "country": {"code": "QA"},
                "street": "salfeet",
                "suite": "kifilharis",
                "city_as_text": "kifilhris",
                "postal_code": "233",
                "county": "dfds"
            },
            "gender": "MALE",
            "birth_date": "2004-11-30",
            "title": "DR",
            "first_name": "ibrahem",
            "middle_name": "M",
            "last_name": "test",
            "ssn": "123456789",
            "pay_type": {
                "type": "HOURLY",
                "cross_location_edit_mode": "FIXED"
            },
            "is_scheduling_member": {
                "value": True
            },
            "schedulable": "REGULAR",
            "hire_date": "2026-02-17",
            "effective_date": "2026-02-17",
            "report_to": {
                "user_id": int(os.getenv("TEAMLIVE_REPORT_TO_USER_ID", "719484969"))
            },
            "known_as": "ibrahem",
            "max_weekly_hours": {
                "value": 8,
                "start_date": "2026-02-17",
                "working_pattern": {
                    "days_count": None,
                    "working_pattern_days": []
                }
            },
            "position": {
                "code": "performance-qa-engineer",
                "tipped": {
                    "is_tipped": True
                },
                "pay_rate": {
                    "rate": 40
                }
            },
            "is_tipped": {
                "name": "Yes",
                "value": True
            },
            "payroll_id": "112233",
            "bank_accounts": [
                {
                    "account_number": "1122",
                    "account_type": "CHECKING",
                    "routing_number": "1122",
                    "bank_name": "ibrahem"
                }
            ],
            "employment_type": "AGENCY_WORKER"
        }
    },
    {
        "id": "Verify creating TeamLive user with existing email",
        "status_code": [422],
        "brand_id": os.getenv("TEAMLIVE_BRAND_ID", "10947494"),
        "payload": {
            "location": {
                "country": {"code": "QA"},
                "street": "salfeet",
                "suite": "kifilharis",
                "city_as_text": "kifilhris",
                "postal_code": "233",
                "county": "dfds"
            },
            "gender": "MALE",
            "birth_date": "2004-11-30",
            "title": "DR",
            "first_name": "ibrahem",
            "middle_name": "M",
            "last_name": "test",
            "ssn": "123456789",
            "email": os.getenv("EXISTING_USER_EMAIL", "ibrahem@test.com"),
            "pay_type": {
                "type": "HOURLY",
                "cross_location_edit_mode": "FIXED"
            },
            "is_scheduling_member": {
                "value": True
            },
            "schedulable": "REGULAR",
            "hire_date": "2026-02-17",
            "effective_date": "2026-02-17",
            "report_to": {
                "user_id": int(os.getenv("TEAMLIVE_REPORT_TO_USER_ID", "719484969"))
            },
            "known_as": "ibrahem",
            "max_weekly_hours": {
                "value": 8,
                "start_date": "2026-02-17",
                "working_pattern": {
                    "days_count": None,
                    "working_pattern_days": []
                }
            },
            "position": {
                "code": "performance-qa-engineer",
                "tipped": {
                    "is_tipped": True
                },
                "pay_rate": {
                    "rate": 40
                }
            },
            "is_tipped": {
                "name": "Yes",
                "value": True
            },
            "payroll_id": "112233",
            "bank_accounts": [
                {
                    "account_number": "1122",
                    "account_type": "CHECKING",
                    "routing_number": "1122",
                    "bank_name": "ibrahem"
                }
            ],
            "employment_type": "AGENCY_WORKER"
        }
    },
    {
        "id": "Verify creating TeamLive user with age less than 18",
        "status_code": [200],
        "brand_id": os.getenv("TEAMLIVE_BRAND_ID", "10947494"),
        "payload": {
            "location": {
                "country": {"code": "QA"},
                "street": "salfeet",
                "suite": "kifilharis",
                "city_as_text": "kifilhris",
                "postal_code": "233",
                "county": "dfds"
            },
            "gender": "MALE",
            "birth_date": under_18_birth_date,
            "title": "DR",
            "first_name": "ibrahem",
            "middle_name": "M",
            "last_name": "test",
            "ssn": "123456789",
            "email": f"under18_{random.randint(1000,9999)}@test.com",
            "pay_type": {
                "type": "HOURLY",
                "cross_location_edit_mode": "FIXED"
            },
            "is_scheduling_member": {
                "value": True
            },
            "schedulable": "REGULAR",
            "hire_date": "2026-02-17",
            "effective_date": "2026-02-17",
            "report_to": {
                "user_id": int(os.getenv("TEAMLIVE_REPORT_TO_USER_ID", "719484969"))
            },
            "known_as": "ibrahem",
            "max_weekly_hours": {
                "value": 8,
                "start_date": "2026-02-17",
                "working_pattern": {
                    "days_count": None,
                    "working_pattern_days": []
                }
            },
            "position": {
                "code": "performance-qa-engineer",
                "tipped": {
                    "is_tipped": True
                },
                "pay_rate": {
                    "rate": 40
                }
            },
            "is_tipped": {
                "name": "Yes",
                "value": True
            },
            "payroll_id": "112233",
            "bank_accounts": [
                {
                    "account_number": "1122",
                    "account_type": "CHECKING",
                    "routing_number": "1122",
                    "bank_name": "ibrahem"
                }
            ],
            "employment_type": "AGENCY_WORKER"
        }
    }
]


@pytest.mark.parametrize(
    "test_case", test_cases, ids=[case["id"] for case in test_cases]
)
def test_create_teamlive_user(base_url, teamlive_headers, test_case):
    response = create_teamlive_user(
        base_url=base_url,
        headers=teamlive_headers,
        brand_id=test_case.get("brand_id"),
        payload=test_case.get("payload")
    )

    validate_create_teamlive_user_response(
        response=response,
        expected_payload=test_case.get("payload"),
        status_code=test_case.get("status_code")
    )