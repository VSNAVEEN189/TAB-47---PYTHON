'''Question 1: Student Name Management
Create a list containing these names:
["Rahul", "Priya", "Amit", "Sneha", "Rahul"]

Your program should:
1. Display all student names.
2. Add "Naveen" to the list.
3. Remove "Amit" from the list.
4. Convert all names to uppercase.
5. Count how many students are in the list.'''

print("===== Student management ======")

students = ["Rahul", "Priya", "Amit", "Sneha", "Rahul"]

# 1. Display all student names
print("Original students:", students)

# 2. Add "Naveen" to the list
students.append("Naveen")

# 3. Remove "Amit" from the list
students.remove("Amit")

# 4. Convert all names to uppercase using a loop
uppercase_students = []
for name in students:
  uppercase_students.append(name.upper())

students = uppercase_students
print("Updated uppercase students:", students)

# 5. Count how many students are in the list
print("Total students:", len(students))

# 6. Check if priya exists 

if "PRIYA" in students:
  print("PRIYA exists in the list.")
else:
  print("PRIYA does not exist in the list.")


'''Question 2: Unique Number Analyzer
Objective: Practise lists, sets, loops, and basic calculations.

Start with this list:
numbers = [10, 20, 30, 20, 40, 10, 50, 30, 60]

Your tasks
1. Display the original list.
2. Convert the list into a set to remove duplicates.
3. Display the unique numbers.
4. Count the total unique numbers.
5. Find the highest and lowest numbers.
6. Calculate the sum of all unique numbers.
7. Convert the unique set into a tuple and display it.'''

print("===== Number analyzer =====")

numbers = [10, 20, 30, 20, 40, 10, 50, 30, 60]

# 1.The original list
print("The original list:",numbers)

# 2.List to set/Unique numbers
removed_tuple = set(numbers)
print(removed_tuple)

# 3.Unique numbers
print("The unique numbers:",removed_tuple)

# 4.Count total unique numbers
print("The total unique numbers:",len(removed_tuple))

# 5.Highest and lowest marks
print("The highest marks are",max(removed_tuple))
print("The lowest marks are",min(removed_tuple))

# 6. Total of unique numbers 
total = 0
for num in removed_tuple:
  total += num
  
print("Sum of unique numbers:", total)

# 7. Convert the unique set into a tuple and display it
unique_tuple = tuple(removed_tuple)
print("Unique numbers tuple:", unique_tuple)