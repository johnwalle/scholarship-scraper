# scrapers/site1_scraper.py
import requests
from bs4 import BeautifulSoup

class Site1Scraper:
    def __init__(self):
        self.url = "https://www.scholarshipsads.com/scholarships-in-italy"

    def fetch_page(self):
        try:
            response = requests.get(self.url)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print(f"Error fetching page: {e}")
            return None

    def parse_data(self, html):
        soup = BeautifulSoup(html, "lxml")
        scholarships = []

        # Loop through all <h3> tags with <a>
        for h3 in soup.find_all("h3"):
            a_tag = h3.find("a", href=True)
            if not a_tag:
                continue

            title = a_tag.get_text(strip=True)
            link = a_tag["href"]

            # Get additional info from the next <ul>
            info = {}
            ul = h3.find_next_sibling("ul")
            if ul:
                for li in ul.find_all("li"):
                    text = li.get_text(strip=True)
                    if "Fully Funded" in text:
                        info["funding"] = text
                    elif "PhD" in text or "Bachelor" in text or "Master" in text:
                        info["degree"] = text
                    elif "International" in text or "Students" in text:
                        info["eligibility"] = text
                    elif "Italy" in text:  # Adjust for other locations
                        info["location"] = text

            scholarships.append({
                "title": title,
                "link": link,
                **info
            })

        return scholarships

    def run(self):
        html = self.fetch_page()
        if html:
            data = self.parse_data(html)
            print(f"Found {len(data)} scholarships")
            return data
        return []

