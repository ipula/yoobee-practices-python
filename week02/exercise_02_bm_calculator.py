# user commandline inputs for weight and height

height = float(input("Enter your height in meters : "))
weight = float(input("Enter your weight in kg : "))

#calculate BMI value

bmi = weight/height**2
print(f"your BMi value is : {bmi:.2f}")

if bmi < 18.5:
    print("Underweight")
elif bmi >= 18.5 and bmi <= 24.9 :
    print("Normal Weight")
elif bmi >= 25 and bmi <= 29.9 :
    print("Overweight")
else :
    print("Obese")
