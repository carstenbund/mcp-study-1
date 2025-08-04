from tools.mcp_client import call_tool

def run_search(query):
    return call_tool("SearchIndexTool", query.model_dump())
