import string

def mostrepeatedwordwithvowel(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    vowels = "aeiou"
    most_repeated = ""
    max_count = 0

    for word, count in word_count.items():
        if word_count[word] > max_count and any(char in vowels for char in word):
            most_repeated = word
            max_count = count
    return most_repeated, max_count

input = "Code every day and make every line count. Every word matters!"
print(mostrepeatedwordwithvowel(input))
