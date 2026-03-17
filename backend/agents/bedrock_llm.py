from crewai import LLM
from backend.core.bedrock_client import BedrockClient


class BedrockLLM(LLM):

    def __init__(self):
        self.client = BedrockClient()

    def call(self, prompt, **kwargs):

        response = self.client.invoke_model(prompt)

        return response