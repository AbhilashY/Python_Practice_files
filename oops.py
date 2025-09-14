class Dog:
    def __init__(self, name, breed):
        self.name = name      # this dog's name
        self.breed = breed    # this dog's breed

    def bark(self):
        print(f"{self.name} says Woof!")

    def describe_breed(self):
        print(f"{self.breed} is so friendly")

simba = Dog("simba", "lab")
simba.bark()
simba.describe_breed()

laila = Dog("Laila", "Great Payneer")
laila.bark()
laila.describe_breed()