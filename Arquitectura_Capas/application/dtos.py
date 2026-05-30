class ProcessAcademicOperationDTO:
    def __init__(self, student_id: str, subject: str, grade: float, execute_finance: bool, base_cost: float):
        self.student_id = student_id
        self.subject = subject
        self.grade = grade
        self.execute_finance = execute_finance
        self.base_cost = base_cost


class StudentReportDTO:
    def __init__(self, student_id: str, name: str, average: float, is_paid: bool):
        self.student_id = student_id
        self.name = name
        self.average = average
        self.is_paid = is_paid