from backend.agents.medical_crew import MedicalCrew
from backend.tools.serpapi_scraper import SerpAPIDoctorSearch


def normalize_specialty(spec):
    spec = spec.lower()

    if "orthopedic" in spec:
        return "orthopedic"
    if "rheumatologist" in spec:
        return "rheumatologist"
    if "cardio" in spec:
        return "cardiologist"
    if "derma" in spec:
        return "dermatologist"

    return spec


class SymptomService:

    def __init__(self):
        self.crew = MedicalCrew()
        self.scraper = SerpAPIDoctorSearch()

    def analyze(self, symptoms, location):

        # Step 1: AI processing
        result = self.crew.run(symptoms, location)

        # Step 2: Normalize specialty
        specialty = normalize_specialty(result["specialty"])

        print("🎯 Normalized Specialty:", specialty)

        # Step 3: Fetch doctors
        doctors = self.scraper.search(specialty, location)

        # Step 4: Attach doctors
        result["doctors"] = doctors

        return result