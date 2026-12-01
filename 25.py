
lower  = int(input("Enter the lower limit:"))
upper  = int(input("Enter the upper limit:"))

for num in range(lower,upper+1):
    order = len(str(num))
    temp = num
    total = 0
    while temp > 0:
        digit = temp % 10
        total = total+digit ** order
        temp //= 10
    if num == total:
        print(num)