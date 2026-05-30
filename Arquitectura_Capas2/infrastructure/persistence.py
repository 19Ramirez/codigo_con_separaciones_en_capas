import json
from typing import List, Optional
from domain.interfaces import LibraryRepository
from domain.entities import Book, Loan

class JsonLibraryRepository(LibraryRepository):
    def __init__(self, file_path: str = "dump_biblioteca.json"):
        self.file_path = file_path
        self._books = {
            "978-1": Book("978-1", "Clean Code", 1, "Reserva"),
            "978-2": Book("978-2", "Python Avanzado", 3, "Regular")
        }
        self._loans = [
            Loan("user123", "978-2", "2026-05-01", False)
        ]
        self._total_fines = 25.0
        self._sync_disk()

    def _sync_disk(self):
        data = {
            "libros": [{"isbn": b.isbn, "titulo": b.title, "copias": b.copies, "tipo": b.type} for b in self._books.values()],
            "prestamos": [{"user_id": l.user_id, "isbn": l.isbn, "fecha": l.date_str, "devuelto": l.is_returned} for l in self._loans],
            "total_multas": self._total_fines
        }
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def get_book_by_isbn(self, isbn: str) -> Optional[Book]:
        return self._books.get(isbn)

    def get_active_loan(self, user_id: str, isbn: str) -> Optional[Loan]:
        for loan in self._loans:
            if loan.user_id == user_id and loan.isbn == isbn and not loan.is_returned:
                return loan
        return None

    def get_all_loans(self) -> List[Loan]:
        return self._loans

    def save_transaction(self, book: Book, loan: Loan, fine_amount: float):
        self._books[book.isbn] = book
        # Si es un nuevo préstamo, lo añadimos; si es actualización, ya está en la lista por referencia
        if loan not in self._loans:
            self._loans.append(loan)
        self._total_fines += fine_amount
        self._sync_disk()

    def get_total_fines(self) -> float:
        return self._total_fines