"""
Exercise 2: Conditionals
========================
Objective: Build a game difficulty selector.
Based on the player's score, the game picks Easy, Medium, or Hard mode.
Then check if they can afford a special item.

Run with: uv run python curriculum/module1-python-refresher/exercises/ex02_conditionals.py
"""

# ------------------------------------------------------------------
# PART 1: Difficulty selector
# Rules:
#   score < 100         → "Easy"
#   100 <= score < 500  → "Medium"
#   score >= 500        → "Hard"
# ------------------------------------------------------------------

score = 350  # Change this number to test different outcomes

# TODO: write the if/elif/else chain to print the difficulty
# Example output: "Score: 350 → Difficulty: Medium"


# ------------------------------------------------------------------
# PART 2: Item shop check
# The player wants to buy a "Power Shield" that costs 200 gold.
# They have some gold. Can they afford it?
# ------------------------------------------------------------------

player_gold = 150
item_cost = 200

# TODO: if they can afford it, print "You bought the Power Shield!"
# If not, print how much more gold they need.
# Hint: subtraction is useful here.


# ------------------------------------------------------------------
# PART 3: Multiple conditions
# A player can enter the boss room only if:
#   - their level is 5 or higher  AND
#   - they have a key (boolean)
# ------------------------------------------------------------------

player_level = 4
has_key = True

# TODO: check both conditions with 'and'
# Print "Boss room unlocked!" or explain exactly what they're missing.


# ------------------------------------------------------------------
# PART 4: User input version
# Ask the user to type in a score, then run Part 1 again with it.
# Remember: input() always returns a string — you'll need to convert it.
# ------------------------------------------------------------------

user_score = input("\nEnter your score: ")
# TODO: convert user_score to an integer
# TODO: run the same difficulty check from Part 1


# Challenge: What happens if the user types "abc" instead of a number?
# (You don't need to fix it yet — just observe what Python does.)
