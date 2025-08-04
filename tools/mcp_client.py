import requests
from config import BASE_CONFIG

def call_tool(tool_name: str, params: dict):
    url = f"{BASE_CONFIG['mcp_url']}/{tool_name}"
    response = requests.post(url, json=params)
    return response.json()
