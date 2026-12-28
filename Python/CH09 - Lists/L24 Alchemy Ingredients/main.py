def check_ingredient_match(recipe, inventory):
    missing_ingredients = []
    counter = 0

    for i in range(len(recipe)):
        if recipe[i] not in inventory:
            counter += 1
            missing_ingredients.append(recipe[i])

    items_have = len(recipe) - counter
    percentage = (items_have / len(recipe)) * 100

    return percentage, missing_ingredients