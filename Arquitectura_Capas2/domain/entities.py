class Book:
    def __init__(self, isbn: str, title: str, copies: int, book_type: str):
        self.isbn = isbn
        self.title = title
        self.copies = copies
        self.type = book_type  # "Reserva" o "Regular"

    def loan_copy(self):
        if self.copies <= 0:
            from domain.exceptions import NoCopiesAvailableException
            raise NoCopiesAvailableException(self.title)
        self.copies -= 1

    def return_copy(self):
        self.copies += 1


class Loan:
    def __init__(self, user_id: str, isbn: str, date_str: str, is_returned: bool = False):
        self.user_id = user_id
        self.isbn = isbn
        self.date_str = date_str
        self.is_returned = is_returned

    def calculate_fine(self, days_delayed: int, book_type: str) -> float:
        if days_delayed <= 0:
            return 0.0
        base_fine = days_delayed * 2.50
        return base_fine * 2 if book_type == "Reserva" else base_fine