import requests


class OllamaClient:

    def __init__(self):
        self.url = "http://localhost:11434/api/generate"

    def invoke_model(self, prompt):

        response = requests.post(
            self.url,
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]