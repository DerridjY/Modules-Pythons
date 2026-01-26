import functools
from functools import lru_cache, singledispatch
import operator


def spell_reducer(spells: list[int], operation: str) -> int:
    if operation == "add":
        res = functools.reduce(operator.add, spells)
        return res
    if operation == "multiply":
        res = functools.reduce(operator.mul, spells)
        return res
    if operation == "max":
        res = functools.reduce(max, spells)
        return res
    if operation == "min":
        res = functools.reduce(min, spells)
        return res


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    fire = functools.partial(base_enchantment, 50, "Fire")
    ice = functools.partial(base_enchantment, 50, "Ice")
    light = functools.partial(base_enchantment, 50, "Lightning")
    elements = {"fire_enchant": fire, "ice_enchant": ice,
                "lightning_enchant": light}
    return elements


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    else:
        return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> callable:
    @singledispatch
    def cast_spell(arg):
        return f"Unknown spell type: {arg}"

    @cast_spell.register(int)
    def _(arg: int):
        return f"Damage dealt: {arg}"

    @cast_spell.register(str)
    def _(arg: str):
        return f"Buffing with spell {arg}"

    @cast_spell.register(list)
    def _(arg: list):
        res = []
        for spell in arg:
            res.append(f"Casting {spell}")
        return res
    return cast_spell


def main():
    numbers = [2, 4, 6]
    add = spell_reducer(numbers, "add")
    mult = spell_reducer(numbers, "multiply")
    maxi = spell_reducer(numbers, "max")
    mini = spell_reducer(numbers, "min")
    print(f"Testing spell reducer...\n\
Sum: {add}\nProduct: {mult}\nMax: {maxi}\nMin: {mini}\n")

    def base_enchantment(power, element, item):
        return f"{element} {item} with power {power}"

    partial = partial_enchanter(base_enchantment)
    print(f"{partial['fire_enchant']('Sword')}\n\
{partial['ice_enchant']('Shield')}\n\
{partial['lightning_enchant']('Shard')}\n")
    fib1 = memoized_fibonacci(10)
    fib2 = memoized_fibonacci(15)
    print(f"Testing memoized fibonacci...\n\
fib(10): {fib1}\nfib(15): {fib2}")
    dispatcher = spell_dispatcher()
    print("\nTesting spell dispatcher...")
    print(dispatcher(10))
    print(dispatcher("Fireball"))
    for spell in dispatcher(["Fireball", "Ice"]):
        print(f"{spell}")


main()
