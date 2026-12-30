def get_most_common_enemy(enemies_dict):
    most_common_enemy = None
    max_so_far = float("-inf")

    for enemy in enemies_dict:
        if enemies_dict[enemy] > max_so_far:
            max_so_far = enemies_dict[enemy]
            most_common_enemy = enemy
    return most_common_enemy