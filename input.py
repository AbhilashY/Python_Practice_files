#input() = A function that prompts the user to enter data and returns the entered data as string.

name = input("enter your name ?")
age = input("enter your age ?")

age = int(age)

age = age + 1

print(f"you entered your name as {name}")
print("Happy Birthday!")
print(f"your age is {age}")

