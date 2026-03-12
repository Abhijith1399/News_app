from abc import ABC, abstractmethod

class EventRepository(ABC):

    @abstractmethod
    def save_event(self, event):
        pass

    @abstractmethod
    def get_all_events(self):
        pass

    @abstractmethod
    def exists_by_title(self, title):
        pass
