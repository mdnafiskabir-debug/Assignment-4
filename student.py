class Student:
    def __init__(self, name, student_id, email, age, department, *marks):
        self.name = name
        self.student_id = student_id
        self.__email = email          # private attribute (encapsulation)
        self.age = age
        self.department = department
        self.__marks = list(marks)    # private attribute (encapsulation)

    # Getter and setter for the private email
    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, new_email):
        if "@" not in new_email:
            raise ValueError("Invalid email address")
        self.__email = new_email

    def get_marks(self):
        # Return a copy so outside code cannot change the marks directly
        return list(self.__marks)

    def add_marks(self, *new_marks):
        # Method overloading style: accepts any number of marks
        self.__marks.extend(new_marks)

    def display_info(self, show_email=True):
        # Default argument = overloading-style flexibility
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        if show_email:
            print(f"Email: {self.__email}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")

    def calculate_result(self, pass_mark=40, *args, **kwargs):
        marks = self.get_marks()
        if not marks:
            return "No marks"
        average = sum(marks) / len(marks)
        status = "Pass" if average >= pass_mark else "Fail"
        return f"Average: {average:.2f} -> {status}"

    def get_student_type(self):
        return "Student"
