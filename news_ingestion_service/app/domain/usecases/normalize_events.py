class NormalizeEventsUseCase:

    def __init__(self, repository):
        self.repository = repository

    def execute(self, events):

        for event in events:

            if event.title and not self.repository.exists_by_title(event.title):
                self.repository.save_event(event)
