def maxnuminarray(num):
    current_max = num[0]
    for n in num:
        if n > current_max:
            current_max = n
    return current_max

num = [12, 45, 2, 99, 5, 76]
print(maxnuminarray(num))




