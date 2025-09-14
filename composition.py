# Final PetCareApp - Using Composition

import random

# ------------------------- DogProfile -------------------------
class DogProfile:
    def __init__(self, dog_name):
        self.dog_name = dog_name
        self.__age = "5Months"
        self.__weight = "46Lbs"

    def set_age(self, age):
        self.__age = age

    def get_age(self):
        return self.__age

    def set_weight(self, weight):
        self.__weight = weight

    def get_weight(self):
        return self.__weight

    def __str__(self):
        return f"DogProfile: {self.dog_name}, Age: {self.__age}, Weight: {self.__weight}"

    def __len__(self):
        return int(self.__age.replace("Months", ""))

# ------------------------- Crate -------------------------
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
        print(f"Crate color: {self.color}, size: {self.size}, status: {status}, lock: {lock_status}")

    def add_item(self,item):
        if self.is_open:
            self.items.append(item)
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

    def pick_random_item(self):
        if self.items:
            item = random.choice(self.items)
            print(f"Picked: {item}")
        else:
            print("Crate is empty!")

# ------------------------- FeedingScheduler -------------------------
class FeedingScheduler:
    def __init__(self,dog_name):
        self.dog_name = dog_name
        self.schedule = {}

    def add_meal(self,time, meal):
        self.schedule[time] = meal

    def remove_meal(self, time):
        if time in self.schedule:
            del self.schedule[time]

    def show_schedule(self):
        if not self.schedule:
            print("No meals scheduled")
        else:
            print(f"{self.dog_name}'s Feeding Schedule:")
            for time in sorted(self.schedule):
                print(f"{time}: {self.schedule[time]}")

# ------------------------- HealthTracker -------------------------
class HealthTracker:
    def __init__(self, dog_name):
        self.dog_name = dog_name
        self.weights = []
        self.vet_visits = []
        self.potty_logs = []

    def add_weight(self,date, weight):
        self.weights.append((date, weight))

    def log_potty(self,type, time):
        self.potty_logs.append((type, time))

    def add_vet_visit(self,date, notes):
        self.vet_visits.append((date, notes))

    def show_log(self):
        print(f"{self.dog_name}'s Health Summary:")
        print("Weights:", self.weights)
        print("Potty Logs:", self.potty_logs)
        print("Vet Visits:", self.vet_visits)

# ------------------------- Dog Tracker -------------------------
class dog_tracker:
    def __init__(self,dog_name):
        self.dog_name = dog_name
        self.toys = []

    def add_toy(self,toy):
        self.toys.append(toy)

    def show_toys(self):
        if self.toys:
            print("Toys:", ", ".join(self.toys))
        else:
            print("No toys found")

# ------------------------- PetCareApp (Composition) -------------------------
class PetCareApp:
    def __init__(self, dog_name):
        self.profile = DogProfile(dog_name)
        self.crate = crate("blue", "large")
        self.feeding = FeedingScheduler(dog_name)
        self.health = HealthTracker(dog_name)
        self.tracker = dog_tracker(dog_name)

    def show_summary(self):
        print("\n----- PET SUMMARY -----")
        print(self.profile)
        self.crate.describe_crate()
        self.crate.show_items()
        self.feeding.show_schedule()
        self.health.show_log()
        self.tracker.show_toys()

# ------------------------- Example Usage -------------------------

app = PetCareApp("Simba")
app.profile.set_age("6Months")
app.profile.set_weight("47Lbs")

app.crate.add_item("Blanket")
app.crate.add_item("Kong")

app.feeding.add_meal("8:00 AM", "Kibble")
app.feeding.add_meal("6:00 PM", "Chicken")

app.health.add_weight("2025-08-29", "47lbs")
app.health.add_vet_visit("2025-08-30", "Skin rash")
app.health.log_potty("pee", "7:00 AM")

app.tracker.add_toy("Ball")
app.tracker.add_toy("Tug Rope")

app.show_summary()
