'''Problem 1
Create a function called calculate_length() that accepts:
1. A string.
2. A list.
3. A dictionary.
Use len() to display the length of each.'''

print("------------ POLYMORPHISM ----------")

print("==== Calculate length ====")

def calculate_len(text,item,data):
    print("String length:",len(text))
    print("List length:",len(item))
    print("Dictionary length:",len(data))
    
string = "Naveen"
list = [2,3,4,5]
dict = {1:"a", 2:"b",3:"c",} 

calculate_len(string,list,dict)   
    
    
'''Problem 2
Suppose a parent class Animal has a method sound(). Two child classes, Dog and Cat, should provide their own versions.

Your task: Create these three classes and call sound() using objects of both child classes.'''    

print("==== Animal Sounds =====")

class Animal:
    def sound(self):
        print("Animal makes a sound")
        
class Dog(Animal):
    def sound(self):
        print("Dog barks!")
        
class Cat(Animal):
    def sound(self):
        print("Cat Meows!") 
        
dog = Dog()
cat = Cat()

dog.sound()
cat.sound()                       
                

'''Problem 3: Polymorphism with multiple classes

Create:
- A parent class Payment with a method pay().
- A child class UPIPayment that overrides pay().
- A child class CardPayment that overrides pay().
Expected behaviour:
- UPI payment → Payment completed using UPI
- Card payment → Payment completed using Card
Your task: Implement the three classes and call pay() using both child objects.'''    

print("==== Payment Gateway ====")            

class Payment:
    def pay(self):
        print("Payment in progress!")

class UPIPayment(Payment):
    def pay(self):
        print("Payment completed using UPI")
        
class CardPayment(Payment):
    def pay(self):
        print("Payment completed using Card") 
        
upi = UPIPayment()
card = CardPayment()
           
upi.pay()
card.pay()                       
    