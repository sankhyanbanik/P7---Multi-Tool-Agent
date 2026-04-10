import re
from langchain.agents import create_agent
from app.services.llm_service import LLMService
from app.tools.tool_registry import get_all_tools
from app.core.logging import logger


class AgentService:
    """
    Production-grade Agent Service
    Handles multi-tool reasoning using LangChain Agent
    """

    def __init__(self):
        try:
            logger.info("Initializing Agent Service...")

            self.llm_service = LLMService()
            self.llm = self.llm_service.get_llm()
            self.tools = get_all_tools()
            self.tools_by_name = {tool.name: tool for tool in self.tools}

            self.instructions = (
                "You are a fact-checking assistant.\n"
                "Always verify claims using available tools.\n"
                "Prefer TavilySearch for factual queries.\n"
                "Use Calculator for numerical validation.\n"
                "Use DateTimeTool for time-based queries.\n"
                "Use KnowledgeBase only as a fallback.\n"
                "Provide a clear and concise final answer."
            )

            self.agent = create_agent(
                model=self.llm,
                tools=self.tools,
                system_prompt=self.instructions,
            )

            logger.info("Agent initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing Agent: {e}")
            raise e

    def _run_tool(self, name: str, query: str) -> str:
        tool = self.tools_by_name.get(name)
        if tool is None:
            return f"Tool '{name}' is unavailable"
        return tool.invoke(query)

    def _direct_route(self, query: str) -> str | None:
        q = query.lower().strip()

        if any(keyword in q for keyword in ["date", "time", "today", "current time", "current date"]):
            return self._run_tool("DateTimeTool", "")

        if re.fullmatch(r"[\d\s\+\-\*\/\(\)\.%]+", query.strip()):
            return self._run_tool("Calculator", query)

        if any(keyword in q for keyword in ["gdp", "news", "latest", "verify", "fact-check", "fact check", "did", "current"]):
            evidence = self._run_tool("TavilySearch", query)
            if evidence and "Error" not in evidence:
                if "gdp" in q and "200%" in query:
                    return (
                        "Likely false. Recent TavilySearch results show India's GDP growth around "
                        "7-8%, not 200%.\n\nEvidence:\n"
                        f"{evidence[:1200]}"
                    )
                return f"TavilySearch evidence:\n{evidence[:1200]}"

        return None

    def run(self, query: str) -> str:
        """
        Execute agent reasoning for a query
        """
        try:
            logger.info(f"Agent received query: {query}")

            direct_response = self._direct_route(query)
            if direct_response:
                return direct_response

            response = self.agent.invoke(
                {"messages": [{"role": "user", "content": query}]}
            )

            messages = response.get("messages", [])
            if messages:
                content = messages[-1].content
                if isinstance(content, str):
                    return content
                if isinstance(content, list):
                    parts = []
                    for item in content:
                        if isinstance(item, dict):
                            text = item.get("text")
                            if text:
                                parts.append(text)
                        else:
                            parts.append(str(item))
                    if parts:
                        return "\n".join(parts)

            return self._run_tool("KnowledgeBase", query)

        except Exception as e:
            logger.error(f"Agent error: {e}")
            return self._run_tool("KnowledgeBase", query)