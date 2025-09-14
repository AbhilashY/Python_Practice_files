# multiple inheritance = inherit from more than one parent class (Child class inherits from more than one parent class)
#                           C(A, B)
# multilevel inheritance = inherit from a parent which inherits from another parent
#                           C(B) <- B(A) <- A

class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f" {self.name} is eating")

    def sleep(self):
        print(f" {self.name} is sleeping")


class Prey(Animal):
    def flee(self):
        print(f" {self.name} is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f" {self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabbit("Bugs")
hawk = Hawk("Tony")
fish = Fish("Nemo")

# rabbit.flee() # this can use the functions under Prey
# #rabbit.hunt() # this cant do because it doesn't have access to the Predator class
# hawk.hunt() # We will get OutPut as "This animal is hunting"
# fish.hunt() # This can access both classes as it is defined.
# fish.flee()
hawk.eat()
hawk.sleep()

