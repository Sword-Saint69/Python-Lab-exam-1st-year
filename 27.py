###Write a Python program to read your name in variable name and create a string ”Good morning” in variable greet.
#  Concatenate the strings name and greet and print it. 
# Replace the morning in the concatenated string with evening. 
# Extract the string good evening.

name = input("Enter your name")
greet = "good morning"

result = greet+" "+name
print(result)

result1 = result.replace("morning","evening")
print("replaced:",result1)

extract = result[0:12]
print(extract)