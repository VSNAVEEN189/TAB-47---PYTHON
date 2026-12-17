'''Problem 1 — Find the Largest Number
Write a function:
def find_largest(numbers):

1. Accept a list of numbers.
2. Find the largest number using a for loop.
3. Do not use max().
4. Return the largest number.'''

print("===== Largest number =====")

def find_largest(numbers):
  largest = numbers[0]

  for num in numbers:
    if num > largest:
     largest = num

  return largest

nums = [12, 45, 7, 89, 23]
print("Largest number:", find_largest(nums))


'''Problem 2: Calculate the Average
Write a function called calculate_average(numbers).

1. Accept a list of numbers.
2. Calculate the total using a for loop.
3. Calculate the average.
4. Return the average.
5. Do not use sum().'''

print("===== Average =====")

def calculate_average(numbers):
    total = 0
    
    for num in numbers:
        total += num
        
    average = total/len(numbers)
    return average
    
nums = [80, 90, 70, 60, 100]    
print("Average", calculate_average(nums))


'''Problem 3: Count Even Numbers
Write a function count_even(numbers).

1. Accept a list of numbers.
2. Use a for loop.
3. Count how many numbers are even.
4. Return the count.
5. Do not use count().'''

print("===== Even numbers =====")

def count_even(numbers):
    count = 0 
    
    for num in numbers:
        if num % 2 == 0:
            count += 1
    
    return count

numbers = [12, 7, 8, 15, 20, 3, 10]
print(count_even(numbers))


'''Problem 4: Separate Positive and Negative Numbers
Write a function called separate_numbers(numbers).

1. Accept a list of numbers.
2. Create two empty lists: positive and negative.
3. Use a for loop.
4. Add positive numbers to the positive list.
5. Add negative numbers to the negative list.
6. Return both lists.'''

print("===== Positive and negative numbers =====")

def separate_numbers(numbers):
    positive = []
    negative = []
    
    for num in numbers:
        if num > 0 :
            positive.append(num)
        elif num < 0:
            negative.append(num)
            
    return positive,negative        
    
numbers = [10, -5, 8, -2, 0, 15, -7]    
positive,negative = separate_numbers(numbers)

print("The positive list :", positive)
print("The negative list :", negative)


'''Problem 5: Calculate Student's Total Marks
Write a function called calculate_total(marks).

Given dictionary:
marks = {    "Math": 85,    "Science": 90,    "English": 78,    "History": 88}

Requirements:
1. Accept a dictionary as an argument.
2. Use a for loop.
3. Calculate the total marks of all subjects.
4. Return the total.
5. Do not use sum().'''

print("===== Total marks =====")
def calculate_total(marks):
  total = 0

  for score in marks.values():
    total += score

  return total

marks = {
    "Math": 85,
    "Science": 90,
    "English": 78,
    "History": 88,
}

print("Total marks:", calculate_total(marks))


'''Problem 6: Find the Student with the Highest Marks
Write a function called find_topper(students).

Given dictionary:
students = {    "Rahul": 85,    "Naveen": 92,    "Priya": 88,    "Amit": 79}

1. Accept a dictionary.
2. Use a for loop.
3. Find the student with the highest marks.
4. Return both the student's name and marks.
5. Do not use max().'''

print("===== Highest marks =====")

def find_topper(students):
  topper_name = None
  highest_marks = None

  for name, marks in students.items():
    if highest_marks is None or marks > highest_marks:
      highest_marks = marks
      topper_name = name

  return topper_name, highest_marks

students = {
    "Rahul": 85,
    "Naveen": 92,
    "Priya": 88,
    "Amit": 79,
}

name, score = find_topper(students)
print(f"Topper: {name} with {score} marks")