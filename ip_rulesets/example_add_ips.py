#!/usr/bin/env python3
"""
Example: Add IPs to ELLIO EDL Ruleset

This example demonstrates how to add multiple IP addresses to an ELLIO
EDL (External Dynamic List) ruleset using the batch operation API.

Documentation: https://docs.ellio.tech/edl-management/API/batch-rule-operation
"""

import http.client
import json

def add_ips_to_ruleset(ruleset_id, ips, api_key, expires_in_days=30, name=None):
    """
    Add multiple IPs to an EDL ruleset using batch operation.

    Args:
        ruleset_id (str): The UUID of the ruleset to add IPs to
        ips (list): List of IP addresses or CIDR ranges (e.g., ["198.51.100.1", "203.0.113.0/24"])
        api_key (str): Your ELLIO API key
        expires_in_days (int): Number of days until the rules expire (default: 30, None for no expiration)
        name (str): Optional name/label for the rules

    Returns:
        dict: API response containing the operation results
    """
    conn = http.client.HTTPSConnection("api.ellio.tech")

    payload = {
        "action": "add",
        "ips": ips,
        "conflict_resolution": "extend",
        "verbose": True
    }

    if expires_in_days is not None:
        payload["expires_in_days"] = expires_in_days

    if name:
        payload["name"] = name

    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'X-API-Key': api_key
    }

    conn.request("POST", f"/v1/edl/ip-rulesets/{ruleset_id}/rules:batch", json.dumps(payload), headers)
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

    # Example 1: Add a single IP address
    print("Example 1: Adding a single IP address")
    single_ip = ["198.51.100.42"]

    try:
        response = add_ips_to_ruleset(
            ruleset_id=RULESET_ID,
            ips=single_ip,
            api_key=API_KEY,
            expires_in_days=30,
            name="example-block"
        )
        print(f"Success: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")

    # Example 2: Add multiple IPs
    print("Example 2: Adding multiple IP addresses")
    multiple_ips = [
        "198.51.100.1",
        "198.51.100.2",
        "198.51.100.3"
    ]

    try:
        response = add_ips_to_ruleset(
            ruleset_id=RULESET_ID,
            ips=multiple_ips,
            api_key=API_KEY,
            expires_in_days=7,
            name="temporary-block"
        )
        print(f"Success: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")

    # Example 3: Add CIDR ranges
    print("Example 3: Adding CIDR ranges")
    cidr_ranges = [
        "203.0.113.0/24",
        "198.51.100.0/25"
    ]

    try:
        response = add_ips_to_ruleset(
            ruleset_id=RULESET_ID,
            ips=cidr_ranges,
            api_key=API_KEY,
            expires_in_days=90,
            name="network-block"
        )
        print(f"Success: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")

    # Example 4: Mix of IPs and CIDR ranges
    print("Example 4: Adding mix of IPs and CIDR ranges")
    mixed_list = [
        "198.51.100.10",
        "198.51.100.20",
        "203.0.113.0/28",
        "192.0.2.100"
    ]

    try:
        response = add_ips_to_ruleset(
            ruleset_id=RULESET_ID,
            ips=mixed_list,
            api_key=API_KEY,
            expires_in_days=14,
            name="mixed-block"
        )
        print(f"Success: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")

    # Example 5: Add IPs without expiration (permanent block)
    print("Example 5: Adding IPs without expiration")
    permanent_ips = [
        "198.51.100.50",
        "198.51.100.51"
    ]

    try:
        response = add_ips_to_ruleset(
            ruleset_id=RULESET_ID,
            ips=permanent_ips,
            api_key=API_KEY,
            expires_in_days=None,  # No expiration
            name="permanent-block"
        )
        print(f"Success: {json.dumps(response, indent=2)}\n")
    except Exception as e:
        print(f"Error: {e}\n")
