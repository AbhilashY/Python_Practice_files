import string

def count_vowels(word):
    vowels = "aeiou"
    count = 0
    for char in word:
        if char in vowels:
            count +=1
    return count

def returnwordswithatleasttwovowels(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    found_word = {}

    for word in words:
        if word in found_word:
            found_word[word] += 1
        else:
            found_word[word] = 1

    result = []
    for word, count in found_word.items():
        if count > 1 and count_vowels(word) >= 2:
            result.append(word)

    return result
input = "Ideas are easy. Execution is everything. Ideas become results through execution."
print(count_vowels(input))
print(returnwordswithatleasttwovowels(input))
