import requests


class GoogleDoctorSearch:

    def __init__(self):
        self.api_key = "YOUR_GOOGLE_MAPS_API_KEY"

    def search(self, specialty, location):

        query = f"{specialty} doctor near {location}"

        url = "https://maps.googleapis.com/maps/api/place/textsearch/json"

        params = {
            "query": query,
            "key": self.api_key
        }

        response = requests.get(url, params=params)
        data = response.json()

        doctors = []

        for r in data.get("results", [])[:5]:
            doctors.append({
                "name": r.get("name"),
                "address": r.get("formatted_address"),
                "rating": r.get("rating"),
            })

        return doctors