from app.domain.entities.event import Event

class ExtractEventsUseCase:

    def __init__(self, nlp_engine):
        self.nlp_engine = nlp_engine

    def execute(self, articles):
        events = []

        for article in articles:

            # 🔥 SAFE VALUE HANDLING
            title = article.get("title") or ""
            description = article.get("description") or ""
            content = article.get("content") or ""

            text = title + " " + description + " " + content

            entities = self.nlp_engine.extract_entities(text)

            location = ""
            date = ""

            for e in entities:
                if e.get("label") == "location":
                    location = e.get("text", "")
                if e.get("label") == "date":
                    date = e.get("text", "")

            event = Event(
                title=title,
                description=description,
                location=location,
                date=date,
                source=(article.get("source") or {}).get("name", "")
            )

            events.append(event)

        return events
