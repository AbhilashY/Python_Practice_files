#Python Weight Converter

weight = float(input("Enter your weight: "))
unit = input("enter the unit(kg/lb) :")

if unit == "kg":
    weight = weight * 2.205
    unit = "lbs"
    print(f"your weight is: {round(weight,1)} {unit}")

elif unit == "lb":
    weight = weight / 2.205
    unit = "kgs"
    print(f"your weight is: {round(weight,1)} {unit}")

else:
    print(f"{unit} is not valid")