def remove_duplicates(spells):
    # Solution 1: Convert the list to a set and convert the set back to a list
    # unique_spells = set(spells)
    # unique_spells = list(unique_spells)
    # return unique_spells

    # Solution 2: Create a set to track the spells that have been seen. Create a list to store the unique spells.
    # Iterate over the original list. If the spell is not in the set, add it to the set and the unique spells list.
    tracked_spells = set()
    unique_spells = []

    for spell in spells:
        if spell not in tracked_spells:
            tracked_spells.add(spell)
            unique_spells.append(spell)
    return unique_spells