ch = input("Enter a single charecter")

if len(ch) != 1:
    print("please enter only one charecter")
elif ch.isalpha():
    if ch.lower() in 'aeiou':
        print ("vowel")
    else:
        print("consonents")
elif ch.isdigit():
    print("digit")
else:
    print("special charecter")