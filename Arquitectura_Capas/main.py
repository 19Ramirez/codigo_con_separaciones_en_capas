from infrastructure.persistence import JsonStudentRepository
from infrastructure.notifications import ConsoleNotificationService
from application.services import AcademicUseCase
from application.dtos import ProcessAcademicOperationDTO
from domain.exceptions import BusinessException

def main():
    print("--- INICIALIZANDO SISTEMA ACADEMICO (CLEAN ARCHITECTURE) ---")
    
    # Inyección de dependencias
    repository = JsonStudentRepository()
    notification_service = ConsoleNotificationService()
    academic_use_case = AcademicUseCase(repository, notification_service)

    # --- CASO DE USO 1: Procesar nota y pago de Juan Pérez (Flujo Normal) ---
    print("\n--- EJECUTANDO OPERACION 1 (Juan Perez) ---")
    dto_juan = ProcessAcademicOperationDTO(
        student_id="1725567890",
        subject="Programacion",
        grade=10.0,
        execute_finance=True,
        base_cost=100.0
    )
    try:
        academic_use_case.execute_operation(dto_juan)
    except BusinessException as e:
        print(f"[ERROR DE NEGOCIO]: {e}")

    # --- CASO DE USO 2: Procesar nota de María Inga (Beca Parcial con baja nota) ---
    print("\n--- EJECUTANDO OPERACIÓN 2 (Maria Inga) ---")
    dto_maria = ProcessAcademicOperationDTO(
        student_id="1725567891",
        subject="Matematicas",
        grade=2.0,
        execute_finance=True,
        base_cost=100.0
    )
    try:
        academic_use_case.execute_operation(dto_maria)
    except BusinessException as e:
        print(f"[ERROR DE NEGOCIO]: {e}")

    # --- REPORTE FINAL DESACOPLADO ---
    print("\n==============================================")
    print("REPORTES GENERALES DEL INSTITUTO (METODO LIMPIO)")
    print("==============================================")
    report = academic_use_case.generate_general_report()
    for row in report:
        print(f"Estudiante: {row.name} | ID: {row.student_id} | Promedio: {row.average:.2f} | Pagado: {row.is_paid}")
    
    total_caja = academic_use_case.get_total_revenue()
    print(f"Caja Total de Ingresos del Instituto: ${total_caja:.2f}")
    print("==============================================\n")

if __name__ == "__main__":
    main()