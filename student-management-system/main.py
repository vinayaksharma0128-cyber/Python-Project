from student import Student

students = []


# Add Student
def add_student():

    roll = int(input("Enter Roll Number : "))

    # Roll Number Check
    for s in students:
        if s.roll == roll:
            print("Roll Number Already Exists")
            return

    name = input("Enter Name : ")

    marks = int(input("Enter Marks : "))

    if marks < 0 or marks > 100:
        print("Invalid Marks")
        return

    obj = Student(roll, name, marks)

    students.append(obj)

    print("Student Added Successfully")


# View Students
def view_students():

    if len(students) == 0:
        print("No Student Found")
        return

    for s in students:
        s.display()


# Search Student
def search_student():

    roll = int(input("Enter Roll Number : "))

    found = False

    for s in students:

        if s.roll == roll:
            s.display()
            found = True
            break

    if found == False:
        print("Student Not Found")


# Update Marks
def update_marks():

    roll = int(input("Enter Roll Number : "))

    found = False

    for s in students:

        if s.roll == roll:

            marks = int(input("Enter New Marks : "))

            if marks >= 0 and marks <= 100:
                s.marks = marks
                print("Marks Updated Successfully")
            else:
                print("Invalid Marks")

            found = True
            break

    if found == False:
        print("Student Not Found")


# Delete Student
def delete_student():

    roll = int(input("Enter Roll Number : "))

    found = False

    for s in students:

        if s.roll == roll:

            students.remove(s)

            Student.total_students -= 1

            print("Student Deleted Successfully")

            found = True

            break

    if found == False:
        print("Student Not Found")


# Show Topper
def show_topper():

    if len(students) == 0:
        print("No Student Found")
        return

    topper = students[0]

    for s in students:

        if s.marks > topper.marks:
            topper = s

    print("\nTopper Details")
    topper.display()


# Menu Function
def menu():

    while True:

        print("\n==============================")
        print("Student Management System")
        print("==============================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = int(input("Enter your choice : "))

        if choice == 1:
            add_student()

        elif choice == 2:
            view_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            update_marks()

        elif choice == 5:
            delete_student()

        elif choice == 6:
            show_topper()

        elif choice == 7:
            Student.show_total_students()
            print("Thank You")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()