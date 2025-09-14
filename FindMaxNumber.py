def MaxNum(numbers):
    if not numbers:
        return "List is empty"

    max_num = numbers[0]
    for num in numbers[1:]:
        if num > max_num:
            max_num = num

    return max_num

input = []
print(f"Max number is: {MaxNum(input)}")