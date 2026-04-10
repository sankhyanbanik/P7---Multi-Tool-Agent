from app.services.llm_service import LLMService

llm_service = LLMService()

response = llm_service.generate_response(
    "Explain what is artificial intelligence in one sentence"
)

print(response)