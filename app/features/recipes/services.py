def parse_ingredients(ingredients):
    return [item.strip().lower() for item in ingredients.split(",") if item.strip()]


def recipe_matches(recipe, ingredients):
    if not ingredients:
        return True
    available = parse_ingredients(ingredients)
    return any(item in (recipe.ingredients or "").lower() for item in available)
