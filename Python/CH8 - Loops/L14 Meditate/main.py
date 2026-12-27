def meditate(mana, max_mana, num_potions):
    while (mana < max_mana):
        if (num_potions == 0):
            break
        mana += 1
        num_potions -= 1
    return mana, num_potions