#List Comprehension = A concise way to create lists in Python
#                      Compact and easier to read than traditional loops
#                       [expression for value in iterable if condition]

#Lot to write
# doubles = []
# for x in range(1, 11):
#     doubles.append(x * 2)
#
# print(doubles)

# We will use List comprehension for making above code easy
# doubles = [x * 2 for x in range(0,11)]
# triples = [y * 3 for y in range(1,11)]
# squares = [z * z for z in range(0,11)]
# print(squares)
# print(triples)
# print(doubles)
#creating a list uppercase
# fruits = ["apple","banana","mango","pinapple"]
# fruits = [fruit.upper() for fruit in fruits]
# print(fruits)
#Creating the first letters a upper case from the list for each value
# fruits = ["apple","banana","mango","pinapple"]
# fruits_chars = [fruit[0] for fruit in fruits]
# print(fruits_chars)
#Work with conditions:
# numbers = [1,-2,3,-4,5,-6,-7,8]
# positive_nums = [num for num in numbers if num >= 0]
# negative_nums = [num for num in numbers if num <= 0]
# even_nums = [num for num in numbers if num%2 == 0]
# odd_nums = [num for num in numbers if num%2 == 1]
# print(negative_nums)
# print(positive_nums)
# print(even_nums)
# print(odd_nums)
# list of grades and print above and below the range or percentage
grades = [85, 42, 79, 90, 56, 61, 30]
passing_grades = [grade for grade in grades if grade >= 60]
print(passing_grades)
