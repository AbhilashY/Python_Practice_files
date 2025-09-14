# def sumatarget(list):
#     target = 6
#
#     for i in range(len(list)):
#         for j in range(i+1, len(list)):
#             if list[i] + list[j] == target:
#                 print(f"{list[i]} + {list[j]}")
#
# input_list = [2, 4, 3, 5, 7, -1, 0]
# sumatarget(input_list)

def sumatarget(list,target):
    result = []
    seen_pairs = set()

    for i in range(len(list)):
        for j in range(i+1, len(list)):
            if list[i] + list[j] == target:
                pair = tuple(sorted((list[i], list[j])))
                if pair not in seen_pairs:
                 result.append(pair)
                 seen_pairs.add(pair)
    return result

input_list = [2, 4,5, 3, 5, 7, -1, 0]
target = int(input("Enter the target value:"))
print(sumatarget(input_list, target))