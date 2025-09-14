def CountEvenNumberFromSentence(text):
    count = 0
    words = text.split()

    for word in words:
        if len(word) % 2 == 0:
            count += 1
            print(f"The even words in a sentence is: {word}")
    return count

input = "I am a super Hero"
print(f"And the count of even numbers in a sentence is: {CountEvenNumberFromSentence(input)}")