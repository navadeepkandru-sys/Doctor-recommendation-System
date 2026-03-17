from crewai import Agent
from backend.agents.bedrock_llm import BedrockLLM
from backend.tools.medical_kb_tool import MedicalKnowledgeTool

llm = BedrockLLM()
kb_tool = MedicalKnowledgeTool()

symptom_agent = Agent(
    role="Medical Symptom Analysis Agent",

    goal="""
    Understand symptoms and retrieve relevant medical knowledge
    before making conclusions
    """,

    backstory="""
    You are a medical AI trained on clinical research.
    Always retrieve knowledge before answering.
    """,

    tools=[kb_tool],

    llm=llm,

    verbose=True
)