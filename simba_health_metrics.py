class health_tracker:
    def __init__(self,dog_name):
        self.dog_name = dog_name
        self.potty_logs = []
        self.weights = []
        self.vet_visit = []

    def add_weight(self,date, weight):
        self.weights.append((date, weight))
        print(f"{self.dog_name}'s weight is {weight} on {date}")

    def log_potty(self,potty_type, time):
        self.potty_logs.append((potty_type, time))
        print(f"{self.dog_name}'s {potty_type} time is {time}")

    def add_vet_visit(self,date, notes):
        self.vet_visit.append((date, notes))
        print(f"{self.dog_name}'s vet_visit is at {date} and for: {notes}")

    def show_summary(self):
        print(f"\n---- {self.dog_name}'s Health Summary ----")

        print(f"\nWeight Logs:")
        for date, weight in self.weights:
            print(f" {date} - {weight}")

        print(f"\nPotty_Logs")
        for potty_type, time in self.potty_logs:
            print(f" {potty_type} - {time}")

        print(f"\nVet_Visit")
        for date, notes in self.vet_visit:
            print(f"{date} - {notes}")


simba_health_tracker = health_tracker("simba")

simba_health_tracker.add_weight("08/29/2025", "44lbs")
simba_health_tracker.log_potty("pee","6am")
simba_health_tracker.log_potty("poop","7am")
simba_health_tracker.add_vet_visit("08/29/2025", "He is sick")
simba_health_tracker.show_summary()





