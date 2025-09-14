def LongestWordInSentence(text):
    words = text.split()
    maxlength = 0

    for word in words:
        if len(word) > maxlength:
            maxlength = len(word)
            print(f"{word} length is {maxlength}")
    return maxlength

input = "I love Solving coding problems"
print(f"Max Length in a sentance is: {LongestWordInSentence(input)}")