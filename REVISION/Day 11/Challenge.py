'''Problem 1 : Find the Most Frequent Character

Write a program that:
1. Accepts a string from the user.
2. Finds which character appears the most times.
3. Prints that character and its frequency.'''

print("====== Frequent-Character =====")

text = "programming"

max_count = 0
max_char = ""

for char in text:
    count = text.count(char)
    if count > max_count:
        max_count = count
        max_char =  char  
        
print(max_count)
print(max_char)        


'''Problem 2 :Remove Duplicate Characters

Write a program that removes repeated characters from a string while preserving the original order.'''

print("===== Remove Duplicate =====")

text = input("Enter a string - ")
result = ""

for char in text:
    if char not in result:
        result = result + char
        
print(result)        

'''Problem 3: Check Anagrams

Accept two strings.
Check whether they are anagrams.
Print the result
'''

print("===== Check Anagrams =====")

str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

clean_str1 = str1.replace(" ", "").lower()
clean_str2 = str2.replace(" ", "").lower()

if sorted(clean_str1) == sorted(clean_str2):
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")