total_sec = int(input("enter the number of seconds:"))

hours = total_sec//3600
remaining = total_sec%3600
minutes = remaining//60
seconds = remaining%60
print (f"{hours}:{minutes}:{seconds}")


