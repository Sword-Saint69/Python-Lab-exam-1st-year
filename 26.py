###Input two lists from the user. Merge the lists into a third list such that all even numbers occur first in the merged list,
#  followed by odd numbers. Both even numbers and odd numbers 
# should be in sorted order.

l1 = []
l2 = []

n1 = int(input("Enter the size of l1:"))
for i in range(n1):
    l1.append(int(input()))

print (l1)

n2 = int(input("Enter the size of l2:"))
for i in range(n2):
    l2.append(int(input()))

print (l2)


even = []
odd = []

for i in l1+l2:
    if i % 2 ==0:
        even.append(i)
    else:
        odd.append(i)

even.sort()
odd.sort()

merged = even+odd
print("Merged:",merged)

