from student import Student
from undergraduate_student import UndergraduateStudent
from graduate_student import GraduateStudent


def main():
    # Creating objects (class & object)
    base = Student("Rahim", "S001", "rahim@mail.com", 20, "CSE", 35, 45, 50)
    ug = UndergraduateStudent("Karim", "U101", "karim@mail.com", 21, "CSE", 3, 70, 65, 80)
    grad = GraduateStudent("Sumi", "G201", "sumi@mail.com", 25, "CSE", "Machine Learning", 55, 60, 72)

    students = [base, ug, grad]

    # Polymorphism: same method call, different behaviour
    for s in students:
        print("-" * 40)
        s.display_info()
        print("Type:", s.get_student_type())
        print("Result:", s.calculate_result())

    # Encapsulation: direct access to the private email is blocked
    try:
        print(ug.__email)
    except AttributeError:
        print("\nPrivate email cannot be accessed directly.")

    # Access it through the property instead
    print("Karim's email (via property):", ug.email)

    # Adding marks with *args
    ug.add_marks(88, 91)
    print("Karim's updated result:", ug.calculate_result())


if __name__ == "__main__":
    main()
