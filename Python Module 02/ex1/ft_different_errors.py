# This function do errors of different types
# Each function inside does an error
def garden_operations(var):

    # This function divides by 0
    def zero_div():
        zero = 2
        div = zero / 0
        return div

    # This function casts a string that cannot be casted
    def wrong_value():
        temp_str = "abc"
        temp = int(temp_str)
        return temp

    # This function opens a non existing file
    def wrong_open():
        open('_dont exist.txt')
        return

    # This function return a non existing name of a dictionnary
    def key_error():
        dicti = {
            "obj1": "obj",
            "obj2": "4"
            }
        return dicti["power"]

    if var == 0:
        zero_div()
    elif var == "abc":
        wrong_value()
    elif var == "open":
        wrong_open()
    elif var == "key":
        key_error()


# This function calls the above function that makes errors, it does
# use the try and except built-in functions to catch the different errors.
# Then we print messages for each and for all the erros at the same time.
def test_error_types():
    print("=== Garden Error Types Demo ===\n")
    print("Testing ValueError...")
    try:
        garden_operations("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")
    print("Testing ValueError...")
    try:
        garden_operations(0)
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero\n")
    print("Testing ValueError...")
    try:
        garden_operations("open")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'\n")
    print("Testing ValueError...")
    try:
        garden_operations("key")
    except KeyError:
        print("Caught KeyError: 'missing'\'_dont exist.txt'\n")
    print("Testing multiple errors together...")
    try:
        garden_operations("abc")
        garden_operations(0)
        garden_operations("open")
        garden_operations("key")
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!\n")
    print("All error types tested successfully!")


test_error_types()
