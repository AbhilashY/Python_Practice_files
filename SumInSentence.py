def count3(input_string):
    count = 0
    current_number = ""

    for ch in input_string:
        if ch.isdigit():
            current_number += ch
        else:
            if current_number != "":
                count += int(current_number)
                current_number = ""

    if current_number != "":
        count += int(current_number)
    return count

input_text = "I have 35 cats and 8 dogs, and 22 fish"
print(count3(input_text))