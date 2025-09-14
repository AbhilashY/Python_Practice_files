def findmostfrequentnumberinarray(nums):
    count_dict = {}

    for num in nums:
        if num in count_dict:
            count_dict[num] += 1
        else:
            count_dict[num] = 1

    max_count = 0
    most_frequent_num = None
    for num, count in count_dict.items():
        if count > max_count:
            max_count = count
            most_frequent_num = num
    return most_frequent_num

nums = [2, 4, 2, 5, 2, 3, 5, 5, 5, 4]
print(findmostfrequentnumberinarray(nums))