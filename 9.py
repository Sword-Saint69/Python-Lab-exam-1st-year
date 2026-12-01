##Find the large digit in a two-digit number 

num = int(input("Enter a number:"))

tens = abs(num)//10
ones = abs(num)%10

if tens > ones:
    print(f"{tens} is greater than {ones}")
else:
    print(f"{ones} is greater than {tens}")

