from abc import ABC, abstractmethod
from typing import List, Optional
from domain.entities import Book, Loan

class LibraryRepository(ABC):
    @abstractmethod
    def get_book_by_isbn(self, isbn: str) -> Optional[Book]:
        pass

    @abstractmethod
    def get_active_loan(self, user_id: str, isbn: str) -> Optional[Loan]:
        pass

    @abstractmethod
    def get_all_loans(self) -> List[Loan]:
        pass

    @abstractmethod
    def save_transaction(self, book: Book, loan: Loan, fine_amount: float):
        pass

    @abstractmethod
    def get_total_fines(self) -> float:
        pass


class MessageService(ABC):
    @abstractmethod
    def send_sms(self, user_id: str, text: str):
        pass