from student import Student


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic, *marks):
        super().__init__(name, student_id, email, age, department, *marks)
        self.research_topic = research_topic   # new attribute

    def display_info(self, show_email=True):
        super().display_info(show_email)
        print(f"Research Topic: {self.research_topic}")

    def calculate_result(self, pass_mark=50, *args, **kwargs):
        # Graduate students need a higher pass mark
        return "[Graduate] " + super().calculate_result(pass_mark)

    def get_student_type(self):
        return "Graduate Student"        # overridden method
