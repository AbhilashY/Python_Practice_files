import string

def count_vowels(word):
    vowels = "aeiou"
    return sum(1 for char in word if char in vowels)

def returnwordswithatleasttwovowels(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    words = final_text.split()

    result = []
    for word in words:
        if count_vowels(word) > 2:
            result.append(word)

    return result, len(result)

# Test
input = "Education is the key to unlocking the golden door of freedom"
print(returnwordswithatleasttwovowels(input))
