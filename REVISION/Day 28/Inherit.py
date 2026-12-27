'''Problem 2 – Employee and Developer
Create two classes:
1. Employee – Parent class
2. Developer – Child class

Requirements:
- In Employee, create a constructor accepting name and salary.
- Create a method display_employee() to display both details.
- Create Developer that inherits from Employee.
- Create an object of Developer.
- Call the parent's display method using the child object.'''

print("===== INHERITANCE =====")

class Employee:
    def __init__ (self,name,salary):
        self.name = name
        self.salary = salary
        
    def display_employee(self):
        print("Employee:", self.name)
        print("Salary:",self.salary)      
        
# emp1 = Employee("Naveen",60000)    
# emp1.display_employee()

class Developer(Employee):
    pass

dev1 = Developer("Naveen",60000)
dev1.display_employee()

 
'''Types of inheritance
1. Single inheritance - one child inherits from one parent , Employee -> Developer.
2. Multilevel inheritance - Where a child class becomes the parent for another class, Person -> Employee -> Developer.
3. Multiple inheritance - one child inherits from multiple parents 2 or more at a same time, Father + Mother -> Child. One child multiple parents
4. Hierarchical inheritance - Multiple child class inherit from the same single parent class, Employee -> Developer,Manager.
5. Hybrid inheritance - Combination of 2 or more inheritance type, Employee -> Developer and Analyst -> Techlead.
'''

'''Practical 1: Single inheritance
Real-world example: Employee and Developer
A Developer is an Employee, so the Developer class can inherit employee details.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_employee(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Developer(Employee):
    def show_role(self):
        print("Role: Python Developer")


dev1 = Developer("Naveen", 60000)

dev1.display_employee()
dev1.show_role()

Main task: Modify the example yourself:
1. Add an experience parameter to the Employee constructor.
2. Store it using self.experience.
3. Display experience inside display_employee().
4. Create a Developer object with 2 years of experience.
'''

print("====== Single Inheritance =====")

class Employee:
    def __init__(self, name, salary, experience):
        self.name = name
        self.salary = salary
        self.experience = experience

    def display_employee(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Experience:",self.experience)

class Developer(Employee):
    def show_role(self):
        print("Role: Python Developer")
    
    def show_exp(self):
        print("Experience:", self.experience, "years")


dev1 = Developer("Naveen", 60000,2)

dev1.display_employee()
dev1.show_role()
dev1.show_exp()


'''Practical Example 2: Multiple inheritance

Imagine a Python Developer has knowledge of both programming and databases.

Your task
Create these three classes:

Parent 1: Programming
- Method: show_language()
- Print: Language: Python
Parent 2: Database
- Method: show_database()
- Print: Database: MongoDB
Child: Developer(Programming, Database)
- Method: show_role()
- Print: Role: Python Developer
Create dev1 and call all three methods.

'''
print("===== Multiple Inheritance ======")

class Programming:
    def show_language(self):
        print("Language: Python")
        
class Database:
    def show_database(self):
        print("Database: MongoDB")
 
class Developer(Programming,Database):
    def show_role(self):
        print("Role: Python Developer")
        
dev1 = Developer()
dev1.show_language()
dev1.show_database()
dev1.show_role()


'''Practical 3: Multilevel inheritance
Example: 
class Person:
    def show_name(self):
        print("Name: Naveen")


class Employee(Person):
    def show_salary(self):
        print("Salary: 60000")


class Developer(Employee):
    def show_role(self):
        print("Role: Python Developer")


dev1 = Developer()

dev1.show_name()
dev1.show_salary()
dev1.show_role()

Main task: Modify this example:
1. Add an age attribute to Person using a constructor.
2. Add a method show_age().
3. Create a Developer object with your name and age.
4. Call all four methods: show_name(), show_age(), show_salary(), and show_role().
'''

print("===== Multilevel Inheritance =====")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_name(self):
        print("Name:", self.name)

    def show_age(self):
        print("Age:", self.age)
        
class Employee(Person):
    def show_salary(self):
        print("Salary: 60000")

class Developer(Employee):
    def show_role(self):
        print("Role: Python Developer")
    

dev1 = Developer("Naveen",22)

dev1.show_name()
dev1.show_age()
dev1.show_salary()
dev1.show_role()


'''Practical 4: Hierarchical inheritance
One company has multiple employee roles: Developer and Manager.

Both inherit common employee details from the same parent.

Your practice task
Create three classes:

1. Employee
- Constructor: name, salary
- Method: display_employee()
2. Developer(Employee)
- Method: show_role()
- Print Role: Python Developer
3. Manager(Employee)
- Method: show_role()
- Print Role: Project Manager

Create two objects:
dev1 = Developer("Naveen", 60000)
mgr1 = Manager("Rahul", 80000)
'''

print("===== Hierarchical Inheritance =====")

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        
    def display_employee(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        
class Developer(Employee):
    def show_role(self):            
        print("Role: Python Developer")

class Manager(Employee):
    def show_role(self):
        print("Role: Project Manager")        
        
dev1 = Developer("Naveen", 60000)
dev1.display_employee()
dev1.show_role()

mgr1 = Manager("Rahul", 80000)
mgr1.display_employee()
mgr1.show_role()
        
        
'''Practical 5: Hybrid inheritance
Hybrid inheritance is a combination of two or more inheritance types.

Your practice task
Create these classes:
1. Employee – method show_employee() prints Employee: Naveen.
2. Developer(Employee) – method show_developer() prints Skill: Python.
3. Manager(Employee) – method show_manager() prints Department: IT.
4. TeamLead(Developer, Manager) – method show_role() prints Role: Team Lead.

Create an object:
lead = TeamLead()

Call all four methods.
'''        

print("==== Hybrid Inheritance =====")

class Employee:
    def show_employee(self):
        print("Employee name: Naveen")
        
class Developer(Employee):
    def show_developer(self):
        print("Skills: Python")
        
class Manager(Employee):
    def show_manager(self):
        print("Department: IT")
      
class TeamLead(Developer, Manager):
    def show_role(self):
        print("Role: Team Lead")
        
lead = TeamLead()
lead.show_employee()
lead.show_developer()
lead.show_manager()
lead.show_role()              