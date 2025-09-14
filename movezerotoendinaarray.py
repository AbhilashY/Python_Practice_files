def movezerostoend(nums):
    initial_pos = 0  # Correct spelling here too

    # Step 1: Move non-zero numbers forward
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[initial_pos] = nums[i]
            initial_pos += 1

    # Step 2: Fill the remaining positions with zeros
    while initial_pos < len(nums):
        nums[initial_pos] = 0
        initial_pos += 1

    return nums

nums = [0, 2,0,3, 0, 9, 6,0,0]
print(movezerostoend(nums))
