def count3(input_string):
    count = 0
    words = input_string.split()
    vowels = 'aeiou'

    for wo in words:
        if wo[0].lower() in vowels and wo[-1].lower() in vowels:
            count += 1
    return count

input_text = "ahe fox jumps over the lazy dog"
print(count3(input_text))
