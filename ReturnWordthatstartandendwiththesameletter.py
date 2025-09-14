import string
def returnwordstartandendwithsameletter(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()
    found_word = []

    for word in words:
            if word[1] == word[-1]:
                found_word.append(word)
    return found_word

input = "Anna went to see civic life in noon time."
print(returnwordstartandendwithsameletter(input))
