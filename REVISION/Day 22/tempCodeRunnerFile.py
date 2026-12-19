'''Problem 4 — Remove Duplicates

# numbers = [10, 20, 30, 20, 40, 10, 50, 30]

# Your tasks:
# 1. Convert this list into a set.
# 2. Print the set.
# 3. Print the number of unique elements using len().
# Hint: Use the set() function.'''

# print("===== Set - Remove duplication =====")

# numbers = [10, 20, 30, 20, 40, 10, 50, 30]

# unique_numbers = set(numbers)

# print("Unique numbers set:", unique_numbers)

# print("Number of unique elements:", len(unique_numbers))


# '''Problem 5 — Add and Remove Elements from a Set

# students = {"Rahul", "Priya", "Amit"}

# Your tasks:
# 1. Add "Naveen" using add().
# 2. Add "Sneha" using add().
# 3. Remove "Amit" using remove().
# 4. Print the final set.
# 5. Print the total number of students.'''

# print("===== Add-Remove =====")

# students = {"Rahul", "Priya", "Amit"}

# # Add naveen
# students.add("Naveen")

# # Add sneha
# students.add("Sneha")
# print(students)

# # Remove amit
# students.discard("Amit")
# print(students)

# # final set 
# print("The final updated set is",students)

# # Total number of students
# print("The total number of students are",len(students))


# '''Problem 6 — Union, Intersection and Difference
# Use these two sets:
# python_students = {"Rahul", "Priya", "Naveen", "Amit"}
# java_students = {"Priya", "Amit", "Sneha", "Karan"}

# 1. All unique students in both courses using union().
# 2. Students enrolled in both courses using intersection().
# 3. Students enrolled only in Python using difference().'''

# print("===== UNION-INTERSECTION-DIFFERENCE =====")

# python_students = {"Rahul", "Priya", "Naveen", "Amit"}
# java_students = {"Priya", "Amit", "Sneha", "Karan"}

# # 1. All unique students in both courses
# all_students = python_students.union(java_students)
# print("All unique students:", all_students)

# # 2. Students enrolled in both courses
# both_courses = python_students.intersection(java_students)
# print("Enrolled in both courses:", both_courses)

# # 3. Students enrolled only in Python
# only_python = python_students.difference(java_students)
# print("Enrolled only in Python:", only_python)


# '''Problem 7 — Combined Practical Challenge
# You have the following student records:
# students = ["Rahul", "Priya", "Amit", "Rahul", "Sneha", "Priya"]

# Your tasks:
# 1. Convert the list into a set to remove duplicates.
# 2. Print the unique student names.
# 3. Convert the unique students into a tuple.
# 4. Print the tuple.
# 5. Print the total number of unique students.'''

# print("===== Practical challenge ======")

# students = ["Rahul", "Priya", "Amit", "Rahul", "Sneha", "Priya"]

# # Convert list to set
# unique_set = set(students)
# print(unique_set)

# # convert to tuple
# unique_students = tuple(unique_set)
# print(unique_students)

# # unique in tuple
# print(len(unique_students))