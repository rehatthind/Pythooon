weight = float(input("enter your weight in kg:"))
height = float(input("enter your height in metres:"))

bmi= weight/(height**2)

print(f"Your BMI is: {bmi:.2f}")