class FetchNewsUseCase:

    def __init__(self, news_client):
        self.news_client = news_client

    def execute(self):
        return self.news_client.fetch_news()
