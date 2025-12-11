class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def created(self):
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


plants = [
    Plant("Rose", 25, 30),
    Plant("Sunflower", 80, 45),
    Plant("Cactus", 15, 120),
    Plant("Tulip", 40, 25),
    Plant("Iris", 60, 80),
]
total_plant = 0
print("=== Plant Factory Output ===")
for plant in plants:
    plant.created()
    total_plant += 1
print(f"\nTotal plants created: {total_plant}")
