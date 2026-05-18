"""
Exercise 2: Dictionaries
========================
Objective: Build a player stats system using a dictionary.
A dict is like a labeled box — you look things up by name, not by position.

BEFORE STARTING: open visuals/dict_visual.html in your browser!

Run with: uv run python curriculum/module2-data-structures/exercises/ex02_dictionaries.py
"""

# ------------------------------------------------------------------
# PART 1: Create and access
# ------------------------------------------------------------------

player = {
    "name": "Arjun",
    "hp": 100,
    "attack": 25,
    "defense": 10,
    "gold": 200,
}

# TODO: print the player's name using the "name" key
# TODO: print the player's hp
# TODO: print all the keys in the dict
# TODO: print all the values in the dict


# ------------------------------------------------------------------
# PART 2: Modify values
# ------------------------------------------------------------------

# TODO: the player takes 30 damage — update their hp
# TODO: the player finds 50 gold — update their gold
# TODO: add a new key "level" with value 1
# TODO: print the updated player dict


# ------------------------------------------------------------------
# PART 3: Safe access with .get()
# ------------------------------------------------------------------

# What happens if you try player["mana"]? Try it and see.
# Now use .get() to safely access a key that might not exist:

# TODO: use .get() to get "mana" with a default of 0
# TODO: use .get() to get "name" with a default of "Unknown"
# Which one uses the default and which uses the actual value?


# ------------------------------------------------------------------
# PART 4: Loop through a dict
# ------------------------------------------------------------------

print("\n=== PLAYER STATS ===")
# TODO: use .items() to loop through and print each stat
# Output: "hp: 70" (or whatever the current value is)


# ------------------------------------------------------------------
# PART 5: Functions that use dicts
# ------------------------------------------------------------------

def apply_damage(player_dict, damage):
    """Reduces the player's hp by damage. Returns updated dict."""
    # TODO: update player_dict["hp"]
    # TODO: return the dict
    pass


def can_afford(player_dict, item_cost):
    """Returns True if the player has enough gold."""
    # TODO: compare player_dict["gold"] to item_cost
    pass


# Test them:
player = apply_damage(player, 15)
print(f"\nHP after damage: {player['hp']}")
print(f"Can afford item costing 100? {can_afford(player, 100)}")
print(f"Can afford item costing 500? {can_afford(player, 500)}")


# Challenge: Write a function level_up(player_dict) that:
#   - Increases level by 1
#   - Increases attack by 5 and defense by 3
#   - Prints "Level up! Now level X"
#   - Returns the updated dict
