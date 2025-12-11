class SecurePlant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.__height = 0
        self.__age = 0
        if name == "":
            print("Plant created: Rose")
        else:
            print(f"Plant created: {name}")

    def set_height(self, height: int):
        if height < 0:
            print(f"\nInvalid operation: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.__height = height
            print(f"Height updated: {plant.__height}cm [OK]")

    def set_age(self, age: int):
        if age < 0:
            print(f"\nInvalid operation: age {age} days old [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.__age = age
            print(f"Age updated: {plant.__age} days [OK]")

    def get_height(self):
        return self.__height

    def get_age(self):
        return self.__age


print("=== Garden Security System ===")
plant = SecurePlant("Tulipa", 15, 30)
plant.set_height(2)
plant.set_age(10)
if plant.get_height() != 0 and plant.get_age() != 0:
    print("\nCurrent Plant: ")
    print(f"{plant.name} ({plant.get_height()}cm, {plant.get_age()} days)")
