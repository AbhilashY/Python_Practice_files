class FeedingScheduler:
    def __init__(self,dog_name):
        self.dog_name = dog_name
        self.schedule = {}


    def add_meal(self,time, meal):
        self.schedule[time] = meal
        print(f"Added meal at {time}: {meal}")

    def remove_meal(self, time):
        if time in self.schedule:
            del self.schedule[time]
            print(f"Removed meal at {time}")
        else:
            print(f"No meal found at {time}")

    def show_schedule(self):
        if not self.schedule:
            print("NO meals schedule")
        else:
            print(f"{self.dog_name}'s Feeding Schedule:")
            for time in sorted(self.schedule):
                print(f"{time}: {self.schedule[time]}")

    def show_next_meal(self):
        from datetime import datetime

        if not self.schedule:
            print("No meals scheduled.")
            return

        now = datetime.now().time()  # Get current time
        next_meal_time = None

        # Convert keys to datetime.time objects and find the closest one after now
        for time_str in sorted(self.schedule):
            meal_time = datetime.strptime(time_str, "%I:%M %p").time()
            if meal_time > now:
                next_meal_time = time_str
                break

        if next_meal_time:
            print(f"Next meal at {next_meal_time}: {self.schedule[next_meal_time]}")
        else:
            print("No more meals left for today.")


simba_FeedingScheduler = FeedingScheduler("simba")
laila_FeedingScheduler = FeedingScheduler("Laila")

simba_FeedingScheduler.add_meal("8:00 AM", "Kibble")
simba_FeedingScheduler.add_meal("12:00 PM", "Chicken & Rice")
simba_FeedingScheduler.add_meal("6:00 PM", "Kibble2")
# simba_FeedingScheduler.remove_meal("6:00 PM")
simba_FeedingScheduler.show_schedule()
simba_FeedingScheduler.show_next_meal()



