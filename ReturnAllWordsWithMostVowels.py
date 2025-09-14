import string
def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for char in word:
        if char in vowels:
            count += 1
    return count

def returnwordswithmostvowels(text):
    max_count = 0
    top_words = []
    words = text.split()

    for word in words:
        clean_word = word.translate(str.maketrans('', '', string.punctuation))
        vowel_count = count_vowels(clean_word)
        if vowel_count > max_count:
            max_count = vowel_count
            top_words = [clean_word]
        elif vowel_count == max_count:
            top_words.append(clean_word)
    return top_words, max_count

input = "This is a beautiful! amazing day to explore code!"
print(returnwordswithmostvowels(input))

