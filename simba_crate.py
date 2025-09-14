import random
class crate:
    def __init__(self,color,size):
        self.color = color
        self.size = size
        self.items = []
        self.is_open = True
        self.locked = False

    def describe_crate(self):
        status = "open" if self.is_open else "closed"
        lock_status = "locked" if self.locked else "unlocked"
        status = "Carte Gate is open" if self.is_open else "Crate Gate is closed"
        print(f"Crate color: {self.color}, size: {self.size}, status: {status}, lock: {lock_status}")

    def add_item(self,item):
        if self.is_open:
            self.items.append(item)
            print(f"{item} added to the crate.")
        else:
            print(f"Cannot add {item}. Crate is closed.")

    def show_items(self):
        if self.items:
            print("Items in crate:", ", ".join(self.items))
        else:
            print("The crate is empty")

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"{item} removed from the crate.")
        else:
            print(f"{item} not found in the crate.")


    def pick_random_item(self):
        if self.items:
            item = random.choice(self.items)
            print(f"Simba picked: {item}")
        else:
            print("Crate is empty!")

simblu_crate = crate("blue", "large")
laila_crate = crate("Balck", "Extra_large")

simblu_crate.describe_crate()
laila_crate.describe_crate()
simblu_crate.add_item("Bone")
simblu_crate.add_item("Blanket")
simblu_crate.add_item("kong")
simblu_crate.show_items()
simblu_crate.remove_item("Bone")
simblu_crate.pick_random_item()



