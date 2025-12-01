# Mini Project: Student Record Management System

# Dictionary to store student records
students = {}

# Tuple of allowed courses
courses = ("ECE", "MCA", "CSE", "AI", "CSD")

# Add student function
def add_student():
    try:
        sid = int(input("Enter student id: "))
        if sid in students:
            print("Student id already exists!")
            return
        
        name = input("Enter student name: ").strip()
        age = int(input("Enter student age: "))
        
        # Branch validation
        branch = input(f"Enter student branch {courses}: ").strip()
        if branch not in courses:
            print(f"Invalid branch! Please choose from {courses}")
            return
        
        marks = float(input("Enter student marks: "))
        
        # Store details in a sub-dictionary
        student = {
            "Name": name,
            "Age": age,
            "Branch": branch,
            "Marks": marks
        }
        students[sid] = student
        print(f"Student {name} added successfully!")
        
    except ValueError:
        print("Invalid input! Please enter correct data types.")

# View all students
def view_students():
    if not students:
        print("No students found!")
        return
    print("\nAll Students:")
    print("-" * 50)
    for sid, info in students.items():
        print(f"ID: {sid} | Name: {info['Name']} | Age: {info['Age']} | Branch: {info['Branch']} | Marks: {info['Marks']}")
    print("-" * 50)

# Search for a student
def search_student():
    try:
        sid = int(input("Enter student id to search: "))
        if sid in students:
            info = students[sid]
            print(f"ID: {sid} | Name: {info['Name']} | Age: {info['Age']} | Branch: {info['Branch']} | Marks: {info['Marks']}")
        else:
            print("Student not found!")
    except ValueError:
        print("Invalid input! ID should be an integer.")

# Delete a student
def delete_student():
    try:
        sid = int(input("Enter student id to delete: "))
        if sid in students:
            del students[sid]
            print(f"Student ID {sid} deleted successfully!")
        else:
            print("Student not found!")
    except ValueError:
        print("Invalid input! ID should be an integer.")

# Main menu loop
while True:
    print("\nStudent Record Management System")
    print("1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Delete student")
    print("5. Exit")
    
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Please enter a number between 1-5.")
        continue
    
    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        print("Exiting program... Goodbye!")
        break
    else:
        print("Invalid choice! Please choose a number between 1-5.")
