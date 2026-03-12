from abc import ABC, abstractmethod
from app.domain.entities.user import User


class UserRepository(ABC):

    @abstractmethod
    def create_user(self, user: User):
        pass

    @abstractmethod
    def get_by_email(self, email: str):
        pass
