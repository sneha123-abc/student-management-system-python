# Student Management System - Python

def add_student(students):
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    students[roll] = {"name": name, "marks": marks}
    print("Student added successfully!\n")

def view_students(students):
    if not students:
        print("No student records found.\n")
        return
    print("\nStudent Records:")
    for roll, details in students.items():
        print(f"Roll: {roll}, Name: {details['name']}, Marks: {details['marks']}")
    print()

def update_student(students):
    roll = input("Enter Roll Number to update: ")
    if roll in students:
        name = input("Enter new Name: ")
        marks = input("Enter new Marks: ")
        students[roll] = {"name": name, "marks": marks}
        print("Student record updated successfully!\n")
    else:
        print("Student not found.\n")

def delete_student(students):
    roll = input("Enter Roll Number to delete: ")
    if roll in students:
        del students[roll]
        print("Student record deleted successfully!\n")
    else:
        print("Student not found.\n")

def main():
    students = {}
    while True:
        print("----- Student Management System -----")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
