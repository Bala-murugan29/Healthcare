import sys
import json
import requests
import argparse

def main():
    parser = argparse.ArgumentParser(description="Call MCP tools via HTTP POST")
    parser.add_argument("--server", required=True, choices=["21st", "stitch"], help="Which MCP server to use")
    parser.add_argument("--tool", required=True, help="Name of the tool to call")
    parser.add_argument("--args", default="{}", help="JSON string of tool arguments")
    
    args = parser.parse_args()
    
    try:
        with open(r"d:\Digital HealthCare\.agents\mcp.json", "r") as f:
            config = json.load(f)
    except Exception as e:
        print(f"Failed to read mcp.json: {e}")
        return
        
    server_config = config.get("mcpServers", {}).get(args.server)
    if not server_config:
        print(f"Server {args.server} not found in config")
        return
        
    url = server_config.get("url") or server_config.get("serverUrl")
    headers = server_config.get("headers", {})
    headers["Content-Type"] = "application/json"
    
    try:
        tool_args = json.loads(args.args)
    except Exception as e:
        print(f"Failed to parse args as JSON: {e}")
        return
        
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": f"tools/call",
        "params": {
            "name": args.tool,
            "arguments": tool_args
        }
    }
    
    print(f"Calling {args.tool} on {args.server}...")
    response = requests.post(url, headers=headers, json=payload)
    print(f"Status: {response.status_code}")
    try:
        data = response.json()
        print(json.dumps(data, indent=2))
    except:
        print(response.text)

if __name__ == "__main__":
    main()
