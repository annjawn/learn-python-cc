"""
Exercise 3: Loops
=================
Objective: Master for loops and while loops through game scenarios.
Build a countdown timer and a damage multiplier table.

Run with: uv run python curriculum/module1-python-refresher/exercises/ex03_loops.py
"""

# ------------------------------------------------------------------
# PART 1: For loop — countdown
# Print a launch countdown from 5 to 1, then "LAUNCH!"
# ------------------------------------------------------------------

print("=== COUNTDOWN ===")
# TODO: use range() to count DOWN from 5 to 1
# Hint: range() can take 3 arguments: start, stop, step
# Print each number, then print "LAUNCH!" after the loop


# ------------------------------------------------------------------
# PART 2: For loop — score multiplier table
# Print a table showing what score * multiplier equals for
# multipliers 1 through 5.
# ------------------------------------------------------------------

base_score = 100
print("\n=== SCORE MULTIPLIER TABLE ===")
print(f"Base score: {base_score}")
print("-" * 25)

# TODO: loop multipliers from 1 to 5
# Each line: "x2 → 200"  (just an example format)


# ------------------------------------------------------------------
# PART 3: While loop — lives system
# The player starts with 3 lives. Each round, ask them to press Enter.
# Each press costs one life. When lives hit 0, game over.
# ------------------------------------------------------------------

lives = 3
print("\n=== LIVES GAME ===")

# TODO: write a while loop that keeps going while lives > 0
# Inside: print how many lives they have left, then ask for input
# After losing all lives, print "GAME OVER"


# ------------------------------------------------------------------
# PART 4: Nested loops — grid
# Print a 4x4 grid of asterisks (*) using nested for loops.
# Each row should be on its own line.
# ------------------------------------------------------------------

print("\n=== GRID ===")
# TODO: nested loops to print:
# * * * *
# * * * *
# * * * *
# * * * *


# Challenge: Modify Part 4 to print a diagonal line instead:
# * . . .
# . * . .
# . . * .
# . . . *
# Hint: think about when the row number equals the column number.
