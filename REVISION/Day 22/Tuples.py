'''Problem 1 — Student Information
Create a tuple named student containing:

- Name: Naveen
- Age: 21
- Course: BCA
- College: KLU

Your tasks:
1. Print the complete tuple.
2. Print the student's name using indexing.
3. Print the student's course using indexing.
4. Print the total number of elements.'''

print("===== Student Information =====")

student = ("Naveen",21,"BCA","KLU")

print("Student name is",student[0])
print("Student course name is",student[2])
print(len(student))


'''Problem 2 — Tuple Immutability
Consider this tuple:
numbers = (10, 20, 30, 40, 50)

Your task:
1. Print the tuple.
2. Try changing the second element from 20 to 25.
3. Observe what happens.'''

print("===== Immutability =====")

numbers = (10, 20, 30, 40, 50)

print(numbers)
# numbers[1] = 25   Gives type error
# print(numbers)


'''Problem 3 — Tuple Operations
You are given:
marks = (75, 85, 90, 65, 80)

Complete these tasks:
1. Print the first mark.
2. Print the last mark.
3. Print the total number of marks.
4. Calculate the sum of all marks using sum().
5. Find the highest mark using max().
6. Find the lowest mark using min().'''

print("===== Operations ======")

marks = (75, 85, 90, 65, 80)

# First mark
print("The first marks are",marks[0])

# Last mark
print("The last marks are",marks[-1])

# Total number of marks
print("The total marks are",len(marks))

# Sum 
print("The total sum of all marks",sum(marks))

# MaX
print("The highest mark is ",max(marks))

# Min
print("The lowest mark is ",min(marks))


'''Problem 4 — Remove Duplicates

numbers = [10, 20, 30, 20, 40, 10, 50, 30]

Your tasks:
1. Convert this list into a set.
2. Print the set.
3. Print the number of unique elements using len().
Hint: Use the set() function.'''

print("===== Set - Remove duplication =====")

numbers = [10, 20, 30, 20, 40, 10, 50, 30]

unique_numbers = set(numbers)

print("Unique numbers set:", unique_numbers)

print("Number of unique elements:", len(unique_numbers))


'''Problem 5 — Add and Remove Elements from a Set

students = {"Rahul", "Priya", "Amit"}

Your tasks:
1. Add "Naveen" using add().
2. Add "Sneha" using add().
3. Remove "Amit" using remove().
4. Print the final set.
5. Print the total number of students.'''

print("===== Add-Remove =====")

students = {"Rahul", "Priya", "Amit"}

# Add naveen
students.add("Naveen")

# Add sneha
students.add("Sneha")
print(students)

# Remove amit
students.discard("Amit")
print(students)

# final set 
print("The final updated set is",students)

# Total number of students
print("The total number of students are",len(students))


'''Problem 6 — Union, Intersection and Difference
Use these two sets:
python_students = {"Rahul", "Priya", "Naveen", "Amit"}
java_students = {"Priya", "Amit", "Sneha", "Karan"}

1. All unique students in both courses using union().
2. Students enrolled in both courses using intersection().
3. Students enrolled only in Python using difference().'''

print("===== UNION-INTERSECTION-DIFFERENCE =====")

python_students = {"Rahul", "Priya", "Naveen", "Amit"}
java_students = {"Priya", "Amit", "Sneha", "Karan"}

# 1. All unique students in both courses
all_students = python_students.union(java_students)
print("All unique students:", all_students)

# 2. Students enrolled in both courses
both_courses = python_students.intersection(java_students)
print("Enrolled in both courses:", both_courses)

# 3. Students enrolled only in Python
only_python = python_students.difference(java_students)
print("Enrolled only in Python:", only_python)

'''Problem 7 — Combined Practical Challenge
You have the following student records:
students = ["Rahul", "Priya", "Amit", "Rahul", "Sneha", "Priya"]

Your tasks:
1. Convert the list into a set to remove duplicates.
2. Print the unique student names.
3. Convert the unique students into a tuple.
4. Print the tuple.
5. Print the total number of unique students.'''

print("===== Practical challenge ======")

students = ["Rahul", "Priya", "Amit", "Rahul", "Sneha", "Priya"]

# Convert list to set
unique_set = set(students)
print(unique_set)

# convert to tuple
unique_students = tuple(unique_set)
print(unique_students)

# unique in tuple
print(len(unique_students))