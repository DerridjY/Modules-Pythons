def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    new_arts = sorted(artifacts, key=lambda artifact: artifact["power"],
                      reverse=True)
    return new_arts


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    power = list(filter(lambda mage: mage["power"] >= min_power, mages))
    return power


def spell_transformer(spells: list[str]) -> list[str]:
    res = list(map(lambda spell: "* " + spell + " *", spells))
    return res


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda mage: mage["power"])["power"]
    min_power = min(mages, key=lambda mage: mage["power"])["power"]
    avg_power = round(sum(map(lambda mage: mage["power"], mages)) /
                      len(mages), 2)
    dicto = {"max_power": max_power,
             "min_power": min_power,
             "avg_power": avg_power}
    return dicto


def main():
    artifacts = [{"name": "Fire Staff", "power": 92, "type": "Staff"},
                 {"name": "Crystal Orb", "power": 85, "type": "Orb"},
                 {"name": "Ice Dagger", "power": 70, "type": "Dagger"}]
    mages = [{"name": "Alice", "power": 50, "element": "Fire"},
             {"name": "Bob", "power": 35, "element": "Water"},
             {"name": "Charlie", "power": 70, "element": "Earth"}]
    spells = ["fireball", "heal", "shield"]
    artif = artifact_sorter(artifacts)
    mages_f = power_filter(mages, 40)
    spell_trans = spell_transformer(spells)
    mages_s = mage_stats(mages)
    print("Testing artifact sorter...")
    print(f"Sorted Artifacts: {artif}")
    print("\nTesting power filter...")
    print(f"Powerful Mages: {mages_f}")
    print("\nTesting spell transformer...")
    print(f"Spells: {spell_trans}")
    print("\nTesting Mages stats...")
    print(f"Mages stats: {mages_s}")


main()
