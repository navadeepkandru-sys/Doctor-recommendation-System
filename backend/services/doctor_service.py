class DoctorService:

    def get_doctors_by_specialty(self, specialty: str):

        doctors_db = {
            "cardiology": [
                {"name": "Dr. Sharma", "hospital": "Apollo"},
                {"name": "Dr. Mehta", "hospital": "Fortis"}
            ],
            "dermatology": [
                {"name": "Dr. Rao", "hospital": "Care Hospital"}
            ],
            "neurology": [
                {"name": "Dr. Singh", "hospital": "AIIMS"}
            ]
        }

        return doctors_db.get(specialty.lower(), [{"name": "General Physician"}])