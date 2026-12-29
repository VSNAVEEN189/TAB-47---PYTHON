'''Problem 2: Your coding exercise
Let's build a simple notification system using abstraction.

Requirements:
1. Import ABC and abstractmethod from the abc module.
2. Create an abstract class called Notification.
3. Declare an abstract method called send().
4. Create two child classes:
   - EmailNotification
   - SMSNotification
5. Implement send() differently in each class.'''

print("------- Abstraction class -------")

from abc import ABC, abstractmethod

class Notifications(ABC):
    @abstractmethod
    def send(self):
        pass
    
class EmailNotification(Notifications):
    def send(self):
        print("Email sent successfully!")
        
class SMSNotification(Notifications):
    def send(self):
        print("SMS sent successfully!") 
        
mail = EmailNotification()
message = SMSNotification()

mail.send()
message.send()                   