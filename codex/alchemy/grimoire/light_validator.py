def validate_ingredients(ingredients: str):
    allowed = ["earth", "air", "fire", "water"]

    for ingredient in allowed:
        if ingredient in ingredients:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
