def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for char in word:
        if char in vowels:
            count += 1
    return count

def word_with_vowels_in_a_sentence(text):
    max_count = 0
    most_vowel_word = ""
    words = text.split()

    for word in words:
        vowel_count = count_vowels(word)
        if vowel_count > max_count:
            max_count = vowel_count
            most_vowel_word = word
    return max_count, most_vowel_word

input = "This is a beautiful day to explore code"
count, word = word_with_vowels_in_a_sentence(input)
print(f"Vowel count: {count}")
print(f"Word with most vowels: {word}")
