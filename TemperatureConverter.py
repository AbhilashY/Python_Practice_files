#temperature converter c to f/ f to c formula is f = (c * 9)/5 + 32, c = (f - 32) * 5/9

temp = float(input("enter the temp: "))
unit = input("enter the unit(F/C): ")

if unit == "F":
    temp = (temp - 32) * 5 / 9
    unit = "C"
    print (f"The current temp in {unit} is {round(temp,1)}{unit}")

elif unit == "C":
    temp = (temp * 9)/5 +32
    unit = "F"
    print (f"The current temp in {unit} is {round(temp,1)}{unit}")

else:
    print(f"{unit} value is wrong enter F or C")