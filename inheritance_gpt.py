class pet:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def speak(self):
        print(f"{self.name} speaks telugu")

class dog(pet):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self): #overrides parents method
        print(f"{self.name} says Woof!")

    def show_breed(self):
        print(f"{self.name} is a {self.breed}")

simba = dog("simba", "5 months", "Lab")
leo = dog("leo", "4 years", "rotwiller")
simba.speak()
simba.show_breed()
leo.show_breed()


