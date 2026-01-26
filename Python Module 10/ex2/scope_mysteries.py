def mage_counter() -> callable:
    call = 0

    def called() -> int:
        nonlocal call
        call += 1
        return call
    return called


def spell_accumulator(initial_power: int) -> callable:
    total_power = initial_power

    def accumulator(a: int) -> int:
        nonlocal total_power
        total_power += a
        return total_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> callable:
    def factory(item: str) -> str:
        res = f"{enchantment_type} {item}"
        return res
    return factory


def memory_vault() -> dict[str, callable]:
    vault = {}

    def store(key: str, value: any):
        vault.update({key: value})

    def recall(key: str) -> str:
        if key in vault:
            return vault[key]
        else:
            return "Memory not found"

    res = {"store": store, "recall": recall}
    return res


def main():
    call = mage_counter()
    print(f"Testing mage counter...\n\
Call 1: {call()}\nCall 2: {call()}\nCall 3: {call()}")
    spell_ac = spell_accumulator(10)
    result = spell_ac(5)
    result2 = spell_ac(4)
    print(f"\nTesting spell acumulator...\n\
First accumulating spell: {result}\nSecond accumulating spell: {result2}")
    enchant1 = enchantment_factory("Flaming")
    factory1 = enchant1("Sword")
    enchant2 = enchantment_factory("Frozen")
    factory2 = enchant2("Shield")
    print(f"\nTesting enchantment factory...\n\
{factory1}\n{factory2}")
    mem = memory_vault()
    mem["store"]("euros", 10)
    res = mem["recall"]("euros")
    print(f"\nTesting memory_vault...\n\
Euros stored: {res}")


main()
