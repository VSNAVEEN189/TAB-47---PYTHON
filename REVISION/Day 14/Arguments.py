'''Problem 1: Create a function called welcome() with a default argument.

1. Create a function with a parameter named name.
2. Set its default value to "Guest".
3. Print Welcome, followed by the name.
4. Call the function once with "Naveen".
5. Call it again without passing any argument.'''

print("===== welcome() =====")

def welcome(name="Guest"):
    print("Hello", name)

welcome("Naveen")
welcome()


'''Problem 2 – Default Arguments
Create a function called calculate_bill().

1. Accept two parameters: price and quantity.
2. Set the default value of quantity to 1.
3. Calculate the total bill (price * quantity).
4. Return the total.'''

print("===== calculate_bill() =====")

def calculate_bill(price,quantity=1):
    total = price*quantity
    return total

print(calculate_bill(100))
print(calculate_bill(100,3))


'''Problem 3 – Default Arguments
Create a function called calculate_discount().

1. Accept price and discount.
2. Set the default discount to 10 (10%).
3. Calculate the discounted price.
4. Return the final price.'''

print("===== calculate_discount() =====")

def calculate_discount(price,discount=10):
    return price-(price*discount/100)

print(calculate_discount(1000))
print(calculate_discount(1000,20))


'''Problem 4 – Default Arguments
Create a function called calculate_salary().

1. Accept two parameters: basic_salary and bonus.
2. Set the default bonus to 2000.
3. Calculate total salary (basic_salary + bonus).
4. Return the total salary.'''

print("===== calculate_salary() ======")

def calculate_salary(basic_salary,bonus=2000):
    return basic_salary + bonus

print(calculate_salary(15000))
print(calculate_salary(15000,5000))


'''Problem 5 - Keyword arguments
Create a function called student_details().

1. Accept three parameters: name, age, and course.
2. Print all three details.
3. Call the function using keyword arguments.
4. Pass the arguments in a different order from the function definition.'''

print("===== student details =====")

def student_details(name,age,course):
    print("Name - ",name)
    print("Age - ",age)
    print("Course - ",course)
    
student_details(name="Naveen", age=22, course="BCA")
    
    
'''Problem 6 – Keyword Arguments
Create a function called calculate_total().

1. Accept price, quantity, and tax.
2. Calculate the subtotal: price * quantity.
3. Calculate the tax amount: subtotal * tax / 100.
4. Return subtotal + tax amount.
5. Call the function using keyword arguments in a different order.'''    

print("===== calculate total ======")

def calculate_total(price,quantity,tax):
    subtotal = price * quantity
    tax_amount = subtotal * tax / 100
    return subtotal + tax_amount

print(calculate_total(quantity = 2,tax = 5,price = 1000))
        
        
'''Problem 7 – Default + Keyword Arguments
Create a function called order_details().

1. Accept item, price, and quantity.
2. Set the default quantity to 1.
3. Calculate the total amount (price * quantity).
4. Return the total.
5. Call the function using keyword arguments.
6. Test once without providing quantity and once with quantity'''        

print("===== order details ======")

def order_details(item,price,quantity=1):
    total = price * quantity
    return total

print(order_details(item="Laptop", price = 50000))
print(order_details(item="Mobile", price= 21000,quantity=3))


'''Problem 8 – Practical Challenge
Create a function called calculate_average().

1. Accept name, mark1, mark2, and mark3.
2. Set a default value of bonus=0.
3. Calculate the total marks, including the bonus.
4. Calculate the average by dividing the total by 3.
5. Return the average.
6. Call the function using keyword arguments in a different order.'''

print("===== student marks calculator ======")

def calculate_average(name,mark1,mark2,mark3,bonus=0):
    total_marks = mark1 + mark2 + mark3 + bonus
    average = total_marks / 3 
    return average

print(calculate_average(name= "Naveen", mark2= 99,mark1 = 88,mark3=90))
print((calculate_average(name = "rakesh", mark1 = 89,mark2=86,mark3=91,bonus=50)) )


'''Problem 9 – Create calculate_final_price().

1. Parameters: product, price, quantity, discount.
2. Default values: quantity=1, discount=0.
3. Calculate total price.
4. Subtract the discount percentage.
5. Return the final price.
6. Use keyword arguments in a different order.'''

print("===== calculate final price =====")

def calculate_final_price(product,price,quantity=1,discount=0):
    total = price*quantity
    final_price = total - (total*discount/100)
    return final_price

print(calculate_final_price(price = 60000,product = "Laptop"))
print(calculate_final_price(quantity = 3,discount = 20,price = 50000,product = "Mobile"))