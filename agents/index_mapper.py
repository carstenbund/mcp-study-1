from tools.mcp_client import call_tool

def get_field_mapping(index: str):
    return call_tool("IndexMappingTool", {"index": index})
