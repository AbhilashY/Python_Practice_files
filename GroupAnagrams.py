def findgroupanagram(text):
    find_group_words = {}
    words = text.split()

    for word in words:
        key = "".join(sorted(word))
        if key in find_group_words:
            find_group_words[key].append(word)
        else:
            find_group_words[key] = [word]

    return list(find_group_words.values())

input = "eat tea tan ate nat bat ant"
print(findgroupanagram(input))