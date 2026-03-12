from abc import ABC, abstractmethod
from typing import List
from app.domain.entities.signal import Signal

class SignalRepository(ABC):
    @abstractmethod
    def add_signal(self, signal: Signal):
        pass

    @abstractmethod
    def list_signals(self) -> List[Signal]:
        pass