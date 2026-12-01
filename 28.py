sticks = 16
player = 1

while sticks > 0:
    print("sticks left",sticks)
    pick = int(input(f"player {player},picks 1,2,3 sticks:"))

    if pick < 1 or pick > 3 or pick > sticks:
        print("Invalid")

        continue
    sticks = sticks - pick

    if sticks == 0:
        print(f"player {player} took the last stick")
        break

    if player == 1:
        player = 2
    else:
        player = 1
