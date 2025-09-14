class DogProfile:
    def __init__(self, dog_name):
        self.dog_name = dog_name
        self.__age = "5Months"
        self.__weight = "46Lbs"

    # def set_age(self, age):
    #     self.__age = age
    #     print(f"{self.dog_name} age is {age}")
    #
    # def get_age(self):
    #     return self.__age
    #
    # def set_weight(self, weight):
    #     self.__weight = weight
    #     print(f"{self.dog_name}'s weight is updated to {weight}")
    #
    # def get_weight(self):
    #     return self.__weight
    #
    # def show_profile(self):
    #     print(f"Name: {self.dog_name}, Age: {self.__age}, Weight: {self.__weight}")

    def __str__(self):
        return f"DogProfile: {self.dog_name}, Age: {self.__age}, Weight: {self.__weight}"

    def __len__(self):
        return int(self.__age.replace("Months", ""))


simba = DogProfile("Simba")

# simba.set_age("6Months")
# simba.set_weight("47 Lbs")
# print("Age:", simba.get_age())
# print("Weight:", simba.get_weight())
# simba.show_profile()
print(simba)
print(len(simba))