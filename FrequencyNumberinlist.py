def frequencyNumberInList(list):
    num_count = {}
    max_count = 0
    most_frequent = None

    for num in list:
        if num in num_count:
            num_count[num] += 1
            print(f"num_count[num] is: {num_count[num]}")
        else:
            num_count[num] = 1
            print(f"num_count[num] in else block is: {num_count[num]}")
    for num in num_count:
        if num_count[num] > max_count:
            max_count = num_count[num]
            most_frequent = num
            print(f"num_count[num] in second for loop is: {num_count[num]}")
            print(f"num in second for loop is: {num}")
    print(f"Most frequent number is :{most_frequent}")
    print(f"It appears: {max_count} times")

input_list = [1,3,2,1,4,1,3,3,3]
frequencyNumberInList(input_list)

