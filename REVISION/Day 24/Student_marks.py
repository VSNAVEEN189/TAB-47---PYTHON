'''1. Student Marks Analyzer
Starting data:
students = {    "Rahul": 85,    "Priya": 92,    "Amit": 35,    "Sneha": 28,    "Naveen": 75}

Requirements:
1. Display all student names and marks.
2. Calculate the total marks.
3. Calculate the average marks.
4. Find the highest mark.
5. Find the lowest mark.
6. Count passed and failed students (pass mark: 40).'''


students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 35,
    "Sneha": 28,
    "Naveen": 75
}

# 1. Display all student names and marks
print("===== Student Marks =====")
for name, mark in students.items():
  print(f"{name}: {mark}")

# Sticky-note variables for calculations
total = 0
highest = None
lowest = None
passed = 0
failed = 0

# 2, 4, 5, 6. Process all marks in a single loop
for mark in students.values():
  total += mark

  if highest is None or mark > highest:
    highest = mark

  if lowest is None or mark < lowest:
    lowest = mark

  if mark >= 40:
    passed += 1
  else:
    failed += 1

# 3. Calculate average marks
average = total / len(students)

# Display final results
print("\n===== Summary =====")
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Mark:", highest)
print("Lowest Mark:", lowest)
print("Passed Students:", passed)
print("Failed Students:", failed)


'''2. Word Frequency Counter
Starting sentence:
sentence = "python is easy and python is powerful"

Requirements:
1. Convert the sentence into a list of words using split().
2. Create an empty dictionary called word_count.
3. Loop through each word.
4. If the word already exists, increase its count by 1.
5. Otherwise, add the word with a count of 1.
6. Display the final dictionary.'''

sentence = "python is easy and python is powerful"

# 1. Convert the sentence into a list of words using split()
words = sentence.split()

# 2. Create an empty dictionary called word_count
word_count = {}

# 3. Loop through each word
for word in words:
  # 4. If the word already exists, increase its count by 1
  if word in word_count:
    word_count[word] += 1
  # 5. Otherwise, add the word with a count of 1
  else:
    word_count[word] = 1

# 6. Display the final dictionary
print("Word Count:", word_count)


'''3. Student Performance System
Starting data:
students = {    "Rahul": [85, 78, 90],    "Priya": [92, 88, 95],    "Amit": [35, 42, 38],    "Sneha": [65, 72, 80],    "Naveen": [75, 82, 70]}

Requirements:
1. Create a function to display all student records.
2. Create a function to calculate a student's average marks.
3. Create a function to determine Pass or Fail (average >= 40).
4. Loop through every student.
5. Display each student's name, average and result.
6. Count the total number of passed and failed students.'''

students = {
    "Rahul": [85, 78, 90],
    "Priya": [92, 88, 95],
    "Amit": [35, 42, 38],
    "Sneha": [65, 72, 80],
    "Naveen": [75, 82, 70]
}
# 1. Display all student records
def display_students(records):
  print("===== Student Records =====")
  for name, marks in records.items():
    print(f"{name}: {marks}")

# 2. Calculate a student's average marks
def calculate_average(marks):
  total = 0
  for mark in marks:
    total += mark
  return total / len(marks)

# 3. Determine Pass or Fail (average >= 40)
def check_result(average):
  if average >= 40:
    return "Pass"
  else:
    return "Fail"

# Run the program
display_students(students)

print("\n===== Performance Report =====")
passed = 0
failed = 0

# 4. Loop through every student
for name, marks in students.items():
  avg = calculate_average(marks)
  result = check_result(avg)

  # 5. Display name, average, and result
  print(f"{name} | Average: {avg:.2f} | Result: {result}")

  # 6. Count passed and failed students
  if result == "Pass":
    passed += 1
  else:
    failed += 1

print("\n===== Summary =====")
print("Total Passed:", passed)
print("Total Failed:", failed)
