'''Problem Statement -1

Create a Python class named Product that stores the name and price of a product. Your task is to overload the + operator so that adding two Product objects calculates and returns their combined price.

Requirements
1. Create a class named Product.
2. Define a constructor __init__() that accepts:
   - name
   - price
3. Implement the special method __add__(self, other).
4. Inside __add__(), calculate and return the sum of both product prices.
5. Create two product objects:
   - Laptop – ₹50,000
   - Mouse – ₹1,000
6. Add both objects using the + operator.
7. Display the total price.
'''

print("===== Product Price Calculator =====")

class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price
        
    def __add__(self, other):
        return self.price + other.price   
 
product1 = Product("Laptop", 50000)
product2 = Product("Mouse", 1000)

total = product1 + product2
print("Total price:", total) 


'''Problem 2: Student Details Using __str__()
Problem statement:
Create a class named Student that stores student information and displays it in a readable format whenever the object is passed to print().

Requirements:
1. Create a Student class.
2. Define __init__() with name, roll_no and course.
3. Implement the special method __str__().
4. Return the student's details as a formatted string.
5. Create two student objects and display them using print().'''

print("===== Student Details =====")

class Student:
    def __init__(self,name,roll_no,course):
        self.name = name
        self.roll_no = roll_no
        self.course = course
        
    def __str__(self):
        return f"Student name:{self.name}, Student roll no:{self.roll_no}, Student course:{self.course}"

s1 = Student("Naveen",1,"BCA")
s2 = Student("Rahul",2,"BCA")

print(s1)
print(s2)


'''Problem 3 – Employee Comparison Using __eq__()
Problem statement:
Create an Employee class that stores an employee's name, employee ID and department.

Implement __eq__() to compare two employee objects based on their employee IDs.

Requirements
1. Create an Employee class.
2. Define __init__() with name, employee_id and department.
3. Implement __eq__(self, other).
4. Return True if both employee IDs are equal; otherwise return False.
5. Create three employee objects and compare them using ==.'''

print("===== Employee comparison =====")

class Employee:
    def __init__(self,name,employee_id,department):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        
    def __eq__(self,other):
        return self.employee_id == other.employee_id
    
emp1 = Employee("Naveen",101,"IT")
emp2 = Employee("Rahul",102,"HR")
emp3 = Employee("Naveen",101,"IT")

print(emp1 == emp2)
print(emp1 == emp3)    


'''Mini Project
Before closing today's OOP revision, let's combine all three special methods.

Build a Shopping Cart Product System.

Create a Product class with:
- Product name
- Product ID
- Price
Implement:
1. __add__() – Add the prices of two products.
2. __str__() – Display product details in readable format.
3. __eq__() – Compare products using their product IDs.
Test:
- Display two product objects.
- Calculate their combined price.
- Compare two products with the same ID.
- Compare two products with different IDs.'''

print("===== Shopping Cart System =====")

class Product:
    def __init__(self,product_name,product_id,price):
        self.name = product_name
        self.id = product_id
        self.price = price
        
    def __add__(self,other):
        return self.price + other.price    
    
    def __str__(self):
        return f"Product name: {self.name} | Product_ID: {self.id} | Price: {self.price}"
    
    def __eq__(self,other):
        return self.id == other.id
    
product1 = Product("Laptop", 113,60000)
product2 = Product("Laptop", 113,65000)
product3 = Product("Mobile", 114,40000)

# Display product details
print("----- Product Details -------")
print(product1)
print(product2)
print(product3)

# Calculate total price
print("----- Pricing of the products --------")
total = product1 + product2
print("The total price of product1 and product2:",total)

# Compare two products with same id
print("----- Comparison of 2 products ------")
print(product1 == product2)

# Compare two products with different id
print(product1 == product3)