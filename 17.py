#check wheather a number is perfect number or not

num = int(input("Enter a number:"))

total = 0

for i in range(1,num+1):
    if num % i == 0:
        total = total + i

if total ==  num:
    print("perfect number")
else:
    print("not a perfect number")
