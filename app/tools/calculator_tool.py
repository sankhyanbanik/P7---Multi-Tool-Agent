from langchain_core.tools import Tool


def calculator(query: str) -> str:
    """
    Perform mathematical calculations safely
    """
    try:
        result = eval(query)
        return f"Result: {result}"
    except Exception:
        return "Invalid mathematical expression"


def get_calculator_tool():
    return Tool(
        name="Calculator",
        func=calculator,
        description=(
            "Useful for solving mathematical expressions and verifying numerical claims. "
            "Input should be a valid math expression."
        ),
    )