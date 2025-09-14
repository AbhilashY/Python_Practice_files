import string
def longestuniqueword(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    find_unique_word = set()
    longest_word = ""
    max_length = 0

    for word in words:
        if len(set(word)) == len(word):
            if len(word) > max_length:
                max_length = len(word)
                longest_word = word
    return longest_word

input = "Look at the amazing world of Python programming"
print(longestuniqueword(input))