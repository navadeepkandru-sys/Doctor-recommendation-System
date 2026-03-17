from crewai import Agent
from backend.agents.bedrock_llm import BedrockLLM

llm = BedrockLLM()

doctor_agent = Agent(
    role="Doctor Recommendation Agent",
    goal="Find the best doctor for a given specialty",
    backstory="""
    You have access to hospital doctor databases.
    Recommend the best available doctor.
    """,
    llm=llm,
    verbose=True
)