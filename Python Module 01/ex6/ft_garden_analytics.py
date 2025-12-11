class Plant:
    def __init__(self, name, height):
        self.name = name
        self.height = height
        self.initial_height = height

    def grow(self):
        self.height += 1

    def growth(self):
        return self.height - self.initial_height


class FloweringPlant(Plant):
    def __init__(self, name, height, color):
        super().__init__(name, height)
        self.color = color


class PrizeFlower(FloweringPlant):
    def __init__(self, name, height, color, prize):
        super().__init__(name, height, color)
        self.prize = prize


class GardenManager:
    class GardenStats:
        def __init__(self, garden):
            self.garden = garden

        def count_plants(self):
            return len(self.garden.plants)

        def plant_types(self):
            normal = flowering = prize = 0
            for plant in self.garden.plants:
                if isinstance(plant, PrizeFlower):
                    prize += 1
                elif isinstance(plant, FloweringPlant):
                    flowering += 1
                else:
                    normal += 1
            return normal, flowering, prize

        def total_growth(self):
            total = 0
            for plant in self.garden.plants:
                total += plant.growth()
            return total

        def heights_valids(self):
            for plant in self.garden.plants:
                if not self.height_verif(plant.height):
                    return False
            return True

        @staticmethod
        def height_verif(value):
            return 0 <= value < 3000

    def __init__(self, owner):
        self.plants = []
        self.owner = owner
        self.stats = GardenManager.GardenStats(self)

    def add_plant(self, plant):
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}'s garden")

    def grow_plant(self):
        print(f"\n{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()
            print(f"{plant.name} grew 1cm")

    def garden_score(self):
        score = 0
        for plant in self.plants:
            score += plant.height
            if isinstance(plant, PrizeFlower):
                score += plant.prize
        return score

    def report_garden(self):
        print(f"\n=== {self.owner}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            if isinstance(plant, PrizeFlower):
                print(f"{plant.name}: {plant.height}cm")
                print(f"And {plant.color} flowers (blooming)")
                print(f"And prize points: {plant.prize}\n")
            elif isinstance(plant, FloweringPlant):
                print(f"{plant.name}: {plant.height}cm")
                print(f"And {plant.color} flowers (blooming)")
            else:
                print(f"{plant.name}: {plant.height}")
        total = self.stats.count_plants()
        growth = self.stats.total_growth()
        normal, flowering, prize = self.stats.plant_types()
        valid = self.stats.heights_valids()
        print(f"Plants added: {total}, Total growth: {growth}cm")
        print(f"Plant types: {normal} regular, {flowering} flowering")
        print(f"And {prize} prize flowers")
        print(f"\nHeight validation test: {valid}")

    @classmethod
    def create_garden_network(cls):
        alice = cls("Alice")
        bob = cls("Bob")
        return [alice, bob]


if __name__ == "__main__":
    print("=== Garden Management System Demo ===\n")
    gardens = GardenManager.create_garden_network()
    alice, bob = gardens
    alice.add_plant(Plant("Oak Tree", 100))
    alice.add_plant(FloweringPlant("Rose", 25, "red"))
    alice.add_plant(PrizeFlower("Sunflower", 50, "yellow", 10))
    alice.grow_plant()
    alice.report_garden()
    bob.add_plant(Plant("Oak Tree", 100))
    bob.add_plant(FloweringPlant("Rose", 20, "red"))
    bob.add_plant(PrizeFlower("Sunflower", 45, "yellow", 8))
    bob.grow_plant()
    bob.report_garden()
    print(f"Garden scores: Alice: {alice.garden_score()}")
    print(f"Bob: {bob.garden_score()}")
    print(f"Total gardens managed: {len(gardens)}")
