bmi = float(input("Enter the body mass index BMI: "))

if bmi < 20:
    age = 75
elif bmi < 25:
    age = 82
elif bmi < 30:
    age = 78
else:
    age = 79

print("Expected age:", age)