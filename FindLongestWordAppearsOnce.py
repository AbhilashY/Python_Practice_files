import string

def longeswordappearsonce(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
            print(f"word_count is: {word_count}")
        else:
            word_count[word] = 1

    longest_word = ""
    for word in word_count:
        if word_count[word] == 1 and len(word) > len(longest_word):
            longest_word  = word
    return longest_word

input = "This is a test. This test is only a trial."
print(longeswordappearsonce(input))