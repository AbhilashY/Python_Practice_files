def FindMostCommonDigitInAString(text):
    count = 0
    words = text.split()
    digit_count = {}

    for word in words:
        for char in word:
            if char.isdigit():
                if char in digit_count:
                    digit_count[char] += 1
                else:
                    digit_count[char] = 1
    max_count = 0
    most_common_digit = ""

    for digit, count in digit_count.items():
        if count > max_count:
            max_count = count
            most_common_digit = digit
    return max_count, most_common_digit

input = "My pin is 112233 and code is 44444411"
print(FindMostCommonDigitInAString(input))