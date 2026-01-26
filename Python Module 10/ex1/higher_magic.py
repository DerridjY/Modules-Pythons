def spell_combiner(spell1: callable, spell2: callable) -> callable:
    def combine(a: str) -> tuple:
        res1 = spell1(a)
        res2 = spell2(a)
        return res1, res2
    return combine


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    def amplifier(a: int) -> int:
        n = base_spell(a) * multiplier
        return n
    return amplifier


def conditional_caster(condition: callable, spell: callable) -> callable:
    def casting(a: str) -> str:
        if condition(a) is False:
            return "Spell fizzled"
        else:
            return spell(a)
    return casting


def spell_sequence(spells: list[callable]) -> callable:
    def sequencies(a: str):
        res = []
        for spell in spells:
            res.append(spell(a))
        return res
    return sequencies


def main():
    def spell1(spell: str) -> str:
        spell = "fireball"
        return spell

    def spell2(spell: str) -> str:
        spell = "dark shard"
        return spell

    spell_comb = spell_combiner(spell1, spell2)
    result = spell_comb("")
    res1 = result[0]
    res2 = result[1]
    print(f"Testing spell combiner...\n\
Combined spell reulst: {res1} and {res2} hits Dragon\n")

    def base_spell(n: int) -> int:
        return n

    power_amplif = power_amplifier(base_spell, 3)
    base = 10
    result = power_amplif(base)
    print(f"Testing power amplifier...\n\
Original: {base}, Amplified: {result}\n")

    def condition(spell: str) -> bool:
        if spell == "fireball":
            return False
        else:
            return True

    def spell(spell: str) -> str:
        return spell

    condit = conditional_caster(condition, spell)
    result = condit("light of healing")
    print(f"Testing conditional caster...\n\
Casting result: {result}\n")

    def spells1(spell: str) -> str:
        res = f"Enchanting {spell}"
        return res

    def spells2(spell: str) -> str:
        res = f"Buffing {spell}"
        return res

    def spells3(spell: str) -> str:
        res = f"Boosting {spell}"
        return res

    spell_list = []
    spell_list.extend([spells1, spells2, spells3])
    spell_seq = spell_sequence(spell_list)
    result = spell_seq("fireball")
    print("Testing spell sequence...")
    n = 1
    for res in result:
        print(f"Result {n}: {res}")
        n += 1


main()
