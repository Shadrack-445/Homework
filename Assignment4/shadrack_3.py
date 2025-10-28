grades = "ABCDF"
score = int(input("Enter your exam score:"))
if score >= 90:
    print(grades[0])
elif score >= 80:
    print(grades[1])
elif score >= 70:
    print(grades[2])
elif score >= 60:
    print(grades[3])
else:
    print(grades[4])