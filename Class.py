# assignment.py
from abc import ABC, abstractmethod

# ----- Assignment 1: Design your own class -----
class Phone:
    """A base Phone class showing encapsulation of battery level."""
    def __init__(self, brand: str, model: str, battery_level: int = 100):
        self.brand = brand
        self.model = model
        self.__battery = int(battery_level)  # private attribute

    def call(self, number: str, minutes: int = 1):
        """Make a call; battery drains 1% per minute."""
        if self.battery <= 0:
            print(f"[{self.brand} {self.model}] Can't call — battery dead.")
            return
        self._use_battery(1 * minutes)
        print(f"[{self.brand} {self.model}] Calling {number} for {minutes} minute(s)...")

    def _use_battery(self, amount: int):
        """Protected helper for subclasses to change battery."""
        self.__battery = max(0, self.__battery - int(amount))

    @property
    def battery(self):
        """Read/write property for battery with validation."""
        return self.__battery

    @battery.setter
    def battery(self, value: int):
        if not isinstance(value, int):
            raise ValueError("battery must be an integer 0-100")
        if value < 0 or value > 100:
            raise ValueError("battery must be between 0 and 100")
        self.__battery = value

    def __str__(self):
        return f"{self.brand} {self.model} (Battery: {self.battery}%)"

class Smartphone(Phone):
    """Smartphone extends Phone with camera and storage."""
    def __init__(self, brand: str, model: str, battery_level: int = 100, storage_gb: int = 64, cam_mp: int = 12):
        super().__init__(brand, model, battery_level)
        self.storage_gb = storage_gb
        self.cam_mp = cam_mp

    def take_photo(self):
        """Taking a photo consumes 2% battery."""
        if self.battery <= 0:
            print(f"[{self}] Battery dead — can't take photo.")
            return
        self._use_battery(2)
        print(f"[{self}] Took a photo ({self.cam_mp}MP).")

    def call(self, number: str, minutes: int = 1):
        """Override call() to show extra smartphone behavior, then call parent."""
        print(f"[{self}] Connecting to cellular network...")
        super().call(number, minutes)

class GamingPhone(Smartphone):
    """A specialized smartphone optimized for gaming (polymorphism via overriding)."""
    def __init__(self, brand: str, model: str, battery_level: int = 100, storage_gb: int = 128, cam_mp: int = 24, cooling=True):
        super().__init__(brand, model, battery_level, storage_gb, cam_mp)
        self.cooling = cooling

    def play_game(self, hours: float = 1.0):
        """Playing drains lots of battery: 15% per hour."""
        drain = int(15 * hours)
        if self.battery <= 0 or self.battery < drain:
            print(f"[{self}] Not enough battery to play for {hours} hour(s).")
            return
        self._use_battery(drain)
        print(f"[{self}] Played a game for {hours} hour(s). Battery -{drain}%")

    def take_photo(self):
        """Override take_photo to show a custom behavior."""
        super().take_photo()
        print(f"[{self}] Gaming mode watermark added to photo.")


# ----- Activity 2: Polymorphism Challenge -----
class Vehicle(ABC):
    """Abstract base class requiring move() method."""
    @abstractmethod
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Car: Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Plane: Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Boat: Sailing ⛵")

# Duck typing example (doesn't inherit Vehicle but has move())
class Robot:
    def move(self):
        print("Robot: Rolling 🤖")

def do_move_things(things):
    """Accepts any iterable of objects that implement move()."""
    for t in things:
        t.move()

# ----- Demo / self-test when running the file -----
if __name__ == "__main__":
    print("== Assignment 1 Demo ==")
    p = Phone("Nokia", "3310", battery_level=50)
    s = Smartphone("Samsung", "S21", battery_level=80)
    g = GamingPhone("Asus", "ROG Phone 7", battery_level=90)

    print(p)
    p.call("+254700000000", 2)
    print("Battery after call:", p.battery, "%\n")

    print(s)
    s.take_photo()
    s.call("+254711111111", 1)
    print("Battery after actions:", s.battery, "%\n")

    print(g)
    g.play_game(2)
    g.take_photo()
    print("Battery after gaming:", g.battery, "%\n")

    print("== Polymorphism Demo ==")
    fleet = [Car(), Plane(), Boat(), Robot()]
    do_move_things(fleet)
