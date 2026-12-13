'''Problem 1: Student Details
Write a function called student_details(**kwargs).

1. Accept multiple keyword arguments.
2. Use a for loop to access the details.
3. Print each key and its corresponding value.
4. Do not hardcode individual student details inside the function.'''

print("===== Student details ======")

def student_details(**kwargs):
    
     for key, value in kwargs.items():
        print(key, ":", value)
        
student_details(name="Naveen", age=22, course="BCA", city="Nagpur")        


'''Problem 2: Count Keyword Arguments
Write a function called count_details(**kwargs).

1. Accept multiple keyword arguments.
2. Count how many details are passed.
3. Return the count.
4. Don't use len().'''

print("===== Count details =====")

def count_details(**kwargs):
    
    count = 0 
    
    for key in kwargs:
        count +=1 
     
    return count
        
print(count_details(name="Rakesh", age=21, course="B.Tech CSE", college="IIT Bombay"))        


'''Problem 3: Find a Specific Detail
Write a function called get_student_detail(**kwargs).

Requirements:
1. Accept multiple keyword arguments.
2. Ask for a key using a parameter called search_key.
3. Return the corresponding value if the key exists.
4. If the key doesn't exist, return "Detail not found".'''

print("===== Student details =====")

def get_student_details(search_key, **kwargs):
    if search_key in kwargs:
        return kwargs[search_key]
    else :
        return "Detail not found"
    
detail = get_student_details(search_key = "age", name="Rakesh", age=21, course="B.Tech CSE", college="IIT Bombay")
print(detail)


'''Problem 4: Display Only Selected Details
Write a function called display_student(**kwargs).

Requirements:
1. Accept multiple keyword arguments.
2. Display only the name, course, and city details.
3. Use a for loop and an if condition.
4. Ignore all other details.'''

print("====== Display students ======")

def display_student(**kwargs):
    allowed_keys= ("name","course","city")
    
    for key,value in kwargs.items():
        if key in allowed_keys:
            print(key, ":", value)
            
display_student(name = "Naveen",age = 22,city = "Nagpur",course="BBA",college="IIT Bombay")            