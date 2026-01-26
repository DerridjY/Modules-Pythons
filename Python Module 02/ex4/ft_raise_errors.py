# This function checks if a plant's name, water level,
# and sunlight hours are valid
def check_plant_health(plant_name, water_level, sunlight_hours):

    # This function checks that the plant name is not empty.
    def plant_test(plant_name):
        if plant_name == "":
            raise ValueError("Plant name cannot be empty!")
    plant_test(plant_name)

    # This function checks that water level is between 1 and 10
    def water_level_test(water_level):
        if water_level > 10:
            raise ValueError(f"Water level {water_level} too high (max 10)")
        elif water_level < 1:
            raise ValueError(f"Water level {water_level} too low (min 1)")
    water_level_test(water_level)

    # This function checks that sunlight hours are at least 2
    def sunlight_hours_test(sunlight_hours):
        sun = sunlight_hours
        if sun < 2:
            raise ValueError(f"Sunlight hours {sun} too low (min 2)")
    sunlight_hours_test(sunlight_hours)


# This function runs several tests to check plant health validation
def test_plant_checks():
    print("=== Garden Plant Health Checker ===")
    plant = "Rose"
    try:
        print("\nTesting good values...")
        check_plant_health("Rose", 5, 3)
        print(f"Plant '{plant}' is healthy!")
        print("Water level is at an acceptable level")
        print("Acceptable sunlight hours")
        print("\nSuccess, everything is okay")
    except ValueError:
        pass
    try:
        print("\nTesting empty plant name...")
        check_plant_health("", 5, 2)
    except ValueError as e:
        print(f"{e}")
    try:
        print("\nTesting bad water level...")
        check_plant_health("Rose", 0, 3)
    except ValueError as e:
        print(f"{e}")
    try:
        print("\nTesting bad sunlight hours...")
        check_plant_health("Rose", 5, 1)
    except ValueError as e:
        print(f"{e}")
    print("\nAll error raising tests completed!")


test_plant_checks()
