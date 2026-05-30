import json
from typing import List, Optional, Dict
from domain.interfaces import StudentRepository
from domain.entities import Student

class JsonStudentRepository(StudentRepository):
    def __init__(self, file_path: str = "dump_sistema.json"):
        self.file_path = file_path
        # Simulación de BD en memoria interna que sincroniza con el JSON
        self._students: Dict[str, Student] = {}
        self._total_revenue = 0.0
        self._init_mock_data()

    def _init_mock_data(self):
        # Inicialización de la base de datos simulada
        s1 = Student("1725567890", "Juan Perez", "Regular", "juan.perez@yavirac.edu.ec", True)
        s1.add_grade("Matemáticas", 8.5)
        s1.add_grade("Matemáticas", 7.0)
        s1.add_grade("Programación", 9.0)
        s1.add_grade("Programación", 9.5)

        s2 = Student("1725567891", "Maria Inga", "Beca Parcial", "maria.inga@yavirac.edu.ec", False)
        s2.add_grade("Matemáticas", 6.0)
        s2.add_grade("Matemáticas", 5.5)
        s2.add_grade("Programación", 4.0)
        s2.add_grade("Programación", 5.0)

        self._students[s1.id] = s1
        self._students[s2.id] = s2
        self._total_revenue = 150.0
        self._save_to_disk()

    def _save_to_disk(self):
        # Transforma las entidades en un formato JSON plano estructurado
        data = {
            "estudiantes": [
                {
                    "id": s.id, "nombre": s.name, "tipo": s.type, 
                    "correo": s.email, "pagado": s.is_paid, "calificaciones": s.grades
                } for s in self._students.values()
            ],
            "ingresos": self._total_revenue
        }
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def get_by_id(self, student_id: str) -> Optional[Student]:
        return self._students.get(student_id)

    def get_all(self) -> List[Student]:
        return list(self._students.values())

    def save(self, student: Student):
        self._students[student.id] = student
        self._save_to_disk()

    def get_total_revenue(self) -> float:
        return self._total_revenue

    def update_revenue(self, amount: float):
        self._total_revenue += amount
        self._save_to_disk()