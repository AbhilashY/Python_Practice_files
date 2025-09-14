class vehicle:
    def __init__(self, brand, year, transmission):
        self.brand = brand
        self.year = year
        self.transmission= transmission
    def start_engine(self):
        print(f"{self.brand} vechile of year:{self.year} is {self.transmission}")

class car(vehicle):
    def __init__(self,brand, year,transmission,model, speed):
        super().__init__(brand, year, transmission)
        self.model = model
        self.speed = speed

    def start_engine(self):
        print(f"{self.brand} car of year {self.year} and model {self.model} is {self.transmission}")

    def show_speed(self):
        print(f"{self.brand} car of model {self.model} of year {self.year} goes with max speed {self.speed}")

honda = car("Honda", "2021", "manual", "crv", 200)
honda.start_engine()
honda.show_speed()