import requests

# Sends a request to create a new user
def create_user(base_url, headers, brand_id, payload):
    """Sends a POST request to the API to create a new user with the specified brand ID and payload."""
    create_endpoint = f"/anubis-manager/api/v1/brands/{brand_id}/users"
    url = base_url + create_endpoint
    return requests.post(url, headers=headers, json=payload)

# Sends a request to update an existing user
def edit_user(base_url, headers, user_id, brand_id, payload):
    """Sends a PUT request to update an existing user."""
    edit_endpoint = f"/anubis-manager/api/v1/brands/{brand_id}/users/{user_id}"
    url = base_url + edit_endpoint
    return requests.put(url, headers=headers, json=payload)

def create_teamlive_user(base_url, headers, brand_id, payload):
    """Sends a POST request to create a new user for TeamLive."""
    endpoint = f"/team/api/v1/teamlive/brands/{brand_id}/users"
    url = base_url + endpoint
    return requests.post(url, headers=headers, json=payload)