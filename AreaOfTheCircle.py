#Area of the circle is pi * r sqaure
import math

radius = float(input("enter the radius of the circle"))

#area= math.pi * radius * radius
area= math.pi * pow(radius,2)


print(f"area of the circle is {round(area,2)}")