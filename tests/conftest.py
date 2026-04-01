import os
import random
import string
import pytest
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope="module")
def auth_token():
    access_token=os.getenv("ACCESS_TOKEN")
    if not access_token:
        pytest.fail("ACCESS_TOKEN enviroment variable is not set")
    return f"Bearer {access_token}"


@pytest.fixture(scope="module")
def base_url():
    url = os.getenv("BASE_URL")
    if not url:
        pytest.fail("BASE_URL environment variable is not set")
    return url

@pytest.fixture(scope="module")
def api_headers(auth_token):
    return {
        "Authorization": auth_token,
        "Content-Type": "application/json"
    }
    
@pytest.fixture(scope="module")
def teamlive_headers(auth_token):
    return {
        "Authorization": auth_token,
        "Content-Type": "application/json;charset=UTF-8",
        "accept": "*/*",
        "force-csrf": "true",
        "origin": "https://dev.harridev.com",
        "referer": "https://dev.harridev.com/",
        "x-csrftoken": "undefined",
        "x-referrer-page": "https://dev.harridev.com/core-hr/people-list"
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