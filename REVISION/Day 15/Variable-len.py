'''Problem 1 : 

Create a function called calculate_sum() using *args.

1. Accept any number of numerical arguments.
2. Calculate their sum using a loop.
3. Return the total.
4. Test the function with these calls:'''

print("===== Sum =====")

def add_numbers(*args):
    total = 0

    for num in args:
        total += num

    return total

print(add_numbers(10, 20))
print(add_numbers(10, 20, 30))
print(add_numbers(10, 20, 30,30))


'''Problem2 : Create a function called find_largest() using *args.

1. Accept any number of numerical arguments.
2. Find the largest number using a loop.
3. Return the largest number.
4. Don't use Python's built-in max() function.'''

print("===== Largest =====")

def find_largest(*args):
    if not args:
        return None

    largest = args[0]
 
    for num in args[1:]:
        if num > largest:
            largest = num
            
    return largest

result = find_largest(10, 45, 23, 89, 12)
print("Largest number:", result)


'''Problem 3: Create a function called count_even_numbers().

1. Accept any number of numerical arguments using *args.
2. Count how many numbers are even.
3. Return the count.
4. Do not use len() to calculate the count.'''

print("===== Even Numbers ======")

def count_even_numbers(*args):
    count = 0
    
    for num in args:
        if num % 2 == 0:
         count += 1 
        
    return count

print(count_even_numbers(2,55,78,44))    


'''Problem 4 : Create a function called calculate_average() using *args.

1. Accept any number of numerical arguments.
2. Calculate their sum using a loop.
3. Count how many numbers were provided.
4. Calculate and return their average.
5. Don't use the built-in sum() function.'''

print("===== Average =====")

def calculate_average(*args):
    total = 0 
    count = 0
    
    for num in args:
        total += num
        count += 1

    average = total/count
    return average

print(calculate_average(10,20,30,40))


'''Problem 5: Write a function called calculate_product(*args).

1. Accept any number of numbers.
2. Multiply all numbers using a loop.
3. Do not use the built-in math.prod().
4. Return the final product.'''

print("===== Products =====")

def calculate_product(*args):
    product = 1
    
    for num in args:
        product*= num
        
    return product

print(calculate_product(4,22,7))    


'''Problem 6: Count positive numbers

1. Accept multiple numbers.
2. Count only numbers greater than zero.
3. Use a for loop and an if condition.
4. Return the count.'''

print("===== Count Positive numbers =====")

def count_positive(*args):
    count = 0
    
    for num in args:
        if num > 0:
            count += 1
            
    return count

print(count_positive(2,44,6,8,0,-2,-5))


'''Problem 7: Find the smallest number
Write a function called find_smallest(*args).

- Accept multiple numbers.
- Find the smallest using a loop.
- Do not use min().
- Return the smallest number.'''

print("===== smallest =====")

def find_smallest(*args):
    if not args:
        return None

    smallest = args[0]
 
    for num in args[1:]:
        if num < smallest:
            smallest = num
            
    return smallest

result = find_smallest(10, 45, 23, 89, 12)
print("smallest number:", result)


'''Problem 8: Count negative numbers

1. Accept multiple numbers.
2. Count only numbers smaller than zero.
3. Use a for loop and an if condition.
4. Return the count.
'''

print("===== Count negative =====")

def count_negative(*args):
    count = 0 
    
    for num in args:
        if num < 0:
            count +=1
            
    return count

print(count_negative(3,-3,-66))          


'''Problem 9: Sum only positive numbers
Write a function called sum_positive(*args).

1. Accept multiple numbers.
2. Add only numbers greater than zero.
3. Use a for loop and an if condition.
4. Return the total.'''

print("===== Sum of positive =====")

def sum_positive(*args):
    total = 0
    
    for num in args:
        if num > 0: 
         total += num
        
    return total

print(sum_positive(2,345,78))    
print(sum_positive(10, -5, 20, 0, -3, 8))

'''Problem 10: Find the second largest number

Write a function called second_largest(*args).
1. Accept multiple numbers.
2. Find the second-largest distinct number.
3. Use loops and conditions.
4. Do not use sort() or max().'''

print("===== Second largest number =====")

def second_largest(*args):
  largest = None
  second = None

  for num in args:
    if largest is None or num > largest:
      second = largest
      largest = num
      
    elif num != largest and (second is None or num > second):
      second = num

  return second

print(second_largest(22,15,44,78,90))