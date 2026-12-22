'''Project overview
You'll build a menu-driven Student Management System.

Features:
1. Add a student
2. Display all students
3. Search for a student
4. Update student details
5. Delete a student
6. Exit the program'''


students = {}

def add_student():
  name = input("Enter student name: ").strip()
  if not name:
    print("Student name cannot be empty!")
    return
  if name in students:
    print("Student already exists!")
    return

  try:
    age = int(input("Enter new age: "))
  except ValueError:
    print("Please enter a valid number for age!")
    return # Indented INSIDE except so it only stops on an error
  
  if age <=0:
    print("Age must be greater than 0!")
    return
  
  course = input("Enter course name: ").strip()

  try:
    marks = int(input("Enter course marks: "))
  except ValueError:
    print("Please enter a valid number for marks!")
    return  # Indented INSIDE except

  if marks < 0 or marks > 100:
    print("Marks must be between 0 and 100!")
    return

  students[name] = {"age": age, "course": course, "marks": marks}
  print(f"{name} added successfully!")
    
      
def display_students():
    if not students:
        print("Record not found")
        return
    
    print("\n=====Student's Records=====")
    for name,details in students.items():
     print(f"Name: {name}")
     print(f"Age: {details['age']}")
     print(f"Course: {details['course']}")
     print(f"Marks: {details['marks']}")
     print("-" * 25) 

def student_search():
    name = input("Enter student name to search:").strip()
    
    if name in students:
        details = students[name]
        print("\n ======Student found =====")
        print(f"Name: {name}")
        print(f"Age: {details['age']}")
        print(f"Course: {details['course']}")
        print(f"Marks: {details['marks']}")
        print("-" * 25)
    else:
        print("Student record not found") 
        

def update_student():
  # 1. Collect and validate the student name
  name = input("Enter the student's name to update: ").strip()
  if not name:
    print("Student name cannot be empty!")
    return

  # 2. Check whether the student exists
  if name not in students:
    print("Student not found!")
    return

  # 3. Collect and validate age
  try:
    age = int(input("Enter new age: "))
  except ValueError:
    print("Please enter a valid number for age!")
    return

  if age <= 0:
    print("Age must be greater than 0!")
    return

  # 4. Collect course
  course = input("Enter new course: ").strip()

  # 5. Collect and validate marks
  try:
    marks = float(input("Enter new marks: "))
  except ValueError:
    print("Please enter a valid number for marks!")
    return

  if marks < 0 or marks > 100:
    print("Marks must be between 0 and 100!")
    return

  # 6. Update all three dictionary values only after successful validation
  students[name]["age"] = age
  students[name]["course"] = course
  students[name]["marks"] = marks

  # 7. Display the success message
  print(f"{name}'s details updated successfully!")


def delete_student():
    name = input("Enter the student's name to delete: ")
    
    if name in students:
        students.pop(name)
        print(f"{name}'s record deleted successfully!")
    else: 
        print("Student not found!")  


# Main loop
while True:
    print("\n====== Student Management System ======")
    print("1.Add Students")
    print("2.Display Student")
    print("3.Search Student")
    print("4.Update Student")
    print("5.Delete Student")
    print("6.Exit\n")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
       add_student()
    elif choice == "2":
       display_students()
    elif choice == "3":
        student_search()
    elif  choice == "4":
      update_student()
    elif choice == "5":
      delete_student()
    elif choice == "6":
     print("Exiting Student Management System. Goodbye!")
     break
    else:
     print("Invalid choice! Try again.")
