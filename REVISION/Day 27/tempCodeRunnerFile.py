class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.__balance = balance
        
    def display_balance(self):
        print("Account holder: ",self.account_holder)
        print("Balance",self.__balance)    
        
    account1 = BankAccount("Naveen",50000)
    
    account1.display_balance()    