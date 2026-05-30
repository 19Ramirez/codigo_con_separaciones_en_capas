from typing import List
from domain.interfaces import StudentRepository, NotificationService
from domain.exceptions import StudentNotFoundException
from application.dtos import ProcessAcademicOperationDTO, StudentReportDTO

class AcademicUseCase:
    def __init__(self, repository: StudentRepository, notifier: NotificationService):
        self.repository = repository
        self.notifier = notifier

    def execute_operation(self, dto: ProcessAcademicOperationDTO):
        # 1. Buscar estudiante utilizando abstracciones
        student = self.repository.get_by_id(dto.student_id)
        if not student:
            raise StudentNotFoundException(dto.student_id)

        # 2. Aplicar lógica de negocio del dominio
        student.add_grade(dto.subject, dto.grade)
        current_average = student.calculate_average()

        # 3. Lógica financiera orquestada
        if dto.execute_finance:
            if not student.is_paid:
                final_cost = dto.base_cost
                # Penalización por bajo rendimiento a becados parciales
                if student.type == "Beca Parcial" and current_average < 7.0:
                    final_cost += 50.0
                
                student.mark_as_paid()
                self.repository.update_revenue(final_cost)

        # 4. Guardar cambios en persistencia (Inversión de dependencias)
        self.repository.save(student)

        # 5. Notificar de forma desacoplada
        email_body = f"Estimado {student.name}, su estado académico ha sido actualizado. Promedio: {current_average:.2f}"
        self.notifier.send_email(student.email, "Actualización Académica", email_body)

    def generate_general_report(self) -> List[StudentReportDTO]:
        students = self.repository.get_all()
        report = []
        for s in students:
            report.append(
                StudentReportDTO(
                    student_id=s.id,
                    name=s.name,
                    average=s.calculate_average(),
                    is_paid=s.is_paid
                )
            )
        return report

    def get_total_revenue(self) -> float:
        return self.repository.get_total_revenue()