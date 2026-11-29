'''Problem 1: Print Numbers
Write a Python program using a for loop to print the numbers from 1 to 10, each on a new line.'''

for i in range(1,11):
    print(i)
    
    
'''Problem 2: Sum of Numbers
Write a program using a for loop to calculate the sum of numbers from 1 to 10 and print the final total.'''

total = 0     

for number in range(1,11):
    total += number
    
print("The sum of numbers from 1 to 10 is",total)    


'''Problem 3: Multiplication Table
Write a program using a for loop that asks the user for a number and prints its multiplication table from 1 to 10.'''

multi = int(input("Enter a number between 1 to 10: "))

for number in range(1, 11):
    result = multi * number
    print(f"{multi} x {number} = {result}")


'''Problem 4: Count Even Numbers
Write a program using a for loop to count how many even numbers are between 1 and 20, inclusive.
Hint: Use a counter that starts at 0. Check whether each number is even using % 2 == 0, then increase the counter.
'''

count= 0 

for i in range(1,21):
    if i % 2== 0 :
        count+=1
    
print(count)   


'''Problem 5: Sum of Even Numbers
Write a program using a for loop to calculate the sum of all even numbers from 1 to 20, then print the total.'''

total = 0

for number in range(1,21):
    if number % 2 == 0:
        total += number
    
print(total)


'''Problem 6: Factorial Calculator
A factorial is the product of all positive integers from 1 up to a given number.

For example:

5! = 5 × 4 × 3 × 2 × 1 = 120

Your task:
1. Ask the user to enter a positive integer.
2. Calculate its factorial using a for loop.
3. Display the result.'''     

num = int(input("Enter a positive integer: "))

if num < 0:
    print("Factorial does not exist for negative numbers.")
else:
    factorial = 1
    
    for i in range(1, num + 1):
        factorial = factorial * i
        
    print(f"The factorial of {num} is {factorial}")

