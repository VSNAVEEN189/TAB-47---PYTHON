'''Problem 1 — Bank Balance Update
Create a global variable:
balance = 5000

Write a function called deposit() that:
1. Uses the global keyword.
2. Adds 2000 to the existing balance.
3. Prints the updated balance.'''

# print("===== Balance update =====")
# balance = 5000

# def deposit():
#     global balance
#     balance = balance + 2000

# deposit()

# print("Updated balance",balance)


'''Problem 2: Bank Withdrawal
Let's extend the same program.

Starting balance: ₹7,000
Create a function called withdraw(amount) that:
1. Uses the global keyword.
2. Subtracts the withdrawal amount from the balance.
3. Prints the updated balance.'''

# print("===== Withdrawal =====")
# balance = 7000

# def withdraw(amount):
#     global balance
    
#     balance -= amount
#     print("Updated balance:",balance)

# withdraw(2500)    


'''Problem 3 — Deposit and Withdrawal System
Now combine both operations.
Starting balance: ₹10,000

Create two functions:
1. deposit(amount) — adds the amount to the global balance.
2. withdraw(amount) — subtracts the amount from the global balance.
Perform these operations in order:
- Deposit ₹2,000.
- Withdraw ₹3,000.
- Print the final balance.'''

# print("===== Deposit and withdrawal system =====")
# balance = 10000

# def deposit(amount):
#     global balance
#     balance += amount
#     return balance

# def withdraw(amount):
#     global balance
#     balance -= amount
#     return balance    

# balance_after_deposit = deposit(2000)   
# balance_after_withdraw = withdraw(3000)  

# print("After Deposit: ₹",balance_after_deposit)
# print("After withdrawal: ₹",balance_after_withdraw)
# print("Final Balance: ₹",balance)   


'''Problem 4: Add a Withdrawal Condition
Let's make the bank system safer.

Starting balance: ₹5,000.

Create a function:
def withdraw(amount):

- Use global balance.
- If the withdrawal amount is less than or equal to the balance, subtract it.
- Otherwise, print "Insufficient Balance".
- Return the updated balance.

Test these two cases separately:
1. withdraw(2000) → balance becomes ₹3,000.
2. withdraw(6000) → print Insufficient Balance.'''

# print("===== Bank system =====")
# balance = 5000

# def withdraw(amount):
#     global balance
    
#     if amount <= balance:
#         balance -= amount
#     else:
#         print("Insufficent balance") 
    
#     return balance

# print("Updated balance:",withdraw(2000))    
# print("Updated balance:",withdraw(6000))           


'''Problem 5: Mini ATM System
Now combine everything you've learned.

Starting balance: ₹10,000.

Create three functions:
1. deposit(amount) — add money and return the updated balance.
2. withdraw(amount) — subtract money only if sufficient balance exists; otherwise print an error.
3. check_balance() — display the current balance.
Perform these operations:
- Deposit ₹2,000.
- Withdraw ₹3,000.
- Check balance.
- Attempt to withdraw ₹15,000.
- Check balance again.
Expected final balance: ₹9,000.'''


balance = 10000

def deposit(amount):
  global balance

  if amount > 0:
    balance += amount
  else:
    print("Invalid amount")

  return balance

def withdraw(amount):
  global balance

  if amount > 0:
    if amount <= balance:
      balance -= amount
    else:
      print("ERROR: Insufficient balance")
  else:
    print("Invalid amount")

  return balance

def check_balance():
  print("Current balance:", balance)


while True:
  print("\n===== Bank Menu =====")
  print("1. Deposit")
  print("2. Withdraw")
  print("3. Check Balance")
  print("4. Exit")

  choice = input("Enter your choice (1-4): ")

  if choice == "1":
    amount = float(input("Enter deposit amount: ₹"))
    deposit(amount)
  elif choice == "2":
    amount = float(input("Enter withdrawal amount: ₹"))
    withdraw(amount)
  elif choice == "3":
    check_balance()
  elif choice == "4":
    print("Thank you for banking with us!")
    break
  else:
    print("Invalid choice. Please enter 1, 2, 3, or 4.")