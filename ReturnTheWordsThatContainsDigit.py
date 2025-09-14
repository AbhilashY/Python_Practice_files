def returnwordsthatcontaindigits(text):
    words = text.split()
    found_word = set()

    for word in words:
        for char in word:
            if char.isdigit():
                found_word.add(word)
                len(found_word)
                break
    sorted_list = sorted(found_word)
    return sorted_list , len(found_word)

input= "My code is 123 and backup is 777abc and final is 1x1 and oh also 123 again"
print(returnwordsthatcontaindigits(input))
