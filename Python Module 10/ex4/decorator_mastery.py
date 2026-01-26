from functools import wraps
import time


def spell_timer(func: callable) -> callable:
    @wraps(func)
    def cast():
        print(f"Casting {func.__name__}")
        start = time.time()
        result = func()
        end = time.time()
        duration = end - start
        print(f"Spell completed in {duration} seconds")
        return result
    return cast


def power_validator(min_power: int) -> callable:
    def validator(func: callable):
        @wraps(func)
        def action(*args, **kwargs):
            if "power" in kwargs:
                power = kwargs["power"]
            else:
                power = args[-1]
            if power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return action
    return validator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func: callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt < max_attempts:
                        print(f"{e}, retrying... \
(attempt {attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        valid = True
        for letter in name:
            if not (letter.isalpha() or letter.isspace()):
                valid = False
                break
        if valid:
            return True
        return False

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Casting {spell_name} with {power} power"


def main():
    def fireball():
        res = "Result: Fireball cast!"
        return res

    print("Testing spell timer...")
    fun = spell_timer(fireball)
    print(fun())

    def cast_spell(power):
        return f"Spell cast with {power} power"

    decorator = power_validator(10)
    cast_spell = decorator(cast_spell)
    print("\nTesting power_validator...")
    print(cast_spell(15))
    print(cast_spell(5))

    def fireball(power):
        if power < 10:
            raise ValueError("Boom! Spell failed")
        return f"Fireball cast with {power} power"

    decorated_fireball = retry_spell(3)(fireball)
    print("\nTesting retry_spell...")
    print(decorated_fireball(5))
    print(decorated_fireball(10))
    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("Al"))
    print(MageGuild.validate_mage_name("    "))
    print(MageGuild.validate_mage_name("Merlin 3"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Fireball", 5))


main()
