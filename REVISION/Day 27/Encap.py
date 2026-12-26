'''Problem 1
Create a BankAccount class.

Requirements:
1. Create a constructor accepting account_holder and balance.
2. Store account_holder as a public variable.
3. Store balance as a private-style variable using __balance.
4. Create a method called display_balance().
5. Display the account holder's name and balance.'''

# Create class
class BankAccount:
    # Create constructor
    def __init__(self,account_holder,balance):
        # Instance variable
        self.account_holder = account_holder
        self.__balance = balance
        # Display balance 
    def display_balance(self):
        print("Account holder:",self.account_holder)
        print("Balance:",self.__balance)    
        # Amount Deposited
    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Amount not deposited")
        # Amount withdrawn   
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print("Amount withdrawn successfully")


account1 = BankAccount("Naveen",50000)
account1.deposit(2000)
account1.deposit(0)   
account1.deposit(-500)
account1.withdraw(5000)
account1.withdraw(0)
account1.withdraw(60000)
account1.withdraw(-500)
account1.display_balance()    