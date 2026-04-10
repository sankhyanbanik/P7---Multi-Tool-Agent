from tavily import TavilyClient
from langchain_core.tools import Tool
from app.core.config import settings
from app.core.logging import logger


def tavily_search(query: str) -> str:
    """
    Search real-time information using Tavily API
    """
    try:
        client = TavilyClient(api_key=settings.TAVILY_API_KEY)

        response = client.search(
            query=query,
            search_depth="advanced",
            max_results=3
        )

        results = []
        for res in response.get("results", []):
            results.append(f"{res['title']}: {res['content']}")

        return "\n".join(results)

    except Exception as e:
        logger.error(f"Tavily error: {e}")
        return "Error fetching search results"


def get_tavily_tool():
    return Tool(
        name="TavilySearch",
        func=tavily_search,
        description=(
            "Useful for searching real-time information from the web. "
            "Use this for verifying facts, news, or any external information."
        ),
    )