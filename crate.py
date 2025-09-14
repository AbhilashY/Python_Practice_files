class Crate:
    def __init__(self, color, size, material):
        self.color = color
        self.size = size
        self.material = material
        self.is_open = False
        self.locked = False

    def open_door(self):
        if not self.locked:
            self.is_open = True
            print("Crate door is now open.")
        else:
            print("Can't open. Crate is locked.")

    def close_door(self):
        self.is_open = False
        print("Crate door is now closed.")

    def lock(self):
        self.locked = True
        print("Crate is now locked.")

    def unlock(self):
        self.locked = False
        print("Crate is now unlocked.")

simba_crate = Crate("black", "large", "metal")

simba_crate.open_door()    # Crate door is now open.
simba_crate.close_door()   # Crate door is now closed.
simba_crate.lock()
simba_crate.unlock()
simba_crate.lock()# Crate is now locked.
simba_crate.open_door()    # Can't open. Crate is locked.
