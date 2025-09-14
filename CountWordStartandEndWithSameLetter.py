def start_end(sentence):
    count = 0
    sentence = sentence.split()

    for word in sentence:
        if word[0].lower() == word[-1].lower():
            count += 1
    return count

sentence = "Wow madam went to school and came back"
print(start_end(sentence))