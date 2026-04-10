from app.tools.tool_registry import get_all_tools

tools = get_all_tools()

for tool in tools:
    print(tool.name)