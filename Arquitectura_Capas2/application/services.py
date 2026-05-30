from typing import List
from domain.interfaces import LibraryRepository, MessageService
from domain.exceptions import BookNotFoundException, LibraryException
from domain.entities import Loan
from application.dtos import LoanOperationDTO, ActiveLoanReportDTO

class LibraryUseCase:
    def __init__(self, repository: LibraryRepository, messenger: MessageService):
        self.repository = repository
        self.messenger = messenger

    def process_transaction(self, dto: LoanOperationDTO):
        book = self.repository.get_book_by_isbn(dto.isbn)
        if not book:
            raise BookNotFoundException(dto.isbn)

        fine_to_charge = 0.0
        loan_record = None

        if dto.operation_type == "PRESTAMO":
            book.loan_copy()
            loan_record = Loan(dto.user_id, book.isbn, "2026-05-20")
            msg = f"Préstamo confirmado de: {book.title}"

        elif dto.operation_type == "DEVOLUCION":
            loan_record = self.repository.get_active_loan(dto.user_id, dto.isbn)
            if not loan_record:
                raise LibraryException("No existe un préstamo activo para esta transacción.")
            
            loan_record.is_returned = True
            book.return_copy()
            fine_to_charge = loan_record.calculate_fine(dto.days_delayed, book.type)
            msg = f"Devolución procesada. Multa cargada: ${fine_to_charge}"

        # Guardar todo de forma atómica a través del repositorio abstracto
        self.repository.save_transaction(book, loan_record, fine_to_charge)
        
        # Enviar notificación desacoplada
        self.messenger.send_sms(dto.user_id, msg)

    def generate_active_loans_report(self) -> List[ActiveLoanReportDTO]:
        all_loans = self.repository.get_all_loans()
        report = []
        for loan in all_loans:
            if not loan.is_returned:
                book = self.repository.get_book_by_isbn(loan.isbn)
                title = book.title if book else "Desconocido"
                report.append(ActiveLoanReportDTO(loan.user_id, title, loan.isbn))
        return report