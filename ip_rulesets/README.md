# ELLIO EDL Ruleset - Add IPs Example

This example demonstrates how to add IP addresses and CIDR ranges to an ELLIO EDL (External Dynamic List) ruleset using the batch operation API.

## Prerequisites

- Valid ELLIO API key with `read_write` permission
- Active EDL Management plan
- Ruleset ID (UUID format)

## API Documentation

Full API documentation: [https://docs.ellio.tech/edl-management/API/batch-rule-operation](https://docs.ellio.tech/edl-management/API/batch-rule-operation)

## Usage

### Basic Example

```python
import http.client
import json

def add_ips_to_ruleset(ruleset_id, ips, api_key, expires_in_days=30, name=None):
    conn = http.client.HTTPSConnection("api.ellio.tech")

    payload = {
        "expires_in_days": expires_in_days,
        "action": "add",
        "ips": ips,
        "conflict_resolution": "extend",
        "verbose": True
    }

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

# Add IPs to ruleset
response = add_ips_to_ruleset(
    ruleset_id="your-ruleset-id",
    ips=["198.51.100.1", "203.0.113.0/24"],
    api_key="your-api-key-here",
    expires_in_days=30,
    name="example-block"
)

print(json.dumps(response, indent=2))
```

### Running the Example

1. Clone or download the example file:

   ```bash
   wget https://raw.githubusercontent.com/ELLIO-Technology/your-repo/main/example_add_ips.py
   ```

2. Edit the configuration variables:

   ```python
   RULESET_ID = "your-ruleset-id-here"
   API_KEY = "your-api-key-here"
   ```

3. Run the example:

   ```bash
   python3 example_add_ips.py
   ```

## API Parameters

### Required Parameters

- `action` (string): Must be `"add"` for adding IPs
- `ips` (array): List of IP addresses or CIDR ranges to add

### Optional Parameters

- `expires_in_days` (integer): Number of days until rules expire (default: 30)
- `expires_at` (string): ISO 8601 timestamp for expiration (alternative to `expires_in_days`)
- `name` (string): Label/name for the rules
- `conflict_resolution` (string): How to handle existing IPs
  - `"extend"`: Extend expiration date if IP already exists
  - `"skip"`: Skip IPs that already exist
  - `"replace"`: Replace existing IP rules (used for making permanent rules transient/temporary)
- `verbose` (boolean): Return detailed response

## Authentication

Use the `X-API-Key` header with your ELLIO API key:

```python
headers = {
    'X-API-Key': 'your-api-key-here'
}
```

## Response Format

Successful response (HTTP 200):

```json
{
  "added": 10,
  "updated": 2,
  "skipped": 1,
  "errors": [],
  "details": [
    {
      "ip": "198.51.100.1",
      "status": "added",
      "rule_id": 12345
    }
  ]
}
```

## Example Use Cases

### 1. Add Single IP

```python
response = add_ips_to_ruleset(
    ruleset_id="your-ruleset-id",
    ips=["198.51.100.42"],
    api_key="your-api-key",
    expires_in_days=30
)
```

### 2. Add Multiple IPs

```python
response = add_ips_to_ruleset(
    ruleset_id="your-ruleset-id",
    ips=["198.51.100.1", "198.51.100.2", "198.51.100.3"],
    api_key="your-api-key",
    expires_in_days=7,
    name="temporary-block"
)
```

### 3. Add CIDR Ranges

```python
response = add_ips_to_ruleset(
    ruleset_id="your-ruleset-id",
    ips=["203.0.113.0/24", "198.51.100.0/25"],
    api_key="your-api-key",
    expires_in_days=90,
    name="network-block"
)
```

### 4. Import from Threat Intelligence Feed

```python
# Read IPs from file
with open('threat_feed.txt', 'r') as f:
    ips = [line.strip() for line in f if line.strip()]

# Add to ruleset
response = add_ips_to_ruleset(
    ruleset_id="your-ruleset-id",
    ips=ips,
    api_key="your-api-key",
    expires_in_days=1,
    name="threat-feed-import"
)
```

## Error Handling

```python
try:
    response = add_ips_to_ruleset(
        ruleset_id="your-ruleset-id",
        ips=["198.51.100.1"],
        api_key="your-api-key"
    )
    print(f"Successfully added {response.get('added', 0)} IPs")
except Exception as e:
    print(f"Error: {e}")
```

## HTTP Status Codes

- `200 OK`: Operation completed successfully
- `400 Bad Request`: Invalid request parameters
- `401 Unauthorized`: Invalid or missing API key
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Ruleset not found

## Notes

- All IP addresses in the examples use RFC 5737 documentation ranges (198.51.100.0/24, 203.0.113.0/24, 192.0.2.0/24)
- The API supports both individual IPs and CIDR notation
- Maximum recommended batch size: 1000 IPs per request
- Use `conflict_resolution: "extend"` to automatically extend expiration dates for existing IPs

## License

This example is provided as-is for demonstration purposes.
