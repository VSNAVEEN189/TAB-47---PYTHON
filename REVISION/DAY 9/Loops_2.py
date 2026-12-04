'''Problem 1: Count Digits Using a while Loop

Write a Python program that
1. Asks the user to enter a positive integer.
2. Uses a while loop to count its digits.
3. Prints the total number of digits.'''

number = int(input("Enter a positive integer: "))

count = 0

while number > 0:
    number //= 10  
    count += 1    

print("Total number of digits:", count)


'''Problem 2: Reverse a Number

Write a Python program that reverses a given positive integer using a while loop.'''

number = int(input("Enter a number: "))

reverse = 0

while number > 0:
    digit = number %10
    reverse = (reverse*10) + digit
    number //= 10
    
print(reverse)    


'''Problem 3: Palindrome Number 
Write a program that checks whether a number is a palindrome using a while loop.'''

number = int(input("Enter a positive integer: "))

original = number
reverse = 0

while number > 0:
    digit = number % 10
    reverse = (reverse * 10) + digit
    number //= 10

if original == reverse:
    print(f"{original} is a palindrome.")
else:
    print(f"{original} is not a palindrome.")