class Student:

    # Class Variable
    total_students = 0

    # Constructor
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

        Student.total_students += 1

    # Display Student Details
    def display(self):
        print("----------------------------")
        print("Roll No :", self.roll)
        print("Name    :", self.name)
        print("Marks   :", self.marks)
        print("Grade   :", Student.get_grade(self.marks))
        print("----------------------------")

    # Static Method
    @staticmethod
    def get_grade(marks):

        if marks >= 90:
            return "A+"

        elif marks >= 80:
            return "A"

        elif marks >= 70:
            return "B"

        elif marks >= 60:
            return "C"

        elif marks >= 40:
            return "D"

        else:
            return "Fail"

    # Class Method
    @classmethod
    def show_total_students(cls):
        print("Total Students :", cls.total_students)

