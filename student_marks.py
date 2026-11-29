students = {
    "Aarav": [78, 85, 90],
    "Meera": [88, 92, 84],
    "Kabir": [70, 75, 80]
}

def view_students():
    for name, marks in students.items():
        print(name, ":", marks)


def calculate_average():
    name = input("Enter student name: ")

    if name in students:
        marks = students[name]
        average = sum(marks) / len(marks)
        print("Average:", average)
    else:
        print("Student not found")


while True:
    print("\n1. View Students")
    print("2. Calculate Average")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        view_students()

    elif choice == "2":
        calculate_average()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
