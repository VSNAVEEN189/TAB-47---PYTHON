'''Problem 1 – Employee Management
Requirements:

Parent class: Employee
- Constructor accepts name and salary.
- Method display_employee() prints employee details.
Child class: Developer
- Constructor accepts name, salary, and language.
- Use super() to initialize parent attributes.
- Store the programming language.
- Method display_developer() prints all details.
 
Create this object: dev1 = Developer("Naveen", 60000, "Python") 
'''

print("=== SUPER() ===\n===== EMPLOYEE MANAGEMENT =====")

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        
    def display_employee(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        
class Developer(Employee):
    def __init__ (self,name,salary,language):
        super().__init__(name,salary)
        self.language = language
    
    def display_developer(self):
        self.display_employee()          
        print("Language:",self.language)
        
dev1 = Developer("Naveen",60000,"Python")
dev1.display_developer()        


'''Method overriding

Problem -2 
Create a parent class called Vehicle.

Parent class: Vehicle
- Method: start()
- Print: Vehicle is starting
Child class: Car(Vehicle)
- Override the start() method.
- Print: Car engine is starting
Create two objects:
vehicle1 = Vehicle()
car1 = Car()
'''
print("===== Method overriding =====")

class Vehicle:
    def start(self):
        print("Vehicle is starting")
        
class Car(Vehicle):
    def start(self):
        print("Car engine is starting")
        
vehicle1 = Vehicle()
vehicle1.start()

car1 = Car()
car1.start()        