def evenvowels(input_string):
    count = 0
    input_string = input_string.split()
    vowels = "aeiouAEIOU"

    for word in input_string:
        vowel_count = 0
        for char in word:
            if char in vowels:
                vowel_count += 1
        if vowel_count % 2 == 0:
            count += 1
    return count
        #print(word, "has", vowel_count, "vowels")

input_text = "Hello there mey dear friend"
print(evenvowels(input_text))