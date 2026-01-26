import sys
import math


def distance_oper(coord1: tuple, coord2: tuple):
    x1, y1, z1 = coord1
    x2, y2, z2 = coord2
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Position created: {coord2}")
    print(f"Distance between {coord1} and {coord2}: {distance:.2f}\n")
    print("Unpacking demonstration:")
    print(f"Player at x={x2}, y={y2}, z={z2}")
    print(f"Coordinates: X={x2}, Y={y2}, Z={z2}")


print("=== Game Coordinate System ===")
coord1 = (0, 0, 0)
try:
    if len(sys.argv) == 4:
        for ar in sys.argv[1:]:
            if not ar.isdigit():
                raise ValueError
        arg1, arg2, arg3 = sys.argv[1], sys.argv[2], sys.argv[3]
        coord2 = (int(arg1), int(arg2), int(arg3))
        distance_oper(coord1, coord2)
except ValueError:
    print("[Error]: Too many arguments or none numerical value")
    print("Print as follow: /file_name v1 v2 v3")
try:
    if len(sys.argv) == 2:
        args = sys.argv[1]
        arg = args.split()
        for ar in arg[0:]:
            if not ar.isdigit():
                raise ValueError
        if len(arg) > 3:
            raise ValueError
        coord2 = []
        for argu in arg:
            coord2.append(int(argu))
        co2 = tuple(coord2)
        print(f"Parsing coordonates: \"{co2[0]}, {co2[1]}, {co2[2]}\"")
        distance_oper(coord1, co2)
except ValueError:
    print(f"Parsing invalid coordinates: \"{sys.argv[1]}\"")
    print("[Error]: Too many arguments or none numerical value")
    print("Print as follow: /file_name \"v1 v2 v3\"")
