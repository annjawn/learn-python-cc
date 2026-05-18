"""
Exercise 1: File Reading
========================
Objective: Read data from a text file and parse it into usable Python data.
You'll work with a "high scores" file.

First, the file will be created for you. Then you read it.

Run with: uv run python curriculum/module3-intermediate-python/exercises/ex01_file_reading.py
"""

import os

# We'll work with this file (in the same folder as this script)
SCORES_FILE = "high_scores.txt"

# ------------------------------------------------------------------
# SETUP: Create the scores file (run this once — it's done for you)
# ------------------------------------------------------------------

def create_sample_file():
    """Creates a sample high scores file if it doesn't exist."""
    if not os.path.exists(SCORES_FILE):
        with open(SCORES_FILE, "w") as f:
            f.write("Arjun:1500\n")
            f.write("Zara:2200\n")
            f.write("Marcus:980\n")
            f.write("Priya:3100\n")
        print(f"Created {SCORES_FILE}")

create_sample_file()


# ------------------------------------------------------------------
# PART 1: Read the whole file as one string
# ------------------------------------------------------------------

# TODO: use 'with open(SCORES_FILE, "r") as f:' to open the file
# TODO: read the entire contents with f.read()
# TODO: print the raw contents


# ------------------------------------------------------------------
# PART 2: Read line by line
# ------------------------------------------------------------------

# TODO: open the file again
# TODO: use f.readlines() to get a list of lines
# TODO: print how many lines there are
# TODO: print the first line and the last line


# ------------------------------------------------------------------
# PART 3: Parse the data
# Each line is "Name:Score" — split it into a name and a number.
# ------------------------------------------------------------------

def load_scores(filename):
    """
    Reads the scores file and returns a dict: {"Name": score_int, ...}
    """
    scores = {}
    # TODO: open and read the file
    # TODO: for each line:
    #   - strip() the newline off the end
    #   - split on ":" to get [name, score_str]
    #   - convert score_str to int
    #   - add to the scores dict
    # TODO: return scores
    pass


scores = load_scores(SCORES_FILE)
print("\n=== HIGH SCORES ===")
# TODO: print each name and score from the returned dict


# ------------------------------------------------------------------
# PART 4: Find the top scorer
# ------------------------------------------------------------------

# TODO: find the name with the highest score
# Hint: use max() with a key= argument, or loop through the dict
# Print: "Top scorer: Priya with 3100 points"


# Challenge: Read the file and print the scores in SORTED order
# (highest to lowest). Format: "1. Priya — 3100"
