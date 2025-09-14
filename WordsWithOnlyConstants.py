def consonants_in_words(text):
    count = 0
    vowels = "aeiouAEIOU"
    words = text.split()

    for word in words:
        has_vowel = False
        print(f"Checking word: {word}")
        for char in word:
            print(f"  Checking char: {char}")
            if char in vowels:
                print(f"   Found vowel: {char}")
                has_vowel = True
                break
        if not has_vowel:
            count += 1
            print(f"  Word '{word}' has no vowels → count increased to {count}")
        else:
            print(f"  Word '{word}' has vowel(s), not counted")

    return count

input_text = "Ma gym sky try cry"
print("Total words without vowels:", consonants_in_words(input_text))
