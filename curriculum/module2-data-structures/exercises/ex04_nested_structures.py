"""
Exercise 4: Nested Data Structures
====================================
Objective: Work with lists of dicts — the most common real-world
data structure. Think of it like a table: each row is a dict,
and all the rows are in a list.

BEFORE STARTING: open visuals/nested_visual.html in your browser!

Run with: uv run python curriculum/module2-data-structures/exercises/ex04_nested_structures.py
"""

# ------------------------------------------------------------------
# PART 1: A team roster — list of player dicts
# ------------------------------------------------------------------

team = [
    {"name": "Arjun",   "class": "Warrior", "hp": 120, "attack": 30, "alive": True},
    {"name": "Zara",    "class": "Mage",    "hp": 70,  "attack": 55, "alive": True},
    {"name": "Marcus",  "class": "Rogue",   "hp": 90,  "attack": 40, "alive": True},
    {"name": "Priya",   "class": "Healer",  "hp": 80,  "attack": 15, "alive": True},
]

# TODO: print the name of the first player (team[0]["name"])
# TODO: print the attack stat of the third player
# TODO: print how many players are on the team


# ------------------------------------------------------------------
# PART 2: Loop through the roster
# ------------------------------------------------------------------

print("=== TEAM ROSTER ===")
# TODO: loop through team and print each player's name, class, and hp
# Format: "Arjun (Warrior) — HP: 120"


# ------------------------------------------------------------------
# PART 3: Find and update
# ------------------------------------------------------------------

# TODO: Find all players with hp < 85 and print "X needs healing!"
# TODO: The Mage takes 40 damage — update her hp in the list


# ------------------------------------------------------------------
# PART 4: Build nested data dynamically
# ------------------------------------------------------------------

def create_player(name, player_class, hp, attack):
    """Returns a new player dict."""
    # TODO: build and return the dict
    pass


# TODO: create a new player called "Elara" class "Archer" hp=95 attack=45
# TODO: add them to the team using .append()
# TODO: print the updated roster


# ------------------------------------------------------------------
# PART 5: Sorting nested data
# ------------------------------------------------------------------

# TODO: sort the team by attack (highest first) and print the sorted order
# Hint: sorted() with a key= argument. You'll need a lambda:
#   key=lambda player: player["attack"]


# Challenge: Write a function get_strongest(team) that returns the
# dict of the player with the highest attack stat.
