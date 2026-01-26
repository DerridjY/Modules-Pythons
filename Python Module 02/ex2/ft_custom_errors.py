# This class inherits from Exception.
class GardenError(Exception):
    pass


# This class inherits from GardenError.
class PlantError(GardenError):
    pass


# This class inherits from GardenError.
class WaterError(GardenError):
    pass


# This function creates the error type related to PlantError
def plant_error(temp):
    if temp > 30:
        raise PlantError(" The tomato plant is wilting!")


# This function creates the error type related to WaterError
def water_error(liter):
    if liter < 10:
        raise WaterError("Not enough water in the tank!")


# We do several try and except, one for each kind of error we created,
# then for both
print("=== Custom Garden Errors Demo ===")
print("\nTesting PlantError...")
try:
    plant_error(35)
except PlantError as e:
    print(f"Caught PlantError: {e}")
print("\nTesting WaterError...")
try:
    water_error(8)
except WaterError as e:
    print(f"Caught WaterError: {e}")
print("\nTesting catching all garden errors...")
try:
    plant_error(35)
except PlantError as e:
    print(f"Caught PlantError: {e}")
try:
    water_error(8)
except WaterError as e:
    print(f"Caught WaterError: {e}\n")
print("All custom error types work correctly!")
