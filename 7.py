##Check whether a number is completely divisible by another number 

num = int(input("Enter  number:"))
div = int(input("Enter the divisor number:"))

if div == 0:
    print("error")
elif num % div == 0:
    print(f"{num} is completely divisible by the {div}")
else:
    print(f"{num} is not completely divisible by the {div}")


