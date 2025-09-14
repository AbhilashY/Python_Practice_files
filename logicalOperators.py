# Logical operators = evaluate multiple conditions (or, and, not)
#                    or = at least one condition must be true
#                    and = both conditions must be true
#                    not = inverts the condition (not False, not True)

# temp = 31
# is_raining = False
#
# if temp > 30 or temp < 0 or is_raining:
#     print("Match is cancelled")
# else:
#     print("Match is ON and good to go !")

temp = -2
is_sunny = True

if temp > 0 and is_sunny:
    print(f"The temp is Hot and Sunny")

elif temp < 0 and is_sunny:
    print(f"The temp is cold and Sunny")

elif temp < 0 and not is_sunny:
    print(f"The temp is cold and not sunny !")
else:
    print(f"temp is okay!")