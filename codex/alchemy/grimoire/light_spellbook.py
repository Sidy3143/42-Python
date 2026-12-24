from .light_validator import validate_ingredients

def light_spell_allowed_ingredients():
    return ["earth", "air", "fire", "water"]

def light_spell_record(spell_name: str, ingredients: str):
    result = validate_ingredients(ingredients)
    if "- VALID" in result:
        return f"Spell recorded: {spell_name} ({ingredients})"
    return f"Spell rejected: {spell_name} ({ingredients})"
