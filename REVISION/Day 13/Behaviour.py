'''Problem 1: Return with conditions

Task: Create a function named check_number() that:
1. Accepts one number.
2. If the number is positive, return "Positive".
3. If the number is negative, return "Negative".
4. Otherwise, return "Zero".
5. Store the returned value in a variable and print it outside the function'''

print("===== Return with conditions =====")
def check_number(num):
    if num > 0:
       return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"
        
        
result = check_number(10)   
print(result)        
result_1 = check_number(0) 
print(result_1)
result_2 = check_number(-1)  
print(result_2)               


'''Problem 2: Return the largest of three numbers

Create a function named find_largest() that:
1. Accepts three numbers.
2. Compares all three numbers.
3. Returns the largest number.
4. Stores the returned value outside the function.
5. Prints the result.
'''

print("===== largest of three numbers =====")
def find_largest(num1,num2,num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num3 and num2 >= num1:
        return num2
    else:
        return num3
    
result = find_largest(3,88,10)
print("The largest num is",result)    


'''Problem 3: Return the sum of even numbers 

Create a function named sum_even_numbers() that:
1. Accepts a list of numbers as a parameter.
2. Iterates through the list using a for loop.
3. Checks whether each number is even.
4. Adds only even numbers.
5. Returns the final sum.
6. Prints the returned value outside the function.
'''

print("===== sum of even numbers =====")
def sum_even_numbers(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num
    return total

sample_list = [1,2,6,8,10]
result = sum_even_numbers(sample_list)
print(result) 


'''Problem 4: Count vowels using a function

Create a function named count_vowels() that:
1. Accepts a string as a parameter.
2. Iterates through each character.
3. Counts the vowels (a, e, i, o, u).
4. Returns the total vowel count.
5. Prints the returned value outside the function.
'''
print("===== Count vowels =====")
def count_vowels(string):
    count = 0 
    for char in string:
        if char in 'aeiou':    
          count += 1
    return count

sample_string = "naveen"      
result = count_vowels(sample_string)
print(result)



'''Problem 5: Student Result Calculator

Create a function named calculate_result() that:
1. Accepts marks from three subjects as parameters.
2. Calculates the total marks.
3. Calculates the average.
4. If the average is 40 or above, return "Pass".
5. Otherwise, return "Fail".
Outside the function:
- Call the function with three marks.
- Print the returned result.'''

print("===== Student Result Calculator ======")
def calculate_result(mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    average = total / 3
    
    if average >= 40:
        return "Pass"
    else:
        return "Fail"

result = calculate_result(55, 42, 38)
print(result)  