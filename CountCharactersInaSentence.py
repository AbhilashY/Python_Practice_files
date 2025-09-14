def countcharatcter(text):
    char_count = {}

    for char in text:
        if char in char_count:
            print(f"char_count is: {char_count}")
            char_count[char] += 1
            print(f"Char_Count of char is: {char_count[char]}")
        else:
            char_count[char] = 1
            print(f"else block char_count of char is: {char_count[char]}")
    return char_count

input = "abhilash"
print(countcharatcter(input))