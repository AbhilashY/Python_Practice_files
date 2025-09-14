import string
from typing import final

def palindrome(text):
    # Remove all punctuation
    clean_text = text.translate(str.maketrans('', '', string.punctuation))
    final_text = clean_text.lower()
    final_text = final_text.replace(" ","")

    if final_text == final_text[::-1]:
        print(f"final_text is {final_text}")
        return print(f"It's a palindrome")
    else:
        print(f"final test in else bloc is: {final_text}")
        return print(f"It's not a palindrome")

input = "A man, a plan, a canal, Panama"
palindrome(input)
