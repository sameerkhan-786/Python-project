students = {
    "Aarav": [78, 85, 90],
    "Meera": [88, 92, 84],
    "Kabir": [70, 75, 80]
}

def view_students():
    print("\n----- Student Records -----")

    for name, marks in students.items():
        print("Name:", name)
        print("Marks:", marks)
        print("Total:", sum(marks))


def calculate_average():
    name = input("Enter student name: ")

    if name in students:
        marks = students[name]
        total = sum(marks)
        average = total / len(marks)

        print("Student:", name)
        print("Total Marks:", total)
        print("Average Marks:", average)

    else:
        print("Student not found")


def add_student():
    name = input("Enter new student name: ")

    if name in students:
        print("Student already exists")

    else:
        marks = []

        for i in range(3):
            mark = int(input("Enter subject marks: "))
            marks.append(mark)

        students[name] = marks

        print("Student added successfully")


def search_student():
    name = input("Enter student name: ")

    if name in students:
        print("\nStudent Found")
        print("Name:", name)
        print("Marks:", students[name])

    else:
        print("Student not found")


def highest_marks():
    highest = 0
    topper = ""

    for name, marks in students.items():
        total = sum(marks)

        if total > highest:
            highest = total
            topper = name

    print("Top Student:", topper)
    print("Highest Marks:", highest)


def show_total_students():
    print("Total Students:", len(students))


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. View Students")
        print("2. Calculate Average")
        print("3. Add Student")
        print("4. Search Student")
        print("5. Show Top Student")
        print("6. Total Students")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_students()

        elif choice == "2":
            calculate_average()

        elif choice == "3":
            add_student()

        elif choice == "4":
            search_student()

        elif choice == "5":
            highest_marks()

        elif choice == "6":
            show_total_students()

        elif choice == "7":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


main()
