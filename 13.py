###
# Write a Python program to read percentage of marks scored by a student in an examination 8. and print the percentage of marks along with the grade obtained using the following conditions 
# (a) percentage ≥ 90 “O(Outstanding)” 
# (b) percentage ≥ 85 and percentage < 90, “A+ (Excellent)” 
# (c) percentage ≥ 80 and percentage < 85, “A (Very Good)” 
# (d) percentage ≥ 70 and percentage < 80, “B+ (Good)” 
# (e) percentage ≥ 60 and percentage < 70, “B (Above Average)” 
# (f) percentage ≥ 50 and percentage < 60, “C (Average)” 
# (g) percentage ≥ 45 and percentage < 50, “P (Pass)” 
# (h) percentage < 45 “F (Fail)” 
###

p = float(input("Enter the percentage:"))

if p >= 90:
    grade = "Outstanding"
elif p >= 85:
    grade = "Very Good"
elif p >= 80:
    grade = "Excellent"
elif p >= 70:
    grade = "Good"
elif p >= 60:
    grade = "pass"
else:
    grade = "fail"

print(f"percentage:{p}")
print(f"grade:{grade}")
