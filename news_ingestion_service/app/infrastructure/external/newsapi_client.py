import requests

class NewsAPIClient:

    def fetch_news(self):
        url = "https://newsapi.org/v2/top-headlines"

        params = {
            "country": "us",
            "apiKey": "03ab0868651e4af787d371c90c8544e0"
        }

        response = requests.get(
            url,
            params=params,
            verify=False  # dev only
        )

        data = response.json()

        if data.get("status") != "ok":
            return []

        return data.get("articles", [])
