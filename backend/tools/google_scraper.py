import requests
from bs4 import BeautifulSoup


class GoogleDoctorScraper:

    def search(self, specialty, location):
        try:
            query = f"{specialty} doctor in {location}"

            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            response = requests.get(url, headers=headers)

            soup = BeautifulSoup(response.text, "html.parser")

            doctors = []

            # Google result titles
            results = soup.select("h3")

            for r in results[:5]:
                name = r.get_text()

                doctors.append({
                    "name": name,
                    "rating": "⭐ 4.x",
                    "address": location
                })

            return doctors

        except Exception as e:
            print("ERROR:", e)
            return []