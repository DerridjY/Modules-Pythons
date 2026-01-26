import alchemy.grimoire as grim


def main():
    print("=== Circular Curse Breaking ===\n")
    print("Testing ingredient validation:")
    print(f'validate_ingredients("fire air"): \
{grim.validate_ingredients("fire air")}')
    print(f'validate_ingredients("dragon scales"): \
{grim.validate_ingredients("dragon scales")}')
    print("\nTesting spell recording with validation:")
    print(f'record_spell("Fireball", "fire air"): \
{grim.record_spell("Fireball", "fire air")}')
    print(f'record_spell("Dark Magic", "shadow"): \
{grim.record_spell("Dark Magic", "shadow")}')
    print("\nTesting late import technique:")
    print(f'record_spell("Lightning", "air"): \
{grim.record_spell("Lightning", "air")}')
    print("\nCircular dependency curse avoided using late imports!\n"
          "All spells processed safely!")


if __name__ == "__main__":
    main()
