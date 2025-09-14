class Toy:
    def __init__(self, name, type):
        self.name = name
        self.type = type

    def __str__(self):
        return f"{self.name} ({self.type})"


class ToyBox:
    def __init__(self):
        self.toys = []

    def add_toy(self, toy):
        self.toys.append(toy)
        print(f"Added {toy.name} to the toy box.")

    def remove_toy(self, toy_name):
        for toy in self.toys:
            if toy.name == toy_name:
                self.toys.remove(toy)
                print(f"Removed {toy_name} from the toy box.")
                return
        print(f"{toy_name} not found in the toy box.")

    def list_toys_by_type(self, toy_type):
        filtered = [toy.name for toy in self.toys if toy.type == toy_type]
        if filtered:
            print(f"Toys of type '{toy_type}': {', '.join(filtered)}")
        else:
            print(f"No toys of type '{toy_type}' found.")

    def __len__(self):
        return len(self.toys)

    def __str__(self):
        if not self.toys:
            return "The toy box is empty."
        return "Toy Box contains: " + ", ".join(str(toy) for toy in self.toys)


# --- Try it out ---
kong = Toy("Kong", "rubber")
bone = Toy("Bone", "chew")
duck = Toy("Duck", "plush")

toybox = ToyBox()
toybox.add_toy(kong)
toybox.add_toy(bone)
toybox.add_toy(duck)

print(toybox)

toybox.list_toys_by_type("rubber")
toybox.remove_toy("Bone")
print(f"Total toys: {len(toybox)}")
toybox.list_toys_by_type("chew")
