from crewai import Agent
from backend.agents.bedrock_llm import BedrockLLM
from backend.tools.medical_kb_tool import MedicalKnowledgeTool

llm = BedrockLLM()
kb_tool = MedicalKnowledgeTool()

specialty_agent = Agent(
    role="Medical Specialty Predictor",

    goal="""
    Determine the correct medical specialty using retrieved medical knowledge.
    """,

    backstory="""
    You are a senior medical consultant AI trained on clinical guidelines.
    """,

    tools=[kb_tool],

    llm=llm,

    verbose=True
)