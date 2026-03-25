from playwright.sync_api import sync_playwright


class DrlogyScraper:

    def search(self, specialty, location):
        specialty = specialty.lower().replace(" ", "-")
        location = location.lower().replace(" ", "-")

        url = f"https://www.drlogy.com/doctors/{location}/{specialty}"

        doctors = []

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()

                page.goto(url, timeout=60000)

                # wait for doctor cards
                page.wait_for_timeout(5000)

                cards = page.query_selector_all(".doctor-card")

                for card in cards[:5]:
                    name = card.query_selector(".doctor-name")
                    clinic = card.query_selector(".clinic-name")

                    doctors.append({
                        "name": name.inner_text().strip() if name else "Unknown",
                        "clinic": clinic.inner_text().strip() if clinic else "N/A",
                        "location": location,
                        "source": "Drlogy"
                    })

                browser.close()

        except Exception as e:
            print("SCRAPER ERROR:", e)

        # fallback
        if not doctors:
            return [{
                "name": "No doctors found (fallback)",
                "clinic": "N/A",
                "location": location,
                "source": "system"
            }]

        return doctors