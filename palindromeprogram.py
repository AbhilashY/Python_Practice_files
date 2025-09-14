import string
def palindrome(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    palindrome_word = []

    for word in words:
            if word == word[::-1]:
                palindrome_word.append(word)
    word_length = 0
    longest_word = ""
    for word in palindrome_word:
        if len(word) > len(longest_word):
            longest_word = word
    return longest_word

input = "Anna went to see civic life in noon time, wow and madam were there!"
print(palindrome(input))
