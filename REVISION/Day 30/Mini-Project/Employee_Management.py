'''Employee Management System
Problem statement

Build a Python-based system that can:
- Store employee details.
- Manage different employee roles.
- Calculate salaries.
- Display employee information.
- Validate salary updates.

Concept	We'll use it

Encapsulation- Protect employee salary
Inheritance- Developer and Manager inherit Employee
super()- Reuse parent constructor
Method overriding- Different role-specific details
Polymorphism- Same method, different outputs
Abstraction- Define a common employee structure


Project structure
Develop it in five stages:
1. Build the parent Employee class.
2. Add Developer and Manager child classes.
3. Implement salary calculation and method overriding.
4. Introduce polymorphism to manage different employees through one function.
5. Test the complete system and improve validation.'''



from abc import ABC, abstractmethod

print("------- Employee Management System -------")

# Parent class
class Employee(ABC):
    def __init__(self,name,employee_id,salary):
        self.name = name
        self.employee_id = employee_id
        # ---------Validate initial salary---------
        if salary > 0:
            self.__salary = salary 
        else:
            raise ValueError("Invalid salary, Salary must be positive!")
    
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,new_salary):
        if new_salary >0:
            self.__salary = new_salary
            print("Salary updated successfully!")
        else:
            print("Invalid salary! Enter a positive amount.")

    @abstractmethod
    def calculate_salary(self):
        pass

    
# Developer class             
class Developer(Employee):
    def __init__ (self,name,employee_id,salary,programming_language):
        super().__init__(name,employee_id,salary) 
        self.programming_language = programming_language
        
    def calculate_salary(self):
        return self.get_salary()+5000    


# Manager class
class Manager(Employee):
    def __init__(self,name,employee_id,salary,team_size):
        super().__init__(name,employee_id,salary)
        self.team_size = team_size
        
    def calculate_salary(self):
        return self.get_salary()+10000      
    
      
# Polymorphic display function
def display_salary(employee):
    print("Employee name:", employee.name)
    print("Employee ID:", employee.employee_id)

    if isinstance(employee, Developer):
        print("Programming language:", employee.programming_language)

    elif isinstance(employee, Manager):
        print("Team size:", employee.team_size)

    print("Employee salary:", employee.calculate_salary())
    print("-" * 30)


# Main program
def main():

    # 1. Create valid employees
    developer = Developer("Naveen", 101, 40000, "Python")
    manager = Manager("Naveen", 100, 65000, 5)

    # 2. Store employees in a list
    employees = [developer, manager]

    # 3. Display employee details
    for employee in employees:
        display_salary(employee)

    # 4. Test invalid salary
    try:
        invalid_dev = Developer("Rahul", 102, -5000, "Python")
    except ValueError as e:
        print("Error:", e)


# Program entry point
if __name__ == "__main__":
    main()
    