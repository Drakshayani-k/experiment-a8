#24331A05D4
#BMI calculator
w=float(input("Enter the weight:"))
h=float(input("Enter the height:"))
BMI=w/h**2
if  BMI<=15:
    print("Under weight")
elif BMI<=25:
    print("Normal weight")
else:
    print("Obese")