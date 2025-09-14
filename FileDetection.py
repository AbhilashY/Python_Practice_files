# Python File Detection
import os

# file_path = "stuff/test"
# file_path = "C:\\Users\\abhil\\OneDrive\\Desktop\\test.txt"
# file_path = "C:/Users/abhil/OneDrive/Desktop/test.pdf"
file_path = "C:/Users/abhil/OneDrive/Desktop/test"



if os.path.exists(file_path):
    print(f"The Location '{file_path}' exists")

    if os.path.isfile(file_path):
        print("That is a file")
    elif os.path.isdir(file_path):
        print("That is a directory")

else:
    print("That location doesn't exist")



