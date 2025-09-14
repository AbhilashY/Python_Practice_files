#While Loop = execute some code WHILE some condition remains true

# name = input("enter your name:")
#
# while name == "":
#     print("You didn't enter your name, Please enter some name")
#     name = input("enter your name:")
# print(f"Your name is {name}")

# age = int(input("Enter your age:"))
#
# while age < 0 or age >10:
#     print("your age is wrong enter a valid one:")
#     age = int(input("Enter your age:"))
#
# print(f"your age is {age}")

# food = input("Enter a food you like(q to quit):")
#
# while not food == "q":
#     print (f"you entered {food} please enter another one if not press q to quit")
#     food = input("Enter a food you like(q to quit")
# print("bye")
num = int(input("enter a number between 1 and 10:"))

while num < 0 or num > 10 :
    print(f"{num} is not valid")
    num = int(input("enter a number between 1 and 10:"))

print(f"your{num} is between 0 and 10")