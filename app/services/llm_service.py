from langchain_ollama import ChatOllama
from app.core.config import settings
from app.core.logging import logger


class LLMService:
    """
    Production-grade LLM Service
    Handles all interactions with the LLM (Ollama)
    """

    def __init__(self):
        try:
            logger.info("Initializing LLM Service...")

            self.llm = ChatOllama(
                model=settings.LLM_MODEL,
                temperature=0.3,
                base_url="http://localhost:11434",
            )

            logger.info(f"LLM initialized with model: {settings.LLM_MODEL}")

        except Exception as e:
            logger.error(f"Error initializing LLM: {e}")
            raise e

    def get_llm(self):
        """
        Returns LLM instance (for agents/tools)
        """
        return self.llm

    def generate_response(self, prompt: str) -> str:
        """
        Direct LLM call (for testing / fallback)
        """
        try:
            logger.info(f"Generating response for prompt: {prompt}")

            response = self.llm.invoke(prompt)

            return response.content

        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return "Error generating response from LLM"