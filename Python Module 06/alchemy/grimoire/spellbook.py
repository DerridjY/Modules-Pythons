def record_spell(spell_name: str, ingredients: str) -> str:
    from .validator import validate_ingredients as val
    if val(ingredients) == f"{ingredients} - VALID":
        return f"Spell recorded: {spell_name} ({val(ingredients)})"
    else:
        return f"Spell rejected: {spell_name} ({val(ingredients)})"


def main():
    print(record_spell("sucre", "fire air"))


if __name__ == "__main__":
    main()
