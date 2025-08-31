import json
import os
from tabulate import tabulate  # Used to print tables in a formatted way

# Constants
DATA_FILE = "data.json"  # File to store student data

# Define the Student class using OOP
class Student:
    def __init__(self, student_id, name, branch, year, marks):
        # Initialize student attributes
        self.student_id = student_id
        self.name = name
        self.branch = branch
        self.year = year
        self.marks = marks

    def to_dict(self):
        # Convert student object to a dictionary (for JSON storage)
        return {
            "student_id": self.student_id,
            "name": self.name,
            "branch": self.branch,
            "year": self.year,
            "marks": self.marks
        }

# Define the manager class to handle student operations
class StudentManager:
    def __init__(self):
        self.students = []  # List to store student objects
        self.load_data()    # Load data from file on startup

    def load_data(self):
        # Load student data from JSON file, if it exists
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                # Recreate Student objects from loaded JSON data
                self.students = [Student(**item) for item in data]

    def save_data(self):
        # Save student list to JSON file
        with open(DATA_FILE, "w") as f:
            json.dump([student.to_dict() for student in self.students], f, indent=4)

    def add_student(self):
        # Add a new student record
        sid = input("Enter Student ID: ")
        # Check for duplicate ID
        if any(s.student_id == sid for s in self.students):
            print("Student ID already exists.")
            return

        # Input other details
        name = input("Enter Name: ")
        branch = input("Enter Branch: ")
        year = input("Enter Year: ")
        marks = float(input("Enter Marks: "))

        # Create and add new student
        new_student = Student(sid, name, branch, year, marks)
        self.students.append(new_student)
        self.save_data()  # Persist changes
        print("Student added successfully.")

    def view_students(self):
        # Display all student records in table format
        if not self.students:
            print("No records found.")
            return

        table = [s.to_dict() for s in self.students]
        print(tabulate(table, headers="keys", tablefmt="grid"))

    def update_student(self):
        # Update an existing student's record
        sid = input("Enter Student ID to update: ")
        for student in self.students:
            if student.student_id == sid:
                # Input new values
                student.name = input("Enter new Name: ")
                student.branch = input("Enter new Branch: ")
                student.year = input("Enter new Year: ")
                student.marks = float(input("Enter new Marks: "))
                self.save_data()
                print("Student updated successfully.")
                return
        print("Student not found.")

    def delete_student(self):
        # Delete a student record by ID
        sid = input("Enter Student ID to delete: ")
        for i, student in enumerate(self.students):
            if student.student_id == sid:
                del self.students[i]
                self.save_data()
                print("Student deleted successfully.")
                return
        print("Student not found.")

    def menu(self):
        # Main menu loop
        while True:
            print("\n--- Student Record Management ---")
            print("1. Add Student")
            print("2. View Students")
            print("3. Update Student")
            print("4. Delete Student")
            print("5. Exit")

            choice = input("Enter your choice: ")
            # Handle user choice
            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.view_students()
            elif choice == '3':
                self.update_student()
            elif choice == '4':
                self.delete_student()
            elif choice == '5':
                print("Exiting... Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")

# Entry point of the application
if __name__ == "__main__":
    manager = StudentManager()
    manager.menu()
