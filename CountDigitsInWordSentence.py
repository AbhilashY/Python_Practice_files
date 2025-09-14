def countdigitwordinasentance(text):
    count = 0
    words = text.split()

    for word in words:
        for char in word:
            if char.isdigit():
                count += 1
    return count

input = "My pin is 1234 and my old one was 5678abc"
print(countdigitwordinasentance(input))
