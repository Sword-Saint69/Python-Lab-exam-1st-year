#generate the number between 100 and 200 which are divisible by 3 and not by 4

for i in range(100,201):
    if i % 3 == 0 and i % 4 != 0:
        print(i)

