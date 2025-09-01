# ---------- Assignment 1: Design Your Own Class ----------
class Device:
    """Parent (base) class"""
    def __init__(self, brand, battery_life):
        self.brand = brand              # public attribute
        self.battery_life = battery_life  # in hours

    def device_info(self):
        return f"Brand: {self.brand}, Battery life: {self.battery_life} hours"


class Smartphone(Device):
    """Child class inheriting from Device"""
    def __init__(self, brand, battery_life, model, storage):
        super().__init__(brand, battery_life)   # inherit brand & battery_life
        self.model = model
        self.storage = storage  # GB
        self.__owner = None     # encapsulated (name-mangled private attribute)

    # Method (action)
    def take_photo(self):
        return f"{self.model} is taking a photo 📸"

    # Simple encapsulation with getter/setter
    def set_owner(self, name):
        self.__owner = name

    def get_owner(self):
        return self.__owner

    def phone_info(self):
        return f"{self.brand} {self.model} - {self.storage}GB, {self.battery_life}h battery"


# ---------- Activity 2: Polymorphism ----------
class Car:
    def move(self):
        return "Driving 🚗"

class Plane:
    def move(self):
        return "Flying ✈️"

class Boat:
    def move(self):
        return "Sailing 🚤"


# ---------- Demo ----------
if __name__ == "__main__":
    # Assignment 1 demo
    phone1 = Smartphone("Samsung", 20, "Galaxy S21", 128)
    phone2 = Smartphone("Apple", 18, "iPhone 13", 256)

    phone1.set_owner("Amina")
    phone2.set_owner("Hassan")

    print("--- Assignment 1: Smartphone OOP Demo ---")
    print(phone1.phone_info())
    print(phone1.take_photo())
    print("Owner:", phone1.get_owner())
    print(phone2.device_info())  # inherited method from Device
    print("Owner:", phone2.get_owner())
    print()

    # Activity 2 demo
    print("--- Activity 2: Polymorphism Demo ---")
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        print(v.move())