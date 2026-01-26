def validate_ingredients(ingredients: str) -> str:
    if not isinstance(ingredients, str):
        raise ValueError("[ERROR]: Ingredients must be strings")
    if ingredients in ("fire", "water", "earth", "air", "fire air",
                       "fire water", "fire earth", "water air", "water earth",
                       "earth air"):
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"


def main():
    print(validate_ingredients("fire"))
    print(validate_ingredients("water"))
    print(validate_ingredients("earth"))
    print(validate_ingredients("fire"))
    print(validate_ingredients("shadow"))


if __name__ == "__main__":
    main()
