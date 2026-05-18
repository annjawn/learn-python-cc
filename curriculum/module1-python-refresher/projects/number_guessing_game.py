"""
Mini Project: Number Guessing Game
====================================
Build a complete number guessing game with:
  - A secret random number between 1 and 100
  - A lives system (player gets 7 guesses)
  - "Too high" / "Too low" hints
  - Win and lose messages
  - Score based on how many guesses were left
  - A play-again loop

This is YOUR project — write it from scratch!
The structure below is a suggested outline. You don't have to follow it.

Run with: uv run python curriculum/module1-python-refresher/projects/number_guessing_game.py
"""

import random


def get_secret_number():
    """Returns a random integer between 1 and 100."""
    # TODO: use random.randint()
    pass


def get_player_guess():
    """Asks the player for a guess and returns it as an integer."""
    # TODO: use input(), convert to int, return it
    pass


def check_guess(guess, secret):
    """
    Compares guess to secret.
    Returns: "correct", "too_high", or "too_low"
    """
    # TODO: your logic here
    pass


def calculate_score(lives_remaining):
    """Score is 100 * lives_remaining. Returns the score."""
    # TODO: calculate and return
    pass


def play_game():
    """Runs one full game. Returns True if player wants to play again."""
    # TODO: set up the game (secret number, lives = 7)
    # TODO: main guessing loop
    # TODO: use check_guess() to give hints
    # TODO: at the end: win/lose message + score
    # TODO: ask "Play again? (y/n)" and return True/False
    pass


# ------------------------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------------------------

print("=== NUMBER GUESSING GAME ===")
print("I'm thinking of a number between 1 and 100.")
print("You have 7 guesses. Good luck!")
print()

# TODO: loop that calls play_game() until the player says no
