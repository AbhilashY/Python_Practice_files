# def seconflargestnumberinarray(num):
#     first_largest_num = num[0]
#     second_largest_num = num[1]
#     for n in num:
#         if n > first_largest_num:
#             second_largest_num = first_largest_num
#             first_largest_num = n
#             print(f"n is {n}, second_largest is:{second_largest_num} and first_largest is:{first_largest_num}")
#         elif n > second_largest_num and n != first_largest_num:
#             second_largest_num = n
#             print(f"n in elsif block is {n} second_largest in else block is {second_largest_num}")
#
#     return second_largest_num
#
# num = [60, 45, 2, 99, 5, 76]
# print(seconflargestnumberinarray(num))
#
#
#
#
# def thirdlargestnumberinarray(num):
#     first_largest_num = num[0]
#     second_largest_num = num[1]
#     third_largest_num = num[2]
#     for n in num:
#         if n > first_largest_num:
#             third_largest_num = second_largest_num
#             second_largest_num = first_largest_num
#             first_largest_num = n
#         elif n > second_largest_num and n != first_largest_num and n != second_largest_num:
#             third_largest_num = second_largest_num
#             second_largest_num = n
#         elif n > third_largest_num and n != first_largest_num and n != second_largest_num:
#             third_largest_num = n
#
#     return third_largest_num
#
# num = [60, 45, 2, 99, 5, 76]
# print(f"Third Largest Number is: {thirdlargestnumberinarray(num)}")

# def smallestnumberinarray(num):
#     current_min = num[0]
#
#     for n in num:
#         if n < current_min:
#             current_min = n
#             print(current_min)
#     return current_min
#
# num = [60, 45, 2, 99, 5, 76, 1]
# print(f"Smallest Number is: {smallestnumberinarray(num)}")

# def secondsmallestnumberinarray(num):
#     first_smallest_num = num[0]
#     second_smallest_num = num[1]
#     for n in num:
#         if n < first_smallest_num:
#             second_smallest_num = first_smallest_num
#             first_smallest_num = n
#             print(f"n is {n}, second_largest is:{second_smallest_num} and first_largest is:{first_smallest_num}")
#         elif n < second_smallest_num and n != first_smallest_num:
#             second_smallest_num = n
#             print(f"n in elsif block is {n} second_largest in else block is {second_smallest_num}")
#
#     return second_smallest_num
#
# num = [8, 3, 1, 10, 6, 2]
# print(secondsmallestnumberinarray(num))

def thirdsmallestnumberinarray(num):
    first_smallest_num = num[0]
    second_smallest_num = num[1]
    third_smallest_num = num[2]
    for n in num:
        if n < first_smallest_num:
            third_smallest_num = second_smallest_num
            second_smallest_num = first_smallest_num
            first_smallest_num = n
        elif n < second_smallest_num and n != first_smallest_num and n != second_smallest_num:
            third_largest_num = second_smallest_num
            second_largest_num = n
        elif n < third_smallest_num and n != first_smallest_num and n != second_smallest_num:
            third_smallest_num = n

    return third_smallest_num

num = [8, 3, 1, 10, 6, 2]
print(f"Third smallest Number is: {thirdsmallestnumberinarray(num)}")





