class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def grow(self):
        self.height = self.height + 1

    def age_ev(self):
        self.age = self.age + 1

    def get_info(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


day = 1
growth = 0
plants = [
    Plant("Rose", 25, 30),
    Plant("Sunflower", 80, 45),
    Plant("Cactus", 15, 120),
]
while day <= 7:
    print(f"== Day {day} ===")
    if day == 1:
        for plant in plants:
            plant.get_info()
        day += 1
    else:
        for plant in plants:
            plant.grow()
            plant.age_ev()
            plant.get_info()
        day += 1
        growth += 1
print(f"Growth this week: +{growth}cm")
