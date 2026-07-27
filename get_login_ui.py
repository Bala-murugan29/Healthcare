import json
import requests

with open(r"d:\Digital HealthCare\.agents\mcp.json", "r") as f:
    config = json.load(f)

server_config = config["mcpServers"]["21st"]
url = server_config["url"]
headers = server_config["headers"]
headers["Content-Type"] = "application/json"

payload = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
        "name": "get_component",
        "arguments": {"id": 5856}
    }
}
response = requests.post(url, headers=headers, json=payload)
data = response.json()
print("Keys:", data.get('result', {}).get('structuredContent', {}).keys())
