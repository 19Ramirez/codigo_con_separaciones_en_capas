class LoanOperationDTO:
    def __init__(self, user_id: str, isbn: str, operation_type: str, dias_retraso: int = 0):
        self.user_id = user_id
        self.isbn = isbn
        self.operation_type = operation_type  # "PRESTAMO" o "DEVOLUCION"  
        self.days_delayed = dias_retraso

class ActiveLoanReportDTO:
    def __init__(self, user_id: str, book_title: str, isbn: str):
        self.user_id = user_id
        self.book_title = book_title
        self.isbn = isbn