# This class inherits from Exception.
class GardenError(Exception):
    pass


# This class inherits from GardenError.
class PlantError(GardenError):
    pass


# This class inherits from GardenError.
class WaterError(GardenError):
    pass


# This class manage my garden, with different methods.
class GardenManager:
    def __init__(self):
        self.garden = []

    # This method check if the plant name is correct, if it is, it adds
    # the plant into the garden.
    def add_plant(self, plants):
        for plant in plants:
            if plant is None or plant == "":
                raise PlantError("Plant name cannot be empty!\n")
            else:
                self.garden.append(plant)
                print(f"Added {plant} successfully")

    # This method waters my plants.
    def water_plant(self, garden):
        try:
            for gard in garden:
                if not isinstance(gard, str):
                    raise WaterError("Error while watering plant")
                else:
                    print(f"Watering {gard} - success")
        except WaterError as e:
            print(f"{e}")
        finally:
            print("Closing watering system (cleanup)")

    # This method checks if my plants are unhealthy, if not we raise errors
    # message depending on the type of error.
    def check_plant_health(self, garden, water_stat, sunlight_stat):
        for plant in garden:
            if plant == "badplant":
                raise PlantError(f"{plant} is unealthy")
        for water in water_stat:
            if water < 1:
                raise WaterError(f"Water level {water} is too low (min 1)")
            if water > 10:
                raise WaterError(f"Water level {water} is too high (min 10)")
        for sun in sunlight_stat:
            if sun < 2:
                raise ValueError(f"{sun} sunlight_hours isnt enough")


garden = GardenManager()
water_stat = [5, 5, 5]
sunlight_stat = [2, 5, 3]
try:
    plants = ["Tomato", "Lettuce", "badplant", ""]
    garden.add_plant(plants)
except PlantError as e:
    print(e)
print("Watering plants...")
print("Opening watering system")
try:
    garden.water_plant(plants)
except WaterError as e:
    print(e)
print("Checking plant health...")
try:
    garden.check_plant_health(plants, water_stat, sunlight_stat)
except (PlantError, WaterError, ValueError) as e:
    print(e)
