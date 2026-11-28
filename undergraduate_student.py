from student import Student


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester, *marks):
        super().__init__(name, student_id, email, age, department, *marks)
        self.semester = semester      # new attribute

    def display_info(self, show_email=True):
        super().display_info(show_email)
        print(f"Semester: {self.semester}")

    def calculate_result(self, pass_mark=40, *args, **kwargs):
        # Undergraduates get the standard pass mark
        return "[Undergrad] " + super().calculate_result(pass_mark)

    def get_student_type(self):
        return "Undergraduate Student"   # overridden method
