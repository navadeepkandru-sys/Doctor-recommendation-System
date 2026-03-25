from backend.tools.drlogy_scraper import DrlogyScraper
from backend.core.ollama_client import OllamaClient


class MedicalCrew:

    def __init__(self):
        self.llm = OllamaClient()
        self.scraper = DrlogyScraper()

    def run(self, input_text, location):

        # 1️⃣ Extract symptoms
        symptoms_prompt = f"Extract key symptoms from: {input_text}"
        symptoms = self.llm.invoke_model(symptoms_prompt)

        # 2️⃣ Predict specialty
        specialty_prompt = f"Symptoms: {symptoms}. Which medical specialist?"
        specialty = self.llm.invoke_model(specialty_prompt)

        # 3️⃣ Fetch doctors
        doctors = self.scraper.search(specialty, location)

        return {
            "symptoms": symptoms,
            "specialty": specialty,
            "doctors": doctors
        }