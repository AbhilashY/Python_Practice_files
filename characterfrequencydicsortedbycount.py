def characterfrequencydicsortedbycount(word):
    count_char = {}

    for char in word:
        if char in count_char:
            count_char[char] += 1
        else:
            count_char[char] = 1

    sorted_dict = dict(sorted(count_char.items(), key=lambda x: x[1], reverse=True))
    return sorted_dict

input = "programming"
print(characterfrequencydicsortedbycount(input))