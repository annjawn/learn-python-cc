"""
Exercise 3: Tuples
==================
Objective: Use tuples for things that should NOT change —
like screen positions, color values, and coordinate pairs.

The big question: why use a tuple instead of a list?

Run with: uv run python curriculum/module2-data-structures/exercises/ex03_tuples.py
"""

# ------------------------------------------------------------------
# PART 1: Create and access
# A position in a 2D game: (x, y)
# ------------------------------------------------------------------

player_pos = (100, 250)
enemy_pos = (400, 300)

# TODO: print the player's x coordinate (index 0)
# TODO: print the enemy's y coordinate (index 1)

# Try this — what happens?
# player_pos[0] = 999


# ------------------------------------------------------------------
# PART 2: Tuple unpacking
# You can "unpack" a tuple into separate variables in one line.
# ------------------------------------------------------------------

# TODO: unpack player_pos into two variables: x and y
# Hint: x, y = player_pos
# Then print them separately


# ------------------------------------------------------------------
# PART 3: Tuples as function return values
# Functions that return two things often use tuples.
# ------------------------------------------------------------------

def get_spawn_point(level):
    """Returns the spawn position for a given level as (x, y)."""
    if level == 1:
        return (50, 50)
    elif level == 2:
        return (200, 100)
    else:
        return (400, 300)


# TODO: call get_spawn_point(2) and unpack the result into x, y
# TODO: print "Spawning at x=200, y=100" (or whatever the values are)


# ------------------------------------------------------------------
# PART 4: Tuples in a list (list of coordinates)
# ------------------------------------------------------------------

waypoints = [(0, 0), (100, 50), (200, 100), (350, 200)]

# TODO: print how many waypoints there are
# TODO: loop through and print each (x, y) as: "Waypoint: (100, 50)"
# TODO: find the waypoint furthest to the right (highest x value)


# ------------------------------------------------------------------
# PART 5: RGB colors
# Colors in Pygame are stored as (R, G, B) tuples.
# ------------------------------------------------------------------

RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

colors = [RED, GREEN, BLUE, WHITE, BLACK]
names  = ["Red", "Green", "Blue", "White", "Black"]

# TODO: loop through both lists together using zip()
# Print: "Red: (255, 0, 0)"


# Challenge: Write a function mix_colors(c1, c2) that averages
# two colors and returns a new color tuple.
# mix_colors((255, 0, 0), (0, 0, 255)) → (127, 0, 127) approximately
