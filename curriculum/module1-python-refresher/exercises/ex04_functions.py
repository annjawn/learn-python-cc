"""
Exercise 4: Functions
=====================
Objective: Write functions that accept parameters and RETURN values.
You'll build a damage calculator used in a text-based game.

Key question to keep asking yourself: should this function RETURN the
value, or just PRINT it? (They are different things!)

Run with: uv run python curriculum/module1-python-refresher/exercises/ex04_functions.py
"""

# ------------------------------------------------------------------
# PART 1: Basic function with return
# Write a function that calculates total damage.
# ------------------------------------------------------------------

def calculate_damage(base_damage, multiplier):
    """Returns the total damage dealt."""
    total = 0  # TODO: calculate base_damage * multiplier instead of 0
    return total  # TODO: make sure you return the result (don't just print)


# Test it — these lines should print 50 and 150
print(calculate_damage(10, 5))
print(calculate_damage(30, 5))


# ------------------------------------------------------------------
# PART 2: Function with a default parameter
# Sometimes the player doesn't have a multiplier — default it to 1.
# ------------------------------------------------------------------

def calculate_damage_v2(base_damage, multiplier=1):
    """Returns damage. multiplier defaults to 1 if not provided."""
    total = 0  # TODO: same math as Part 1
    return total


# These should work without error:
print(calculate_damage_v2(50))       # uses default multiplier of 1
print(calculate_damage_v2(50, 3))   # uses multiplier 3


# ------------------------------------------------------------------
# PART 3: Function that returns multiple values
# Return both the damage AND whether it's a "critical hit" (damage > 100).
# ------------------------------------------------------------------

def attack(base_damage, multiplier):
    """Returns (total_damage, is_critical_hit)."""
    total = 0         # TODO: compute damage
    is_crit = False   # TODO: True if total > 100, else False
    return total, is_crit  # returning two values as a tuple


damage, crit = attack(40, 3)
print(f"Damage: {damage}, Critical: {crit}")


# ------------------------------------------------------------------
# PART 4: Using your functions together
# Simulate a 3-round battle. Each round, call attack() and print what
# happened. Keep a running total of damage dealt.
# ------------------------------------------------------------------

total_damage = 0
print("\n=== BATTLE SIMULATION ===")

# TODO: loop 3 times
# Each round: call attack() with whatever numbers you choose
# Print "Round N: dealt X damage" (and "CRITICAL!" if it was a crit)
# Add the round damage to total_damage

print(f"\nTotal damage dealt: {total_damage}")


# Challenge: Write a function heal(current_hp, heal_amount, max_hp)
# that returns new HP after healing, but NEVER goes above max_hp.
