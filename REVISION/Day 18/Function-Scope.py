'''Problem 1 — Employee Details

1. Accept three arguments.
2. Print the employee's name, age and department.
3. Call the function using:
   - name as a positional argument.
   - age and department as keyword arguments.'''
   
print("===== Employee details =====")
   
def employee_details(name, age, department):
       print(f"name:{name}")
       print(f"age:{age}")
       print(f"department:{department}")
       
employee_details("Naveen", age = 22, department= "Computer science")


'''Problem 2 — Product Billing

1. Accept product, price and quantity.
2. Calculate the total bill (price × quantity).
3. Print the product name and total bill.
4. Call the function using:
   - product as a positional argument.
   - price and quantity as keyword arguments.'''
   
print("===== Product Bill =====")
   
def product_bill(product, price, quantity):
    total_bill = price * quantity
    print("Product:", product)
    print("price:",price)
    print("qunatity:",quantity)
    print("Total Bill of:", total_bill)
   
product_bill("Laptop", quantity = 2, price = 50000)   


'''Problem 3 — Function Argument Order

Consider this function:
def course_details(course, duration, mode):   
print(course, duration, mode)

Call this function using:
- course as a keyword argument.
- duration as a positional argument.
- mode as a keyword argument.

Question: Is this a valid function call?'''

# print("===== Argument order ======")

# def course_details(course, duration, mode):   
#     print("course:",course)
#     print("duration:",duration)
#     print("mode:",mode)
# course_details(course = "Bca", "4 years", mode ="online")    IT GIVES INVALID SYNTAX ERROR
    
'''Problem 4 — Calculate Employee Salary

Write a function:
def calculate_salary(name, basic_salary, bonus, deduction):
                                                                                
1. Calculate final salary: basic_salary + bonus - deduction.
2. Print employee name and final salary.
3. Call the function using:                                            
   - name as positional.
   - basic_salary, bonus and deduction as keyword arguments.

# Test values:
- Name: Rahul
- Basic salary: 30000
- Bonus: 5000
- Deduction: 2000    
'''    

print("===== Employee salary ======")

def calculate_salary(name, basic_salary, bonus, deduction):
    salary = basic_salary + bonus
    final_salary = salary - deduction
    print("Final_salary:", final_salary)
    print("Employee name:", name)
    
calculate_salary("Rahul", basic_salary = 30000, bonus=5000,deduction=2000)    


'''Problem 5 — Local and Global Variables
Write a function called student_details() that:
1. Creates a local variable name = "Rahul".
2. Prints the local variable.
3. Accesses a global variable college = "KLU" and prints it.'''

print("===== Student details =====")

college = "KLU"

def student_details():
    name = "Naveen"
    print(name)
    print(college)
    
student_details()    


'''Problem 6 — Nested Functions
Write a program with:
1. An outer function called student_details().
2. An inner function called display_name().
3. The inner function should print "Naveen".
4. Call the inner function from inside the outer function.
5. Finally, call the outer function.'''

print("===== Nested function =====")

def student_details():
    
    def display_name():
        print("Student name:","Naveen")
        
    display_name()
 
student_details()        


'''Problem 7 — Nested Functions with Parameters
Now let's make the inner function reusable.

Write a function:
def employee_details():

1. Create an inner function called display_employee(name, department).
2. The inner function should print the employee's name and department.
3. Call the inner function from inside the outer function.
4. Pass "Rahul" and "IT" as arguments.'''

print("===== Employee details =====")

def employee_details():
    
    def display_employee(name,department):
        print("Name: ", name)
        print("Department:", department)
        
    display_employee("Rahul", "IT")
    
employee_details()    
        

'''Problem 8 — Student Marks
Write a function:
def student_marks(math, science, english):

Requirements:
1. Calculate total marks.
2. Calculate average marks.
3. Return both values.
4. Store the returned values in two separate variables.
5. Print total and average.
Test values:
- Math: 85
- Science: 90
- English: 80'''      

print("===== Student Marks =====") 

def student_marks(math,science,english):
    total = math+science+english
    average = total/3
    
    return total, average

total,average = student_marks(85,90,80)

print("Total Marks:",total)
print("Average Marks:",average) 


'''Problem 4 — Employee Salary Report

Write two functions:
- calculate_salary(basic, bonus) — returns the final salary.
- display_salary(name, basic, bonus) — calls calculate_salary() and prints the employee's name and final salary.

Test with:
- Name: Rahul
- Basic salary: 30000
- Bonus: 5000'''

print("===== Employee Salary Report =====")

def calculate_salary(basic,bonus):
    return basic + bonus

def display_salary(name,basic,bonus):
    result = calculate_salary(basic,bonus)
    print("Name:", name)
    print("Final Salary:", result)

display_salary("Rahul", 30000,5000)    


'''Problem 10: Final challenge — Student Performance Report
Combine today's concepts into one practical program.

Create two functions:
1. calculate_marks(math, science, english)
- Calculate total marks.
- Calculate average.
- Return both values.
2. student_report(name, math, science, english)
- Call calculate_marks() inside this function.
- Receive both returned values in separate variables.
- Print the student's name, total and average.

Test values:
- Name: Naveen
- Math: 85
- Science: 90
- English: 80'''

print("===== Student Performance Report =====")

def calculate_marks(math,science,english):
    total = math+science+english
    average = total/3
    
    return total,average

def student_report(math,science,english,name):
    total,average = calculate_marks(math,science,english)
    print("Students Name:", name)
    print("Total Marks:",total)
    print("Average Marks:", average)    

student_report(85,90,80, name ="Naveen")