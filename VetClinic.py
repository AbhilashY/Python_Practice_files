# Reminder System
class ReminderSystem:
    def __init__(self):
        self.reminders = []

    def add_reminder(self, date, message):
        self.reminders.append({"date": date, "message": message})
        print(f"✅ Reminder added: {date} - {message}")

    def remove_reminder(self, date, message):
        original = len(self.reminders)
        self.reminders = [r for r in self.reminders if not (r["date"] == date and r["message"] == message)]
        if len(self.reminders) < original:
            print(f"❌ Reminder removed: {date} - {message}")
        else:
            print("⚠️ Reminder not found.")

    def update_reminder(self, old_date, old_msg, new_date, new_msg):
        for r in self.reminders:
            if r["date"] == old_date and r["message"] == old_msg:
                r["date"] = new_date
                r["message"] = new_msg
                print(f"🔁 Reminder updated: {new_date} - {new_msg}")
                return
        print("⚠️ Reminder not found to update.")

    def list_reminders(self):
        if not self.reminders:
            print("📭 No reminders set.")
        else:
            print("📋 Reminders:")
            for r in self.reminders:
                print(f"- {r['date']}: {r['message']}")
        print()

class VetVisit:
    def __init__(self, date, reason, vet_name, notes=""):
        self.date = date
        self.reason = reason
        self.vet_name = vet_name
        self.notes = notes

    def __str__(self):
        return f"Date: {self.date}, Reason: {self.reason}, Vet: {self.vet_name}, Notes: {self.notes}"


class Pet:
    def __init__(self, name, species, breed, age):
        self.name = name
        self.species = species
        self.breed = breed
        self.age = age
        self.vet_visits = []

    def __str__(self):
        return f"Pet: {self.name}, Species: {self.species}, Breed: {self.breed}, Age: {self.age} months"

    def add_vet_visit(self, visit, owner=None):
        self.vet_visits.append(visit)
        print(f"🩺 Vet visit on {visit.date} added for {self.name}")
        if owner:
            message = f"{self.name}'s vet visit: {visit.reason} with {visit.vet_name}"
            owner.reminder_system.add_reminder(visit.date, message)

    def show_vet_visits(self):
        print(f"📁 {self.name}'s Vet Visit History:")
        if not self.vet_visits:
            print("No vet visits yet.")
        else:
            for visit in self.vet_visits:
                print("-", visit)
        print()


class Owner:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
        self.pets = []
        self.reminder_system = ReminderSystem()

    def add_pet(self, pet):
        self.pets.append(pet)
        print(f"🐾 {pet.name} added to {self.name}'s pet list.")

    def list_pets(self):
        if not self.pets:
            print(f"{self.name} has no pets.")
        else:
            print(f"👤 {self.name}'s Pets:")
            for pet in self.pets:
                print(pet)
        print()

# Create owner and pet
abhi = Owner("Abhi", "123-456", "abhi@example.com")
simba = Pet("Simba", "Dog", "Labrador", 5)

# Link pet to owner
abhi.add_pet(simba)

# Create vet visit and auto-add reminder
visit1 = VetVisit("2025-09-10", "Vaccination", "Dr. Smith", "Rabies & Distemper")
simba.add_vet_visit(visit1, owner=abhi)

# Show data
simba.show_vet_visits()
abhi.list_pets()
abhi.reminder_system.list_reminders()

# Update and remove reminders
abhi.reminder_system.update_reminder("2025-09-10", "Simba's vet visit: Vaccination with Dr. Smith",
                                      "2025-09-12", "Simba's vet visit: Post-vaccine checkup")
abhi.reminder_system.remove_reminder("2025-09-12", "Simba's vet visit: Post-vaccine checkup")
