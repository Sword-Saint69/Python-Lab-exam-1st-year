##find the sum of odd number in a set of n numbers

n = int(input("Enter the count of numbers"))

sum = 0

for i in range(n):
    num = int(input("Enter number:"))
    if num % 2 != 0:
        sum = sum + num
print(sum)