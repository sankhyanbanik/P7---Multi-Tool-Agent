from app.tools.tavily_tool import get_tavily_tool
from app.tools.calculator_tool import get_calculator_tool
from app.tools.datetime_tool import get_datetime_tool
from app.tools.knowledge_tool import get_knowledge_tool


def get_all_tools():
    """
    Central registry of all tools
    """
    return [
        get_tavily_tool(),
        get_calculator_tool(),
        get_datetime_tool(),
        get_knowledge_tool(),
    ]