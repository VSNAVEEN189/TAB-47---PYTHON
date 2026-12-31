'''Problem -1

Write a Python program that:
- Takes a list of numbers.
- Prints every number using a loop.
- Prints the total number of elements in the list.
Then tell me the time complexity of your program and explain why.'''

print("------ Practise problem ------")

numbers = [1,2,3,4,5,6]

for num in numbers:
    print(num)
    
print("The total number of elements:",len(numbers))    


'''Problem-2  

Linear Search
Create a Python program that:
1. Takes a list of numbers.
2. Takes a number to search for.
3. Checks whether that number exists in the list.
4. Prints whether the number was found or not.
Condition: Use a for loop and if condition. Don't use in, index() or count().'''

print("------ Linear search ------")

numbers = [10,23,45,79,30]
search = int(input("Enter number to find in list:"))

found = False

for num in numbers:
    if num == search:
        found = True
        break
        
if found:
    print(f"The {search} is found")    
else:
    print(f"The {search} is not found")    


'''Problem-3 
Count occurrences
Given this list:
numbers = [10, 20, 10, 30, 10, 40, 20]

Write a Python program that:
1. Takes a number from the user.
2. Counts how many times that number appears in the list.
3. Displays the total occurrences.
Conditions:
- Use a for loop.
- Use an if condition.
- Don't use count().'''

print("----- Count Occurences ----")

numbers = [10, 20, 10, 30, 10, 40, 20]
target = int(input("Enter a number:"))

count = 0

for num in numbers:
    if num == target:
        count += 1
    
print(f"The number {target} appears {count} times")


'''Problem - 4  
Find the largest number
Given:
numbers = [12, 45, 7, 89, 34, 56]

Write a program to find the largest number without using max() or sort().
Requirements:
- Use a for loop.
- Use an if condition.
- Store the current largest number in a variable.
- Print the largest number.
Hint: Initially assume the first element is the largest.'''

print("------ Largest number ------")

numbers = [12, 45, 7, 89, 34, 56]

largest = numbers[0]

for num in numbers:
    if num > largest:
       largest = num
       
print("Largest number:",largest)        


'''Problem-5 

Find the second-largest distinct number without using sort() or max().
numbers = [12, 45, 7, 89, 34, 56, 89]
'''

print("----- Second largest num -------")

numbers = [12, 45, 7, 89, 34, 56, 89, 56]

largest = numbers[0]
second_largest = None

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num 
    elif num < largest and (second_largest is None or num > second_largest):
        second_largest = num
        
print(second_largest)        