import os
from typing import Any, Optional

import requests

DEFAULT_COGNITO_IDP_URL = "https://cognito-idp-fips.us-east-1.amazonaws.com/"


def get_cognito_access_token(
    *,
    username: Optional[str] = None,
    password: Optional[str] = None,
    client_id: Optional[str] = None,
    api_key: Optional[str] = None,
    system_name: Optional[str] = None,
    cognito_url: Optional[str] = None,
    timeout: float = 30.0,
) -> str:
    """
    Call Cognito InitiateAuth (USER_PASSWORD_AUTH) and return the access token.

    Values default from environment: COGNITO_USERNAME, COGNITO_PASSWORD,
    COGNITO_CLIENT_ID, COGNITO_CLIENT_METADATA_API_KEY, optional COGNITO_SYSTEM_NAME
    (default FE), COGNITO_IDP_URL (default FIPS us-east-1 endpoint).
    """
    url = cognito_url or os.getenv("COGNITO_IDP_URL", DEFAULT_COGNITO_IDP_URL)
    client_id = client_id or os.getenv("COGNITO_CLIENT_ID")
    username = username or os.getenv("COGNITO_USERNAME")
    password = password or os.getenv("COGNITO_PASSWORD")
    api_key = api_key or os.getenv("COGNITO_CLIENT_METADATA_API_KEY")
    system_name = "FE"

    missing = [
        name
        for name, val in (
            ("COGNITO_CLIENT_ID", client_id),
            ("COGNITO_USERNAME", username),
            ("COGNITO_PASSWORD", password),
            ("COGNITO_CLIENT_METADATA_API_KEY", api_key),
        )
        if not val
    ]
    if missing:
        raise ValueError(f"Missing required configuration: {', '.join(missing)}")

    headers = {
        "Content-Type": "application/x-amz-json-1.0",
        "x-amz-target": "AWSCognitoIdentityProviderService.InitiateAuth",
    }
    payload: dict[str, Any] = {
        "AuthFlow": "USER_PASSWORD_AUTH",
        "ClientId": client_id,
        "AuthParameters": {
            "USERNAME": username,
            "PASSWORD": password,
        },
        "ClientMetadata": {
            "api_key": api_key,
            "systemName": system_name,
        },
    }

    response = requests.post(url, headers=headers, json=payload, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    auth_result = data.get("AuthenticationResult") or {}
    token = auth_result.get("AccessToken")
    if not token:
        raise RuntimeError(
            f"Cognito did not return AccessToken (response keys: {list(data.keys())})"
        )
    return token
