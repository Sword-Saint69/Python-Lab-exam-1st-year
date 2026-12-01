##Determine the nature of the solution of the quadratic equation

a = float(input("Enter first number:"))
b = float(input("Enter second number:"))
c = float(input("Enter third number:"))

d = (b ** 2)-(4*a*c)

if d > 0 :
    print("Real roots")
elif d == 0:
    print("Real and equal roots")
else:
    print("complex or imaginary")