# def returnallpairsthatsumtotarget(nums):
#     target = 7
#     result = []
#
#     n = len(nums)
#     for i in range(n):
#         for j in range(i + 1, n):
#             if nums[i] + nums[j] == target:
#                 result.append((nums[i], nums[j]))
#     return result
#
#
# nums = [2, 4, 3, 5, 7, 8, -1]
# print(returnallpairsthatsumtotarget(nums))

def returnallpairsthatsumtotarget(nums, target=7):
    seen = set()
    result = []

    for num in nums:
        complement = target - num
        if complement in seen:
            result.append((complement, num))
        seen.add(num)

    return result

nums = [2, 4, 3, 5, 7, 8, -1]
print(returnallpairsthatsumtotarget(nums))
