'''Problem 1 — Update a Student List

Create a list containing these students:
students = ["Rahul", "Priya", "Amit", "Sneha"]

1. Print the first student.
2. Print the last student.
3. Change "Amit" to "Naveen".
4. Print the updated list.'''

print("===== Update list ======")
students = ["Rahul","Priya","Amit","Sneha"]

print(students[0])
print(students[-1])
students[2]="Naveen"
print(students)


'''Problem 2 — Add Students Using append()

Start with this list:
students = ["Rahul", "Priya"]

1. Add "Naveen" to the end.
2. Add "Amit" to the end.
3. Print the updated list.
4. Print the total number of students using len().'''

print("===== Adding students ======")
students = ["Rahul", "Priya"]

students.append("Naveen")
students.append("Amit")

print("Total number of students:", len(students))

print(students)


'''Problem 3 — Insert a Student at a Specific Position
Start with:
students = ["Rahul", "Priya", "Amit"]

1. Insert "Naveen" at index 1.
2. Insert "Sneha" at index 3.
3. Print the updated list.'''

print("====== Insert at specific position =====")
students = ["Rahul","Priya","Amit"]

students.insert(1,"Naveen")
students.insert(3,"Sneha")

print("The updated list:",students)


'''Problem 4 — Combine Two Lists Using extend()

Start with:
students = ["Rahul", "Priya"]new_students = ["Naveen", "Amit", "Sneha"]

1. Add all elements from new_students to students.
2. Print the updated students list.
3. Print the total number of students.'''

print("===== Combining of lists =====")

students =["Rahul", "Priya"]
new_students = ["Naveen", "Amit", "Sneha"]

students.extend(new_students)

print("The total number of students:",len(students))
print("The updated list is",students)


'''Problem 5 — Remove a Student Using remove()
Start with:
students = ["Rahul", "Priya", "Naveen", "Amit", "Sneha"]

1. Remove "Amit" from the list.
2. Print the updated list.
3. Print the total number of students.'''

print("===== Remove() ======")

students = ["Rahul","Priya","Naveen","Amit","Sneha"]

print("The total number of students:",len(students))

students.remove("Amit")

print(students)


'''Problem 6 — Remove an Element Using pop()
Start with:
students = ["Rahul", "Priya", "Naveen", "Amit", "Sneha"]

1. Remove the student at index 2.
2. Store the removed student's name in a variable.
3. Print the removed student's name.
4. Print the updated list.'''

print("===== Remove() ======")

students =  ["Rahul", "Priya", "Naveen", "Amit", "Sneha"]

removed = students.pop(2)
print(removed)
print("The updated list is:",students)


'''Problem 7 — Clear an Entire List
Start with:
students = ["Rahul", "Priya", "Naveen", "Amit", "Sneha"]

1. Print the original list.
2. Remove all elements using clear().
3. Print the updated list.
4. Print the total number of elements.'''

print("===== Clear()=====")

students = ["Rahul", "Priya", "Naveen", "Amit", "Sneha"]

print("The original list is ",students)

students.clear()
print(students)

print("The total number of students:",len(students))


'''Problem 8 — Sort Numbers Using sort()

Start with:
numbers = [45, 12, 89, 23, 7, 56]

1. Print the original list.
2. Sort the numbers in ascending order using sort().
3. Print the sorted list.'''

print("====== Sort() =====")
numbers = [45, 12, 89, 23, 7, 56]

print("The original list is",numbers)

numbers.sort()
print("The sorted list is",numbers)

numbers.sort(reverse=True)
print("The descending order of list is",numbers)


'''Problem 9 — Reverse a List Using reverse()
Start with:
students = ["Rahul", "Priya", "Naveen", "Amit", "Sneha"

1. Print the original list.
2. Reverse the list using reverse().
3. Print the reversed list.'''

print("===== Reverse() ======")

students = ["Rahul", "Priya", "Naveen", "Amit", "Sneha"]

print("the original list is",students)

students.reverse()
print("The reversed list is",students)


'''Problem 10: Student Management Challenge
Create a simple Student List Management program.

Starting list:
students = ["Rahul", "Priya", "Amit"]

1. Add "Naveen" using append().
2. Insert "Sneha" at index 1.
3. Remove "Amit" using remove().
4. Sort the list alphabetically using sort().
5. Print the final list.
6. Print the total number of students.'''

print("===== Student management =====")

students = ["Rahul", "Priya", "Amit"]

# Adding naveen 
students.append("Naveen")

# Adding at index
students.insert(1,"Sneha")

# Remove amit
students.remove("Amit")

# Sort the list 
students.sort()

# The final list
print("The final list is",students)

# The length of a list
print("The total number of students are",len(students))
