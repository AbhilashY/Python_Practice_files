class dog_tracker:
    def __init__(self,dog_name):
        self.dog_name = dog_name
        self.toys = []

    def add_toy(self,toy):
        self.toys.append(toy)
        print(f"{toy} is added.")

    def remove_toy(self,toy):
        if toy in self.toys:
            self.toys.remove(toy)
            print(f"{toy} is removed")
        else:
            print(f"{toy} not found in list")

    def show_toys(self):
        if self.toys:
            print("Toys in list:", ", ".join(self.toys))
        else:
            print("The list is empty")

    def toy_count(self):
        count = len(self.toys)
        print(f"Total toys: {count}")
        return count

    def has_toy(self, toy):
        if toy in self.toys:
            print(f"{self.dog_name} has {toy}.")
            return True
        else:
            print(f"{self.dog_name} does not have {toy}.")
            return False

simba_toys = dog_tracker("simba")
simba_toys.add_toy("kong")
simba_toys.add_toy("Towel")
simba_toys.remove_toy("kong")
simba_toys.show_toys()
simba_toys.add_toy("ball")
simba_toys.show_toys()
simba_toys.toy_count()
simba_toys.has_toy("Rope")


