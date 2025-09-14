import string
def frequencyofWords(text):
    count = 1
    # Remove all punctuation
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
            print(f"word_count[word] in if block is: {word_count[word]}")
        else:
            word_count[word] = 1
            print(f"word_count[word] in else block is: {word_count[word]}")
    return word_count

text = "This is a test. This test is simple."
print(frequencyofWords(text))

