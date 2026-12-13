'''Problem 1: Calculate Total Marks

Write a function called calculate_marks(**kwargs).
1. Accept multiple keyword arguments representing subjects and marks.
2. Calculate the total marks using a loop.
3. Ignore non-mark details such as name and college.
4. Return the total.'''

# print("===== Total marks =====")

# def calculate_marks(**kwargs):
#     total = 0

#     for key, value in kwargs.items():
#         if key not in ("name","college"):
#             total += value

#     return total

# print(calculate_marks(name="Naveen",college="KLU",Python=85,Java=90,DBMS=80))


'''Problem 2: Find the highest mark

1. Accept student details and subject marks.
2. Ignore name and college.
3. Find the highest subject mark using a loop.
4. Do not use max().
5. Return the highest mark.'''

# print("===== Highest mark =====")
 
# def highest_mark(**kwargs):
#   highest = None

#   for key, value in kwargs.items():
#     if key not in ("name", "college"):
#       if highest is None or value > highest:
#         highest = value

#   return highest

# result = highest_mark(name="Rohan", college="VNIT", math=85, science=92, english=78)
# print(result)


'''Problem 3: Find the Lowest Mark

- Accept student details and subject marks.
- Ignore "name" and "college".
- Find the lowest subject mark using a loop.
- Do not use min().
- Return the lowest mark.'''

# print("===== Lowest =====")

# def lowest_mark(**kwargs):
#     lowest = None
    
#     for key, value in kwargs.items():
#         if key not in ("name", "college"):
#             if lowest is None or value < lowest:
#                 lowest = value
                
#     return lowest 

# print(lowest_mark(name="Rohan",college="VNIT",math=85,science=92,english=78))            


'''Problem 4 :Count Subjects Above 80
Write a function:
def count_subjects_above_80(**kwargs):

1. Accept student details and subject marks.
2. Ignore "name" and "college".
3. Count how many subjects have marks strictly greater than 80.
4. Use a loop and counter.
5. Do not use len() or other shortcuts.'''

# print("===== Count subjects =====")

# def count_subjects_above_80(**kwargs):
#     count = 0 
    
#     for key ,value in kwargs.items():
#         if key not in ("name", "college"):
#             if value > 80:
#                 count +=1
            
#     return count        

# print(count_subjects_above_80(name="Rohan",college="VNIT",math=85,science=92,english=78,computer=80))        
            
            
'''Problem 5: Generate Student Marks Summary
def student_marks_summary(**kwargs):

1. Accept student name, college and subject marks.
2. Calculate total marks.
3. Find the highest mark.
4. Find the lowest mark.
5. Count subjects with marks above 80.
6. Return all four results.'''            

print("===== Student Marks summary =====")

def student_report(**kwargs):
  # 1. Sticky notes (starting variables)
  total = 0
  highest = None
  lowest = None
  above_80 = 0

  for key, value in kwargs.items():
    if key not in ("name", "college"):
      total += value

      if highest is None or value > highest:
        highest = value

      if lowest is None or value < lowest:
        lowest = value

      if value > 80:
        above_80 += 1

 
  return total, highest, lowest, above_80

total, highest, lowest, count = student_report(name="Rohan", college="VNIT", math=85, science=92, english=78, history=88)

print("Total Marks:", total)
print("Highest Mark:", highest)
print("Lowest Mark:", lowest)
print("Subjects > 80:", count)
