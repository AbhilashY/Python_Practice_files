def wordswhereallcharactersareunique(text):
    words = text.split()
    result = []

    for word in words:
        if len(set(word)) == len(word):
            print(f"len of set of word is: {len(set(word))} and set of word is: {set(word)}")
            result.append(word)
    return result

input = "apple banana kiwi mango peach"
print(wordswhereallcharactersareunique(input))

