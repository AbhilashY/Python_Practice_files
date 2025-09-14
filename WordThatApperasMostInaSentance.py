import string

def Find_Word_and_Its_count(text):
    clean_text = text.translate(str.maketrans('','',string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    find_word = {}
    count = 0

    for word in words:
        if word in find_word:
            find_word[word] += 1
        else:
            find_word[word] = 1

    max_count = 0
    most_common_word = ""

    for word, count in find_word.items():
        if count > max_count:
            max_count = count
            most_common_word = word
    return max_count, most_common_word

input = "This is a test. This test is only a test."
max_count, most_common_word = Find_Word_and_Its_count(input)
print(f"Most_common_word is: {most_common_word}.\n "
      f"It is repeated {max_count} times.")
