from langchain_core.tools import Tool
from app.services.llm_service import LLMService


def knowledge_lookup(query: str) -> str:
    """
    Use LLM internal knowledge (fallback)
    """
    llm_service = LLMService()
    return llm_service.generate_response(query)


def get_knowledge_tool():
    return Tool(
        name="KnowledgeBase",
        func=knowledge_lookup,
        description=(
            "Useful for answering general knowledge questions when no external data is needed. "
            "Use this as a fallback if other tools are not applicable."
        ),
    )