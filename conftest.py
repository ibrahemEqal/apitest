import os
import random
import string

import pytest
import requests
from dotenv import load_dotenv

from api.auth import get_cognito_access_token

load_dotenv()


@pytest.fixture(scope="session")
def auth_token():
    """
    Authorization header value. Uses ACCESS_TOKEN from the environment if set;
    otherwise signs in via Cognito (see api.auth.get_cognito_access_token).
    """
    try:
        access_token = get_cognito_access_token()
    except ValueError as e:
        pytest.fail(
            f"ACCESS_TOKEN is not set and Cognito env is incomplete: {e}"
        )
    except RuntimeError as e:
        pytest.fail(f"Cognito did not return an access token: {e}")
    except requests.RequestException as e:
        pytest.fail(f"Cognito InitiateAuth request failed: {e}")
    return f"Bearer {access_token}"


@pytest.fixture(scope="session")
def base_url():
    url = os.getenv("BASE_URL")
    if not url:
        pytest.fail("BASE_URL environment variable is not set")
    return url

@pytest.fixture(scope="function")
def api_headers(auth_token):
    return {
        "Authorization": auth_token,
        "Content-Type": "application/json"
    }
    
@pytest.fixture(scope="function")
def teamlive_headers(auth_token):
    return {
        "Authorization": auth_token,
        "Content-Type": "application/json;charset=UTF-8",
    }
    
def pytest_collection_modifyitems(items):
    """
    Modify collected test items to dynamically add markers and Allure labels
    based on test case parameters and location.

    This hook is called after test items have been collected and allows for modifying the
    items before they are executed. This method:
    1. Adds markers specified in test case parameters
    2. Organizes Allure reports by POS channel (Epic), Module (Feature), and Test Case (Story)
    3. Sets up Allure suite hierarchy (Parent Suite > Suite > Sub Suite)
    4. Handles production skipping logic

    Args:
        items (list[pytest.Item]): A list of collected test items.
    """
    # pylint: disable=protected-access
    for item in items:
        if hasattr(item, "callspec"):
            test_case = item.callspec.params.get("test_case")
            if test_case and "markers" in test_case:
                marker = test_case["markers"]
                item.add_marker(marker)
