bmi = float(input("Enter BMI: "))

if bmi < 18.5:
    age = 75
elif bmi < 25:
    age = 82
elif bmi < 30:
    age = 78
else:
    age = 79

print("Expected age:", age)