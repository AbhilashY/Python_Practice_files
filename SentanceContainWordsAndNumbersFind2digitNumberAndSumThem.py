def SumOfTwoDigitInSentance(text):
    count = 0
    temp = ""
    words = text.split()

    for ch in text:
        if ch.isdigit():
            temp += ch
            print(f"char is {temp}")
        else:
            if len(temp) == 3:
                count += int(temp)
                print(f"Count is {count}")
            temp = ""
    if len(temp) == 3:
        count += int(temp)
        print(f"Count2 is {count}")
    return count

input = "I have 55 apples, 202 bananas, 20 and 20 mangoes in 28"
print(SumOfTwoDigitInSentance(input))
