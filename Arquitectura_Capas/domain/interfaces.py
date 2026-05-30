from abc import ABC, abstractmethod
from typing import List, Optional
from domain.entities import Student

class StudentRepository(ABC):
    @abstractmethod
    def get_by_id(self, student_id: str) -> Optional[Student]:
        pass

    @abstractmethod
    def get_all(self) -> List[Student]:
        pass

    @abstractmethod
    def save(self, student: Student):
        pass

    @abstractmethod
    def get_total_revenue(self) -> float:
        pass

    @abstractmethod
    def update_revenue(self, amount: float):
        pass


class NotificationService(ABC):
    @abstractmethod
    def send_email(self, to_email: str, subject: str, body: str):
        pass