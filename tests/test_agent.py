from app.services.agent_service import AgentService

agent = AgentService()

query = "Explain in simple words what overfitting means in machine learning."

response = agent.run(query)

print("\nFinal Answer:\n", response)