def return_odd_num(numbers):
    output = []
    for num in numbers:
        if num %2 != 0:
            output.append(num)
    return output

input = [1,2,3,4,5,6,7,8,9]
output = return_odd_num(input)

print(f"The odd numbers from the list are: {output}")


