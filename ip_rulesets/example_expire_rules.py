#!/usr/bin/env python3
"""
Example: Expire Rules in ELLIO EDL Ruleset

This example demonstrates how to expire rules that will expire within a
specified time threshold from an ELLIO EDL (External Dynamic List) ruleset.

Documentation: https://docs.ellio.tech/edl-management/API/expire-rules
"""

import http.client
import json


def expire_rules(ruleset_id, threshold, api_key, dry_run=True):
    """
    Expire rules that will expire within the specified time threshold.

    Args:
        ruleset_id (str): The UUID of the ruleset
        threshold (str): Time threshold (e.g., "5h", "10d", "2w")
        api_key (str): Your ELLIO API key
        dry_run (bool): If True, only return count without expiring (default: True)

    Returns:
        dict: API response containing expired_count, cutoff_time, threshold, dry_run
    """
    conn = http.client.HTTPSConnection("api.ellio.tech")

    payload = {
        "threshold": threshold,
        "dry_run": dry_run
    }

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'X-API-Key': api_key
    }

    conn.request("POST", f"/v1/edl/ip-rulesets/{ruleset_id}/rules:expire", json.dumps(payload), headers)
    res = conn.getresponse()
    data = res.read()

    response_text = data.decode("utf-8")

    if res.status >= 400:
        raise Exception(f"API request failed with status {res.status}: {response_text}")

    return json.loads(response_text)


if __name__ == '__main__':
    # Configuration
    RULESET_ID = "YOUR_RULESET_ID_HERE"
    API_KEY = "YOUR_API_KEY_HERE"

    # Example 1: Preview rules expiring within 5 hours (dry run)
    print("Example 1: Preview rules expiring within 5 hours")

    try:
        response = expire_rules(
            ruleset_id=RULESET_ID,
            threshold="5h",
            api_key=API_KEY,
            dry_run=True
        )
        print(f"Would expire {response['expired_count']} rules before {response['cutoff_time']}")
        print(f"Full response: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")

    # Example 2: Preview rules expiring within 10 days
    print("Example 2: Preview rules expiring within 10 days")

    try:
        response = expire_rules(
            ruleset_id=RULESET_ID,
            threshold="10d",
            api_key=API_KEY,
            dry_run=True
        )
        print(f"Would expire {response['expired_count']} rules before {response['cutoff_time']}")
        print(f"Full response: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")

    # Example 3: Preview rules expiring within 2 weeks
    print("Example 3: Preview rules expiring within 2 weeks")

    try:
        response = expire_rules(
            ruleset_id=RULESET_ID,
            threshold="2w",
            api_key=API_KEY,
            dry_run=True
        )
        print(f"Would expire {response['expired_count']} rules before {response['cutoff_time']}")
        print(f"Full response: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")

    # Example 4: Actually expire rules (dry_run=False)
    # WARNING: This will permanently expire the rules!
    # print("Example 4: Expire rules for real")
    #
    # try:
    #     response = expire_rules(
    #         ruleset_id=RULESET_ID,
    #         threshold="5h",
    #         api_key=API_KEY,
    #         dry_run=False
    #     )
    #     print(f"Expired {response['expired_count']} rules")
    #     print(f"Full response: {json.dumps(response, indent=2)}\n")
    # except Exception as e:
    #     print(f"Error: {e}\n")
