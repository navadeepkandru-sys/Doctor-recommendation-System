from backend.agents.medical_crew import MedicalCrew


class SymptomService:

    def __init__(self):
        self.crew = MedicalCrew()

    def analyze(self, symptoms):

        result = self.crew.run(symptoms)

        return {
            "input": symptoms,
            "ai_analysis": result
        }