###Program to check whether the given number is a valid mobile number or not using functions. Rules: 
# (a) Every number should contain exactly 10 digits. 
# (b) The first digit should be 7 or 8 or 9

def is_valid_number(number):
    if len(number) == 10 and number.isdigit() and number[0] in ['7','8','9']:
        return True
    else:
        return False

mobile  = input("Enter a number")

if is_valid_number(mobile):
    print("valid number")
else:
    print("Invalid number")
    