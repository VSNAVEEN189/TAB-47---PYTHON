'''Problem 1
Build the same concept independently.

Requirements:
1. Create a Printer class with a work() method that prints "Printer is printing".
2. Create a Scanner class with a work() method that prints "Scanner is scanning".
3. Create a function called operate_device(device).
4. Call device.work() inside the function.
5. Create objects of both classes and pass them to the function.'''

class Printer:
    def work(self):
        print("Printer is printing")
        
class Scanner:
    def work(self):
        print("Scanner is scanning")
        
def operate_device(device):
    device.work()
    
printing = Printer()
scanning = Scanner()

operate_device(printing)                    
operate_device(scanning)