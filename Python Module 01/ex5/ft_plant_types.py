class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str):
        super().__init__(name, height, age)
        self.color = color

    def flow_created(self):
        print(f"{self.name} (Flower): {self.height}cm")
        print(f"And {self.age} days, {self.color} color")

    def bloom(self):
        print(f"{self.name} is blooming beautifully!\n")


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int, trunk_diameter: int):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def tree_created(self):
        print(f"{self.name} (Tree): {self.height}cm, {self.age} days")
        print(f"And {self.trunk_diameter}cm diameter")

    def produce_shade(self):
        print(f"{self.name} (Tree): ")
        print(f"{self.trunk_diameter * 2} square meters of shade\n")


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: str):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def vege_created(self):
        print(f"{self.name} (Vegetable): {self.height}cm")
        print(f"And {self.age} days, {self.harvest_season} harvest")
        print(f"{self.name} is rich in {self.nutritional_value}")


flowers = [Flower("Rose", 25, 30, "red"),
           Flower("Sunflower", 40, 25, "yellow")]
trees = [Tree("Oak", 500, 1825, 50),
         Tree("Acacia", 780, 2548, 80)]
vegetables = [Vegetable("Tomato", 80, 90, "summer", "vitamin C"),
              Vegetable("Carrot", 30, 56, "winter", "vitamin B")]

print("=== Garden Plant Types ===")
for flower in flowers:
    flower.flow_created()
    flower.bloom()
for tree in trees:
    tree.tree_created()
    tree.produce_shade()
for vegetable in vegetables:
    vegetable.vege_created()
    print()
