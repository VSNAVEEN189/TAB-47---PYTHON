'''Problem 1 – Employee Salary Management
Create an Employee class.

Requirements:
1. Create a constructor accepting name and salary.
2. Store name as a public attribute.
3. Store salary as a private-style attribute using __salary.
4. Create a getter method called get_salary().
5. Create a setter method called set_salary(new_salary).
6. Allow salary updates only when the new salary is greater than zero.'''

print("====== Getters and Setters ======")

class Employee:
    def  __init__ (self,name,salary):
        self.name = name
        self.__salary = salary 
        
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,new_salary):
        if new_salary > 0:
            # This updates the existing private-style salary attribute.
            self.__salary = new_salary
            print("Salary updated successfully")
        else:
            print("Invalid salary")
            
            
emp1 = Employee("Naveen",60000) 
print(emp1.get_salary())   
emp1.set_salary(-5000)
print(emp1.get_salary())