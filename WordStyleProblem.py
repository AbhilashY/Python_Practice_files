import string

def count_vowels(word):
    vowels = "aeiou"
    return sum(1 for char in word if char in vowels)

def wordstyleproblem(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation)).lower()
    words = clean_text.split()
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    result = []
    for word in word_count:
        if word_count[word] == 1 and len(word) > 4 and count_vowels(word) >= 2:
            result.append(word)
    return result


text = "This is an experimental test. another test, again! Testing code with purpose and clarity."
print(wordstyleproblem(text))




