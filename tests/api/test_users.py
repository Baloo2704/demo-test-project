## tests/test_users.py

import pytest 


def test_get_user_ok(api_client, base_url, test_logger):
    res = api_client.get(f"{base_url}/users/2", timeout=5)
    res.raise_for_status()
    payload = res.json()
    test_logger.info("Got user: %s", payload.get("data", {}).get("id"))
    assert payload["data"]["id"] == 2