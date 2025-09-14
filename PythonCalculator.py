#Python Calculator

operator = input("enter a operator (+ - * /): ")

num1 = float(input("Enter a number1:"))
num2 = float(input("Enter a number2:"))

if operator == "+":
    result = num1 + num2
    print(result)
elif operator == "-":
    result = num1 - num2
    print(result)
elif operator == "*":
    result = num1 * num2
    print(result)
elif operator == "/":
    result = num1 / num2
    print(result)
else:
    print(f"{operator} is invalid use only + - * /")