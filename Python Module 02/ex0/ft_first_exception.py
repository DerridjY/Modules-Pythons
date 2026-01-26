print("=== Garden Temperature Checker ===\n")
# This function check if the data received from the input has the good type,
# using try and except. First we put the input inside of a variable called
# temp. If the type of the input isnt an int, it is a ValueError from
# the except function. A message is print if it isnt an int.
# If the input value is higher than 40 or less than 0 a message is print.
# Else we print a message saying everything is fine.


def check_temperature(temp_str):
    temp_str = input("Testing temperature: ")
    try:
        temp = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number\n")
        return
    if temp > 40:
        print(f"Error: {temp}°C is too hot for plants (max 40°C)\n")
    elif temp < 0:
        print(f"Error: {temp}°C is too cold for plants (min 0°C)\n")
    else:
        print(f"Temperature {temp}°C is perfect for plants!\n")
    print("All tests completed - program didn't crash!")


temp_str = [0, 0, 0, 0]
for temp in temp_str:
    check_temperature(temp_str)
