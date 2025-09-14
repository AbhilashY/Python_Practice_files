# Membership operators = used to test whether a value or variable is found in a sequence
#                         (string, list, tuple, set, or dictionary)
#                       1. in
#                       2. not in

# word = "APPLE"
#
# letter = input("Guess a letter in the secret word: ")

# if letter in word:
#     print(f"There is a {letter}")
# else:
#     print(f"{letter} was not found")

# if letter not in word:
#     print(f"{letter} was not found")
# else:
#     print(f"There is a {letter}")

#list, tuple and sets behave similarly
# students = {"Abhi", "Nani", "lala", "badsha"}
#
# student = input("Enter the name of the student:")

# if student in students:
#     print(f"{student} is a student")
# else:
#     print(f"{student} was not found")

# if student not in students:
#     print(f"{student} was not found")
# else:
#     print(f"{student} is a student")

#dictonary
# grades = {"sandy":"A",
#           "squid":"B",
#           "spongebob":"C",
#           "Patrick":"D"}
# student = input("Enter the name of a student: ")
#
# if student in grades:
#     print(f"{student}'s grade is {grades[student]}")
# else:
#     print(f"{student} was not found")

email = "Brocode@gmail.com"

if "@" in email and "." in email:
    print("Valid EMail")
else:
    print("Invalid Email")

