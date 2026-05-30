class BusinessException(Exception):
    """Excepción base para reglas de negocio."""
    pass

class StudentNotFoundException(BusinessException):
    def __init__(self, student_id: str):
        super().__init__(f"El estudiante con ID {student_id} no existe en el sistema.")

class InvalidGradeException(BusinessException):
    def __init__(self, grade: float):
        super().__init__(f"La nota {grade} es inválida. Debe estar entre 0.0 y 10.0.")