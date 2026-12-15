print("===== Bank system =====")
balance = 5000

def withdraw(amount):
    global balance
    
    if amount <= balance:
        balance -= amount
    else:
        print("Insufficent balance") 
    
    return balance

print("Updated balance:",withdraw(2000))    
print("Updated balance:",withdraw(6000))     