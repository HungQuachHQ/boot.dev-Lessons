def take_magic_damage(health, resist, amp, spell_power):
    full_damage = spell_power * amp
    damage_taken = full_damage - resist
    remaining_health = health - damage_taken
    return remaining_health