import requests
import os

url = "https://stitch.googleapis.com/mcp"
api_key = os.environ.get("GCP_API_KEY", "YOUR_GCP_API_KEY_HERE")
headers = {
    "X-Goog-Api-Key": api_key,
    "Content-Type": "application/json"
}

payload = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/list",
    "params": {}
}

print("Sending POST request to tools/list...")
response = requests.post(url, headers=headers, json=payload)
print(f"Status: {response.status_code}")
data = response.json()
print("Tools listed successfully:")
print(json.dumps(data.get("result", {}).get("tools", []), indent=2))
