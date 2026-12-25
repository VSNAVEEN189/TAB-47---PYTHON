'''Problem 1: Create a Student Class

Requirements:
1. Create a class named Student.
2. Define a constructor using __init__().
3. Accept three parameters: name, age, and course.
4. Store them using self.
5. Create two objects:
   - Naveen, 22, BCA
   - Rahul, 21, Python
'''
print("===== Student-Class =====")

class Student:
    college = "KLU"
    
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course
        
# Step 2 
# Instance Method
# Now let's move one step forward.

# Inside your Student class, create a method named display_details().

# Requirements:
# 1. It should accept self.
# 2. Print the student's name.
# 3. Print the student's age.
# 4. Print the student's course.

    def display_details(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Course:",self.course)
        
student1 = Student("Naveen",22,"BCA")
student2 = Student("Rahul",21,"BSC")

'''Practice Problem 2
Update your existing Student class.

Requirements:
1. Add a class variable college = "KLU".
2. Create two student objects.
3. Display each student's name and college.
4. Change the college variable using the class name:
Student.college = "KL University"
5. Display the college again for both objects.'''

        
print(student1.name,"--",student1.college)
print(student2.name,"--",student2.college)

Student.college = "KL UNIVERSITY"

print(student1.name,"--",student1.college)
print(student2.name,"--",student2.college)

