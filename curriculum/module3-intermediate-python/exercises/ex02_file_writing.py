"""
Exercise 2: File Writing
========================
Objective: Write and append to files.
You'll add new scores to the high scores file from Exercise 1.

Note: Run ex01_file_reading.py first so the file exists.

Run with: uv run python curriculum/module3-intermediate-python/exercises/ex02_file_writing.py
"""

SCORES_FILE = "high_scores.txt"


# ------------------------------------------------------------------
# PART 1: Write mode — overwrite the file
# Warning: "w" mode REPLACES everything in the file!
# ------------------------------------------------------------------

# TODO: open SCORES_FILE with mode "w"
# TODO: write three lines with new names and scores
# Format: "Name:Score\n"
# TODO: print "Scores saved!"

# Read it back to confirm:
with open(SCORES_FILE, "r") as f:
    print(f.read())


# ------------------------------------------------------------------
# PART 2: Append mode — add without erasing
# "a" mode adds to the END of the file, doesn't overwrite.
# ------------------------------------------------------------------

def add_score(filename, name, score):
    """Appends a new score entry to the file."""
    # TODO: open with mode "a"
    # TODO: write "Name:Score\n"
    # TODO: print "Added score for [name]"
    pass


add_score(SCORES_FILE, "Elena", 4200)
add_score(SCORES_FILE, "Arjun", 5000)

# Read back:
with open(SCORES_FILE, "r") as f:
    print(f.read())


# ------------------------------------------------------------------
# PART 3: Rewrite the whole file with updated data
# Load scores → modify → save back
# ------------------------------------------------------------------

def load_scores(filename):
    """Same as ex01 — loads {name: score} dict."""
    scores = {}
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if line:
                name, score = line.split(":")
                scores[name] = int(score)
    return scores


def save_scores(filename, scores_dict):
    """Saves the entire scores dict back to file."""
    # TODO: open with "w"
    # TODO: for each name/score in the dict, write "Name:Score\n"
    pass


# Add 1000 bonus points to every player, then save:
scores = load_scores(SCORES_FILE)
# TODO: add 1000 to every score in the dict
save_scores(SCORES_FILE, scores)

print("=== SCORES AFTER BONUS ===")
with open(SCORES_FILE, "r") as f:
    print(f.read())


# Challenge: Write a function backup_scores(filename) that creates a copy
# of the file called "high_scores_backup.txt".
# Hint: read one file, write to another.
