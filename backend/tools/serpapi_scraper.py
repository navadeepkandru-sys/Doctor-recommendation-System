import os
from serpapi import GoogleSearch
from dotenv import load_dotenv

class SerpAPIDoctorSearch:

    def search(self, specialty, location):

        print(f"🎯 Searching REAL doctors for: {specialty} in {location}")

        params = {
            "engine": "google",   # ⚠️ KEEP THIS (your API returned valid local_results)
            "q": f"{specialty} doctor in {location}",
            "location": location,
            "api_key": os.getenv("SERPAPI_KEY")
        }

        search = GoogleSearch(params)
        results = search.get_dict()

        print("📦 FULL RESPONSE:", results)

        doctors = []

        # ✅ FIXED LINE
        local_results = results.get("local_results", {}).get("places", [])

        # ✅ REAL DOCTORS EXTRACTION
        for place in local_results[:5]:
            doctors.append({
                "name": place.get("title", "Unknown Doctor"),
                "rating": f"⭐ {place.get('rating', 'N/A')}",
                "address": place.get("address", location),
                "phone": place.get("phone", "N/A")
            })

        # ✅ FALLBACK ONLY IF EMPTY
        if not doctors:
            print("⚠️ Using organic fallback")

            organic = results.get("organic_results", [])

            for r in organic[:5]:
                doctors.append({
                    "name": r.get("title", "Doctor"),
                    "rating": "⭐ N/A",
                    "address": location
                })

        print("👨‍⚕️ FINAL DOCTORS:", doctors)

        return doctors