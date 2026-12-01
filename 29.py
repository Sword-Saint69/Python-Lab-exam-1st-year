a = float(input("Enter first side:"))
b = float(input("Enter second side:"))
c = float(input("Enter third side:"))

def is_right_triangle(a,b,c):
    if (a*a + b*b == c*c) or (b*b + c*c == a*a) or (a*a + c*c == b*b ):
        return True
    else:
        return False

if is_right_triangle(a,b,c):
    print("it is a right triangle")
else:
    print("it is not a right triangle")