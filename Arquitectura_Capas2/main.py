from infrastructure.persistence import JsonLibraryRepository
from infrastructure.notifications import SmsNotificationService
from application.services import LibraryUseCase
from application.dtos import LoanOperationDTO

def main():
    # Inyección de Dependencias (DIP)
    repo = JsonLibraryRepository()
    messenger = SmsNotificationService()
    library_service = LibraryUseCase(repo, messenger)

    print("--- PRESTANDO LIBRO ---")
    dto_prestamo = LoanOperationDTO(user_id="user456", isbn="978-1", operation_type="PRESTAMO")
    library_service.process_transaction(dto_prestamo)

    print("\n--- DEVOLVIENDO CON RETRASO CRÍTICO (Libro Reserva) ---")
    dto_devolucion = LoanOperationDTO(user_id="user123", isbn="978-2", operation_type="DEVOLUCION", dias_retraso=4)
    library_service.process_transaction(dto_devolucion)

    # Impresión de Reportes Limpios
    print("\n==============================================")
    print("REPORTES DE PRESTAMOS ACTIVOS (CLEAN ARCHITECTURE)")
    print("==============================================")
    reporte = library_service.generate_active_loans_report()
    for item in reporte:
        print(f"Usuario: {item.user_id} tiene asignado el libro: '{item.book_title}' [ISBN: {item.isbn}]")
    
    print(f"Caja Historica de Multas Totales: ${repo.get_total_fines():.2f}")
    print("==============================================\n")

if __name__ == "__main__":
    main()