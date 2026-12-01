num = int(input("Enter  number:"))

if 100 <= abs(num) <= 999:
    print(f"{num} is a three digit number")
else:
    print(f"{num} is not a three digit number")