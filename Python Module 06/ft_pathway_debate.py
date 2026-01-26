import alchemy.transmutation as trans


def main():
    print("=== Pathway Debate Mastery ===\n")
    print("Testing Absolute Imports (from basic.py):")
    print(f"lead_to_gold({trans.lead_to_gold()})")
    print(f"stone_to_gem(): {trans.stone_to_gem()}")
    print("\nTesting Relative Imports (from advanced.py):")
    print(f"philosophers_stone(): {trans.philosophers_stone()}")
    print(f"elixir_of_life(): {trans.elixir_of_life()}")
    print("\nTesting Package Access:")
    print(f"alchemy.transmutation.lead_to_gold(): {trans.lead_to_gold()}")
    print(f"alchemy.transmutation.philosophers_stone(): \
{trans.philosophers_stone()}")
    print("\nBoth pathways work! Absolute: clear, Relative: concise")


if __name__ == "__main__":
    main()
