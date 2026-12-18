'''Problem 1: Validate Age
Write a function called validate_age(age).

1. Accept age as a function parameter.
2. If age is greater than 0, return "Valid age".
3. If age is 0 or negative, return "Invalid age".
4. Use if-else.'''

print("===== Age =====")

def validate_age(age):
    if age > 0:
        return "Valid age"
    else:
        return"Invalid age"
        
print(validate_age(21))
print(validate_age(0))
print(validate_age(-5))            


'''Problem 2 — Validate Student Marks
Write a function called validate_marks(marks).

1. Accept marks as a parameter.
2. If marks are between 0 and 100 (inclusive), return "Valid marks".
3. Otherwise, return "Invalid marks".
4. Use if-else.'''

print("===== Student marks =====")

def validate_marks(marks):
    if marks >= 0 and marks <= 100:
        return "Valid marks"
    else:
        return "Invalid marks"
    
print(validate_marks(85))
print(validate_marks(0))
print(validate_marks(100))
print(validate_marks(120))
print(validate_marks(-10))    


'''Combined Practical Challenge

Problem 3: Student Result System
Build a function called student_result(name, marks).

1. Accept a student's name and a list of marks.
2. Validate every mark: it must be between 0 and 100.
3. If any mark is invalid, return "Invalid marks entered".
4. Otherwise, calculate the total and average using a loop.
5. If the average is 40 or above, return the student's name, average and "Pass".
6. Otherwise, return the student's name, average and "Fail".'''

print("===== Student Result system ======")

def student_result(name,marks):
    total = 0
    
    for mark in marks:
        if mark < 0 or  mark > 100 :
            return"Invalid marks entered"
        total += mark
        
    average = total/len(marks)
    
    if average >=40:
        return name,average, "Pass"
    else :
        return name,average, "Fail"
    
print(student_result("Naveen", [80, 75, 90, 85]))
print(student_result("Rahul", [30, 35, 25, 40]))
print(student_result("Priya", [80, 120, 90, 85]))        