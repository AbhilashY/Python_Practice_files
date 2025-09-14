class VetRecord:
    def __init__(self, dog_name):
        self.dog_name = dog_name
        self.__temperature = 0  # 🔒 private, hidden from outside

    def set_temperature(self, temp):
        if 98 <= temp <= 103:
            self.__temperature = temp
            print(f"Temperature for {self.dog_name} set to {temp}°F")
        else:
            print("❌ Invalid temperature. Must be between 98 and 103°F.")

    def get_temperature(self):
        return self.__temperature

simba = VetRecord("Simba")

# ✅ Safe way to update
simba.set_temperature(97)

# ❌ Can't do this directly: simba.__temperature
# ✅ Safe way to access
print("Simba’s temp is:", simba.get_temperature())

