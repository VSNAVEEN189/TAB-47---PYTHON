'''Problem 7: Find the Largest Number. You chose to store the first number as the current largest.'''

largest = int(input("Enter the first number: "))

# Use a large range and break when the user types 'done'
for _ in range(5):
    user_input = input("Enter next number (or 'done' to finish): ")
    
    if user_input.lower() == "done":
        break
        
    num = int(user_input)
    if num > largest:
        largest = num

print("Largest number:", largest)


'''Problem 8 : Print numbers using a while loop
Write a Python program that:
1. Starts counting from 1.
2. Uses a while loop.
3. Prints numbers from 1 to 10.
4. Stops after printing 10.
'''

num = 1

while num <= 10:
    print(num)
    num += 1
    
'''Problem 9: Sum of Numbers Using a while Loop
Write a program that calculates the sum of numbers from 1 to 10 using a while loop.'''    

num = 1
total = 0

while num <= 10:
    total += num
    num += 1

print("Sum of numbers from 1 to 10:", total)


'''Problem 10: Number Guessing Game
Write a program that:
1. Stores a secret number (7) in a variable.
2. Asks the user to guess the number.
3. Uses a while loop to keep asking until the correct number is entered.
4. Prints "Congratulations! You guessed it correctly." when the user guesses correctly.'''

secret_number = 7
guess = int(input("Guess the secret number: "))

while guess != secret_number:
    guess = int(input("Wrong guess! Try again: "))

print("Congratulations! You guessed it correctly.")


'''Problem 11: Password Validation
Write a program that:
1. Stores a correct password in a variable: "python123".
2. Asks the user to enter a password.
3. Keeps asking until the correct password is entered.
4. Prints "Access Granted!" when the password is correct.'''

correct_password = "python123"
password = input("Enter the password: ")

while password != correct_password:
    password = input("Incorrect password! Try again: ")

print("Access Granted!")
