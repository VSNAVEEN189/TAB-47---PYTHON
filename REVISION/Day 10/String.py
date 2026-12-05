'''Problem 1: Count Characters 

Take a word as input.
Use len() to count its characters.
Display the result.
'''

word = input("Enter a word - ")

count = len(word)
print(f"The number of characters in '{word}': {count}")


'''Problem 2: Count Vowels in a String

Write a Python program that:
1. Asks the user to enter a word.
2. Counts how many vowels (a, e, i, o, u) are present.
3. Prints the total number of vowels.''' 

word = input("Enter a word - ")

count = 0 

for char in word:
 if char in 'aeiou':    
    count += 1
    
print(count)    

    
'''Problem 3: Count Consonants

Write a program that:
1. Takes a word as input.
2. Counts the consonants.
3. Prints the total consonant count.'''    

word = input("Enter a word - ")

count = 0

for char in word:
    if char.isalpha() and char not in 'aeiou':
        count += 1

print(count) 


'''Problem 4: Count Uppercase and Lowercase Letters
Write a Python program that:
1. Takes a string as input.
2. Counts the uppercase letters.
3. Counts the lowercase letters.
4. Prints both counts.
'''

string = input("Enter a string - ")

uppercase_count = 0
lowercase_count = 0

for char in string:
    if char.isupper():
        uppercase_count +=1 
    elif char.islower():
        lowercase_count +=1
     
print("Uppercase letters: ",uppercase_count)
print("lowercase letters: ",lowercase_count)            


'''Problem 5: Count Words in a Sentence
Write a program that counts the total number of words in a sentence.'''

text = input("Enter a sentence - ")

words = text.split()
count = len(words)

print(count)


'''Problem 6: Count a Specific Character

Write a program that:
- Accepts a string.
- Accepts one character from the user.
- Counts how many times that character appears in the string.'''

text = input("Enter a string: ")
char = input("Enter a character: ")

count = text.count(char)

print(count)


'''Problem 7: Check whether a string is a palindrome?'''

text = input("Enter a string: ")

reversed_text = text[::-1]

if text == reversed_text:
    print("Palindrome")
else:
    print("Not a palindrome")


'''Problem 8 – Remove Spaces from a String
Write a program that accepts a sentence and removes all spaces from it'''

text = input("Enter a text - ")

clean = text.replace(" ", "")

print(clean)


'''Problem 9 – Convert a String to Uppercase
Write a program that accepts a string and converts all lowercase letters into uppercase.'''


string = input("Enter a string - ")

upper = string.upper()

print(upper)


'''Problem 10 – Convert a String to Lowercase

Write a program that:
1. Accepts a string.
2. Converts all uppercase letters to lowercase.
3. Prints the result.'''

string = input("Enter a string - ")

lower = string.lower()

print(lower)