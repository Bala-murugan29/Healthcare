import requests
import json
import time
import os

url = "https://stitch.googleapis.com/mcp"
api_key = os.environ.get("GCP_API_KEY", "YOUR_GCP_API_KEY_HERE")
headers = {
    "X-Goog-Api-Key": api_key,
    "Content-Type": "application/json"
}

def call_tool(method, args):
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": method,
            "arguments": args
        }
    }
    response = requests.post(url, headers=headers, json=payload)
    return response.json()

print("Creating project...")
res = call_tool("create_project", {"title": "Digital Healthcare Auth"})
project_id = None
try:
    project_id = res['result']['content'][0]['text'] # This might be JSON string
    try:
        project_data = json.loads(project_id)
        project_id = project_data.get('id') or project_data.get('name').split('/')[-1]
    except:
        pass
    print("Project result:", res)
except:
    print("Error parsing project", res)

if project_id:
    print(f"Generating login screen in project {project_id}...")
    res2 = call_tool("generate_screen_from_text", {
        "projectId": project_id,
        "prompt": "A modern glassmorphism login page with email, password fields, and a submit button. Premium healthcare look."
    })
    
    with open('stitch_result.json', 'w') as f:
        json.dump(res2, f, indent=2)
    print("Saved to stitch_result.json")

