# Python writing files (.txt, .json, .csv)
import csv
import json

from FileDetection import file_path

# txt_data = "I like Pizza!"

# employees = ["Eugene", "Squidward", "Spongebob", "Patrick"]
#
# file_path = "C:/Users/abhil/OneDrive/Desktop/output.txt"
#
# try:
#      with open(file_path, "w") as file:
#           # file.write("\n" + txt_data)
#           # file.write(employees) # we cant do this for list
#           for employee in employees:
#                file.write(employee + "\n")
#           print(f"txt file '{file_path}' was created")
# except FileExistsError:
#      print("That file already exist")

# # Will Output a Json File
# employee = {
#      "name": "Spongbob",
#      "age": 30,
#      "job": "cook"
# }
#
# file_path = "C:/Users/abhil/OneDrive/Desktop/output.json"
#
# try:
#      with open(file_path, "w") as file:
#           json.dump(employee, file, indent=4)
#           print(f"json file '{file_path}' was created")
# except FileExistsError:
#      print("That file already exist")

# Will Output a CVS File
employee = [["Name", "Age", "Job"],
            ["Bob", 30, "cook"],
            ["sandy",27,"scientist"],
            ["mani",43,"painter"]]

file_path = "C:/Users/abhil/OneDrive/Desktop/output.csv"

try:
     with open(file_path, "w", newline="") as file:
          writer = csv.writer(file)
          for row in employee:
               writer.writerow(row)
          print(f"json file '{file_path}' was created")
except FileExistsError:
     print("That file already exist")
