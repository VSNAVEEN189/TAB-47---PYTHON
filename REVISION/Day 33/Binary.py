'''Problem 1

Task: Find an element using Binary Search.
Given:
numbers = [10, 20, 30, 40, 50, 60, 70]
target = 50

Your task:
1. Create low and high.
2. Calculate mid.
3. Check whether the middle element equals the target.
4. If the middle element is smaller, move low to mid + 1.
5. If the middle element is greater, move high to mid - 1.'''

print("------ Binary search ------")

numbers = [10, 20, 30, 40, 50, 60, 70]
target = 100

low = 0 
high = len(numbers) - 1

found = False

while low <= high:
    mid = (low + high) // 2 
    if numbers[mid] == target:
      found = True
      break
     
    elif numbers[mid] < target:
      low = mid + 1
      
    else:
     high = mid - 1
     
if found:
    print("Element found")
else:
    print("Element not found")
            
            
'''Problem 2: Find the Index Using Binary Search

1. Problem Statement
You are given a sorted list of integers and a target value.

Your task is to implement the Binary Search algorithm to find the index of the target element.

If the target exists, print its index. Otherwise, print that the element was not found.

2. Input
numbers = [5, 12, 18, 24, 31, 45, 57, 69]
target = 45

3. Your Task
Write a Python program that:
- Takes the given list and target.
- Searches for the target using Binary Search.
- Displays the target's index if found.
- Displays an appropriate message if not found.
'''            
print("----- Index search -----")

numbers = [5, 12, 18, 24, 31, 45, 57, 69]
target =  100

low = 0 
high = len(numbers)  - 1 

found_index = -1

while low <= high:
  mid = (low + high) // 2 
  
  if numbers[mid] == target:
    found_index = mid
    break
  elif numbers[mid] < target:
    low = mid + 1
  else:high = mid - 1
  
if found_index != -1:
  print(f"The element was found {found_index}")
else:
  print(f"The element was not found")  


'''
Problem 3: Count the Occurrences of a Target

We are working with:
numbers = [2, 4, 4, 4, 6, 8, 8, 10]
target = 4
 
'''

print("----- Occurences of the target -----")

def find_first(numbers, target):
    low = 0
    high = len(numbers) - 1
    first_index = -1

    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            first_index = mid
            high = mid - 1  # Keep searching left for an earlier match
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return first_index

def find_last(numbers, target):
    low = 0
    high = len(numbers) - 1
    last_index = -1

    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            last_index = mid
            low = mid + 1  # Keep searching right for a later match
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return last_index


numbers = [2, 4, 4, 4, 6, 8, 8, 10]
target = 7

first = find_first(numbers, target)
last = find_last(numbers, target)

if first != -1:
    count = last - first + 1
    print(f"Target {target} appears {count} times.")
else:
    print(f"Target {target} was not found.")
