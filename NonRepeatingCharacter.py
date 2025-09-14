def nonrepeatingchar(text):
    char_count = {}

    for char in text:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    for char in text:
        if char_count[char] == 1:
            print(f"Non Repeating char is: {char}")

input = "aabbbccedff"
nonrepeatingchar(input)
