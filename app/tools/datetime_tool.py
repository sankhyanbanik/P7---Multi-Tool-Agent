from datetime import datetime
from langchain_core.tools import Tool


def get_current_datetime(_: str) -> str:
    """
    Returns current date and time
    """
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")


def get_datetime_tool():
    return Tool(
        name="DateTimeTool",
        func=get_current_datetime,
        description=(
            "Useful for getting current date and time. "
            "Use this when questions involve time, date, or temporal reasoning."
        ),
    )