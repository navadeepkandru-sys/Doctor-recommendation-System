from crewai import Agent
from backend.agents.bedrock_llm import BedrockLLM

llm = BedrockLLM()

scheduling_agent = Agent(
    role="Appointment Scheduling Agent",
    goal="Schedule appointments with recommended doctors",
    backstory="""
    You manage hospital appointment systems.
    Schedule appointments efficiently.
    """,
    llm=llm,
    verbose=True
)