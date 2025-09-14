# Python reading files (.txt, .json, .csv)

import json
import csv

file_path = "C:/Users/abhil/OneDrive/Desktop/input.csv"

try:
    with open(file_path, "r") as file:
        # content = file.read()
        # content = json.load(file)
        content = csv.reader(file)
        for line in content:
            print(line[1])
        # print(content)
        # print(content["job"])
except FileNotFoundError:
    print("That file is not found")
except PermissionError:
    print("That file has no permissions")