'''Problem 1
Create a function named welcome() that prints the following message
Welcome to my Python learning journey!
I am learning functions today.

Use the def keyword.
Write both print statements inside the function.
Call the function to execute it.'''

print("===== Welcome ======")
def welcome():
    print("Welcome to my Python learning journey!\n" 
          "I am learning functions today.")
    
welcome()    
    

'''Problem 2: Function with repeated execution
Task: Create a function named show_numbers() that prints numbers from 1 to 5 using a for loop'''    

print("===== Repeated execution =====")

def show_numbers():
    for i in range(1,6):
        print(i)

show_numbers()        


'''Problem 3: 
Function with a parameter

Create a function named square() that:
1. Accepts one number as a parameter.
2. Calculates its square.
3. Prints the result.'''

print("===== Square =====")

def square(num):
    result = num * num
    print("The square of num is", result)

square(5)
  
  
'''Problem 4: Function with two parameters

Create a function named add_numbers() that:
1. Accepts two numbers as parameters.
2. Adds both numbers.
3. Prints their sum.'''  

print("===== Addition =====")

def add(num1,num2):
    result = num1 + num2
    print("The addition of 2 sum is", result)
    
add(10,20)    


'''Problem 5 – Function with a condition
Create a function named check_even_odd() that:
1. Accepts one integer as a parameter.
2. Checks whether the number is even or odd.
3. Prints the appropriate result.'''

print("===== Check even or odd =====")

def check_even_odd(num):
    if num % 2 == 0:
        print(f"{num} is even ")
    else:
        print(f"{num} is odd") 
        
check_even_odd(3)
check_even_odd(8)           


'''Problem 6 – Function with user input

Create a function named calculate_cube() that:
1. Accepts one number as a parameter.
2. Calculates its cube.
3. Prints the result.
4. Takes input from the user outside the function.
5. Passes that input to the function.'''

print("===== Cube =====")

def calculate_cube(num):
    result = num ** 3
    print(f"The calculated cube of {num} is {result}")
    
user_num = float(input("Enter a number: "))

calculate_cube(user_num)    


'''Problem 7 – Function with return
Create a function named multiply() that:
1. Accepts two numbers.
2. Multiplies them.
3. Returns the result using return.
4. Stores the returned value in a variable outside the function.
5. Prints that variable.'''

print("===== Multiplication =====")

def multiple(num1,num2):
    return num1 * num2
    
result = multiple(10,3)

print(result)


'''Problem 8 – Use the returned value
Create a function named calculate_area() that:
1. Accepts length and width.
2. Calculates the rectangle's area.
3. Returns the result.
4. Stores the returned value outside the function.
5. Prints the final area.'''

print("===== Area =====")

def calculate_area(length,width):
    return length*width

result = calculate_area(10,4)

print(result)


'''Problem 9 – Function with return and condition
Create a function named find_largest() that:
1. Accepts two numbers.
2. Compares both numbers.
3. Returns the larger number.
4. If both are equal, returns either number.
5. Prints the returned result outside the function.'''

print("===== Largest number =====")

def find_largest(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

result = find_largest(15, 10)

print(result)


'''Problem 10: Create a function named check_eligibility()

Accept a person's age as a parameter.
If age is 18 or above, return "Eligible to vote".
Otherwise, return "Not eligible to vote".
Take age as user input outside the function.
Store the returned value in a variable.
Print the result outside the function.'''

print("===== Age checker ======")

def check_eligibility(age):
    if age >=18:
        return "Eligible to vote"
    else:
        return "Not eligible to vote"
        
user_age = int(input("Enter you age: ")) 

eligibility_checker = check_eligibility(user_age)

print(f"The person is {eligibility_checker}")       