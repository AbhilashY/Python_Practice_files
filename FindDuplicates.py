def duplicate(input):
    count = 0
    store = {}

    for num in input:
        if num in store:
            store[num] += 1
        else:
            store[num] = 1

    max_count = 0
    result = []
    for num, count in store.items():
        if count > max_count:
            result = [num]
            max_count = count
            most_frequent_num = num
        elif count == max_count:
            result.append(num)
    return result, max_count

input = [1]
print(f"Duplicate from the numbers are: {duplicate(input)}")