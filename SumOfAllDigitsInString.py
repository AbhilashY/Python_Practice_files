def SumOfAllDigitsInAString(text):
    count = 0
    words = text.split()

    for word in words:
        if word.isdigit():
            count += 1
            print(f"Count is: {count}")
    return count

input= "My House number is 429 and zip is 78641"
print(SumOfAllDigitsInAString(input))