def count_vowels(input):
    # Step 1: initialize a counter
    count = 0

    # Step 2: define vowels
    vowels = "aeiouAEIOU"

    # Step 3: loop through each character in the input string
    for ch in input:
        # Step 4: check if character is a vowel
        if ch in vowels:
            # Step 5: increment the counter
            count += 1

    # Step 6: return the final count
    return count

# Try running it:
input = "hello hoW Are you"
print(count_vowels(input))  # Expected: 7
