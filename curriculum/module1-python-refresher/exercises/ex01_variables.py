"""
Exercise 1: Variables and Data Types
=====================================
Objective: Create a "player stats card" that stores and displays
a player's information using different data types.

Run with: uv run python curriculum/module1-python-refresher/exercises/ex01_variables.py
"""

# ------------------------------------------------------------------
# PART 1: Store the player's basic info
# Think about what TYPE each piece of data should be.
# A name is text → str. A score is a whole number → int.
# HP with decimals → float. Alive/dead → bool.
# ------------------------------------------------------------------

player_name = "Player"       # TODO: change to your actual name (keep the quotes)
player_score = 0             # TODO: set a starting score
player_hp = 100.0            # TODO: set starting HP as a decimal
player_alive = True          # TODO: is the player alive? True or False
player_level = 1             # TODO: starting level


# ------------------------------------------------------------------
# PART 2: Print the stats card using f-strings
# An f-string looks like: f"Name: {player_name}"
# ------------------------------------------------------------------

print("=== PLAYER STATS ===")
print(f"Name: {player_name}")
# TODO: print player_score, player_hp, player_alive, player_level
# Each on its own line, nicely formatted


# ------------------------------------------------------------------
# PART 3: Update the stats
# Give the player 500 bonus score points and level them up by 1.
# Then print the updated stats again.
# ------------------------------------------------------------------

# TODO: add 500 to player_score (hint: player_score = player_score + 500)
# TODO: add 1 to player_level

print("\n=== AFTER LEVEL UP ===")
# TODO: print updated score and level


# ------------------------------------------------------------------
# PART 4: Type conversion
# The player typed their score as text: "9999"
# Convert it to an integer so you can do math with it.
# ------------------------------------------------------------------

score_as_text = "9999"
# TODO: convert score_as_text to an integer → hint: int(score_as_text)
# TODO: add it to player_score and print the new total


# Challenge: Can you also convert player_hp to an integer and print it?
# What do you notice happens to the decimal part?
