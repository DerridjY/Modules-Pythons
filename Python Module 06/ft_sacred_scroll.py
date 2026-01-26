import alchemy
import alchemy.elements


def main():
    fire = alchemy.elements.create_fire()
    water = alchemy.elements.create_water()
    earth = alchemy.elements.create_earth()
    air = alchemy.elements.create_air()
    print("=== Sacred Scroll Mastery ===\n")
    print("Testing direct module access:")
    print(f"alchemy.elements.create_fire(): {fire}")
    print(f"alchemy.elements.create_water(): {water}")
    print(f"alchemy.elements.create_earth(): {earth}")
    print(f"alchemy.elements.create_air(): {air}")
    print("\nTesting package-level access (controlled by __init__.py):")
    try:
        fire = alchemy.create_fire()
        print(f"alchemy.create_fire(): {fire}")
    except AttributeError:
        print("AttributeError - not exposed")
    try:
        water = alchemy.create_water()
        print(f"alchemy.create_water(): {water}")
    except AttributeError:
        print("AttributeError - not exposed")
    try:
        earth = alchemy.create_earth()
        print(f"alchemy.create_earth(): {earth}")
    except AttributeError:
        print("alchemy.create_earth(): AttributeError - not exposed")
    try:
        air = alchemy.create_air()
        print(f"alchemy.create_air(): {air}")
    except AttributeError:
        print("alchemy.create_air(): AttributeError - not exposed")
    print("\nPackage metadata:")
    print("Version:", alchemy.__version__)
    print("Author:", alchemy.__author__)


if __name__ == "__main__":
    main()
