import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    LLM_MODEL = os.getenv("LLM_MODEL", "qwen2.5")
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

    AGENT_SYSTEM_PROMPT = os.getenv(
        "AGENT_SYSTEM_PROMPT",
        "You are a fact-checking assistant.\n"
        "Always verify claims using available tools.\n"
        "Prefer TavilySearch for factual queries.\n"
        "Use Calculator for numerical validation.\n"
        "Use DateTimeTool for time-based queries.\n"
        "Use KnowledgeBase only as a fallback.\n"
        "Provide a clear and concise final answer.",
    )
    AGENT_ENABLE_DIRECT_ROUTING = os.getenv("AGENT_ENABLE_DIRECT_ROUTING", "true").lower() == "true"
    AGENT_VERBOSE = os.getenv("AGENT_VERBOSE", "false").lower() == "true"


settings = Settings()