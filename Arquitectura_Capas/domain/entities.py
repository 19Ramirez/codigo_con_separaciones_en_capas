from typing import Dict, List
from domain.exceptions import InvalidGradeException

class Student:
    def __init__(self, student_id: str, name: str, student_type: str, email: str, is_paid: bool):
        self.id = student_id
        self.name = name
        self.type = student_type  # "Regular", "Beca Parcial", etc.
        self.email = email
        self.is_paid = is_paid
        self.grades: Dict[str, List[float]] = {}

    def add_grade(self, subject: str, grade: float):
        if not (0 <= grade <= 10):
            raise InvalidGradeException(grade)
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

    def calculate_average(self) -> float:
        total_grades = 0
        count = 0
        for grades_list in self.grades.values():
            for g in grades_list:
                total_grades += g
                count += 1
        return total_grades / count if count > 0 else 0.0

    def mark_as_paid(self):
        self.is_paid = True