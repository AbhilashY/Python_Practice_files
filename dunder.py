class DogProfile:
    def __init__(self, dog_name, age, weight):
        self.dog_name = dog_name
        self.__age = age  # e.g., "6Months"
        self.__weight = weight  # e.g., "46Lbs"

    def __str__(self):
        return f"DogProfile: {self.dog_name}, Age: {self.__age}, Weight: {self.__weight}"

    def __len__(self):
        return int(self.__age.replace("Months", ""))

    def __eq__(self, other):
        return (
            self.dog_name == other.dog_name and
            self.__age == other.__age and
            self.__weight == other.__weight
        )

    def __add__(self, other):
        # remove "Lbs", add as integers, then return a string with "Lbs"
        weight1 = int(self.__weight.replace("Lbs", ""))
        weight2 = int(other.__weight.replace("Lbs", ""))
        return f"Combined weight: {weight1 + weight2} Lbs"

# Create two dogs
simba1 = DogProfile("Simba", "6Months", "46Lbs")
simba2 = DogProfile("Simba", "6Months", "46Lbs")
laila = DogProfile("Laila", "5Months", "42Lbs")

print(simba1)                  # DogProfile info
print(len(simba1))            # 6
print(simba1 == simba2)       # True
print(simba1 == laila)        #False
print(simba1 + simba2)
print(simba1 + laila)         # Combined weight: 88 Lbs
