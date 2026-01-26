print("=== Garden Watering System ===\n")


# This function check if the list has no error with try, if there is no error
# we print "Watering plant", if there is we raise an error that prints
# an error message. We use finally to print the closing message no matter
# there is an error or not.
def water_plants(plant_list):
    print("Opening watering system")
    try:
        for plant in plant_list:
            if isinstance(plant, str):
                print(f"Watering {plant}")
            else:
                raise ValueError("Error: Cannot water None - invalid plant!")
    except ValueError as e:
        print(f"{e}")
    finally:
        print("Closing watering system (cleanup)")


# This function test my water_plants function with two different list.
# One that has valid plants and the other invalid ones.
def test_watering_system():
    valid_plant = ["tomato", "lettuce", "carrots"]
    invalid_plant = ["tomato", 2, ]
    try:
        print("Testing normal watering...")
        water_plants(valid_plant)
    finally:
        print("Watering completed successfully!")
    try:
        print("\nTesting with error...")
        water_plants(invalid_plant)
    except ValueError:
        pass
    finally:
        print("\nCleanup always happens, even with errors!")
