"""
Exercise 5: List Comprehensions
=================================
Objective: Learn to write list comprehensions — a compact way to
build a new list by transforming or filtering another list.

Rule: first write it the long way (for loop), then rewrite as a comprehension.

Run with: uv run python curriculum/module2-data-structures/exercises/ex05_comprehensions.py
"""

# ------------------------------------------------------------------
# PART 1: Basic transformation
# Create a list of squared numbers [0, 1, 4, 9, 16, 25] from range(6)
# ------------------------------------------------------------------

# Long way first:
squares_loop = []
for n in range(6):
    pass  # TODO: calculate n squared, append to squares_loop

# Now the comprehension:
squares_comp = []  # TODO: replace [] with [n**2 for n in range(6)]

print("Loop:", squares_loop)
print("Comprehension:", squares_comp)
# They should be identical!


# ------------------------------------------------------------------
# PART 2: Filtering with a condition
# From a list of scores, keep only scores >= 50 (passing scores)
# ------------------------------------------------------------------

scores = [88, 42, 95, 31, 76, 50, 19, 64]

# Long way:
passing_loop = []
# TODO: for loop version

# Comprehension:
passing_comp = []  # TODO: [x for x in scores if x >= 50]

print("\nPassing scores:", passing_comp)


# ------------------------------------------------------------------
# PART 3: Transform AND filter
# From scores, get the DOUBLED value of all scores above 50
# ------------------------------------------------------------------

# TODO: one-line comprehension: [score*2 for score in scores if score > 50]
doubled_high = []  # TODO: [score*2 for score in scores if score > 50]

print("Doubled high scores:", doubled_high)


# ------------------------------------------------------------------
# PART 4: Comprehensions with dicts (game use case)
# ------------------------------------------------------------------

players = [
    {"name": "Arjun", "hp": 30,  "max_hp": 100},
    {"name": "Zara",  "hp": 90,  "max_hp": 70},
    {"name": "Marcus","hp": 10,  "max_hp": 90},
]

# TODO: build a list of NAMES of players who need healing (hp < 50)
needs_healing = []  # TODO: [p["name"] for p in players if p["hp"] < 50]

print("\nNeeds healing:", needs_healing)


# ------------------------------------------------------------------
# PART 5: Dict comprehension (bonus)
# Build a dict: {name: hp} for all players
# ------------------------------------------------------------------

hp_lookup = {}  # TODO: {player["name"]: player["hp"] for player in players}

print("\nHP lookup:", hp_lookup)
# Now you can do: hp_lookup["Arjun"] → 30


# Challenge: Write a comprehension that creates a list of strings:
# ["Arjun: 30/100 HP", "Zara: 90/70 HP", "Marcus: 10/90 HP"]
