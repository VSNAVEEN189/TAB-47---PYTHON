'''Problem 1 — Student Information
Create a dictionary named student with these details:

Key	   Value
name	Naveen
age	    21
course	BCA
college	KLU
city	Nagpur

Your tasks:
1. Create the dictionary.
2. Print the complete dictionary.
3. Access and print the student's name.
4. Access and print the course.
5. Access and print the city.'''

print("===== Student Info =====")

student = {
    "name" : "Naveen",
    "age" : 21,
    "course" : "BCA",
    "college" : "KLU",
    "city"  : "Nagpur"
}

print(student)
print(student["name"])
print(student["course"])
print(student["city"])


'''Problem 2 — Adding and Updating Values
Your task

Start with this dictionary:
student = {    "name": "Rahul",    "age": 20,    "course": "BCA"}

1. Add "city": "Nagpur".
2. Add "college": "KLU".
3. Update Rahul's age from 20 to 21.
4. Update his course from BCA to MCA.
5. Print the final dictionary.
'''

print("====== Adding-updating ======")

student = {    
    "name": "Rahul",
    "age": 20,
    "course": "BCA"
}

# Adding new value
student["city"] = "Nagpur"
student["college"] = "KLU"

# Update new value
student["age"] = 21
student["course"] = "MCA"

print(student)


'''Problem 3 — Removing Dictionary Elements
Start with:
student = {    "name": "Naveen",    "age": 21,    "course": "BCA",    "city": "Nagpur",    "college": "KLU"}

Complete these tasks:
1. Remove "age" using pop().
2. Store the removed value in a variable called removed_age.
3. Remove "city" using del.
4. Print the removed age.
5. Print the final dictionary.
'''

print("===== pop-delete =====")

student = {    
    "name": "Naveen",
    "age": 21,
    "course": "BCA",
    "city": "Nagpur",
    "college": "KLU"
}

removed_age = student.pop("age")

del student["city"]

print(removed_age)
print(student)


'''Problem 4 — Dictionary Methods

student = {
    "name": "Naveen",
    "age": 21,
    "course": "BCA",
    "city": "Nagpur"
}

task
1. Print all dictionary keys.
2. Print all dictionary values.
3. Print all key-value pairs.'''

print("===== METHODS =====")

student = {
    "name": "Naveen",
    "age": 21,
    "course": "BCA",
    "city": "Nagpur"
}

print(student.keys())
print(student.values())
print(student.items())


'''Problem 5 — Check Whether a Key Exists
Tasks:
1. Check whether "name" exists.
2. Check whether "salary" exists.
3. Check whether "experience" exists.
4. Check whether "Nagpur" exists as a key.
'''

print("===== Existence ======")

employee = {
    "name": "Rahul",
    "salary": 25000,
    "department": "IT",
    "city": "Nagpur"
}

print("name" in employee)
print("salary" in employee)
print("experience" in employee)
print("Nagpur" in employee)


'''Problem 6 — Looping Through Dictionaries
employee = {
    "name": "Rahul",
    "salary": 25000,
    "department": "IT",
    "city": "Nagpur"
}

Write a for loop that prints every key and its corresponding value'''

print("===== Loop =====")

employee = {
    "name": "Rahul",
    "salary": 25000,
    "department": "IT",
    "city": "Nagpur"
}

for key, value in employee.items():
    print(key, ":", value)
    

'''Problem 7 — Calculate Total and Average Marks    
marks = {
    "Python": 85,
    "Java": 78,
    "Database": 90,
    "Networking": 82
}

Your tasks:
1. Calculate the total marks using a for loop.
2. Calculate the average marks.
3. Find the number of subjects using len().
4. Print all three results.

'''

print("===== Total-average marks =====")

marks = {
    "Python": 85,
    "Java": 78,
    "Database": 90,
    "Networking": 82
}

# Total marks

total = 0

for score in marks.values():
    total += score
    
    
# Average marks
average = total/len(marks) 
     
# number of subjects
print("The number of subjects are",len(marks))  

print("The total marks are", total)

print("The average marks are",average)


'''Problem 8 — Student Marks Management System

Create this dictionary:
students = {    "Rahul": 85,    "Priya": 92,    "Amit": 76,    "Sneha": 89}

Your tasks:
1. Add "Naveen": 95.
2. Update Amit's marks from 76 to 80.
3. Remove Rahul using pop().
4. Display all student names and marks using a loop.
5. Calculate the total marks.
6. Calculate the average marks.
7. Find the highest marks using max().
8. Display the total number of students.
'''


print("===== Student marks management system =====")

students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 76,
    "Sneha": 89
}

# Adding key value pair
students["Naveen"] = 95

# Update amit marks
students["Amit"] = 80

# remove rahul
removed_name = students.pop("Rahul")
print(removed_name)

# Display students using loops
for key, values in students.items():
    print(key, ":", values)
    
total = 0
    #  Calculate total marks
for marks in students.values():
    total += marks
print("The total marks are",total)
        
# Calculate total marks         
average = total/len(students)
print("The average marks are",average)

#  Highest marks
print("The highest marks are",max(students.values()))

# The total number of students
print("The total number of students:",len(students))

