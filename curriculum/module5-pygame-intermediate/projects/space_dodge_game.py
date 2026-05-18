"""
Mini Project: Space Dodge Game
================================
Build a complete space dodge game using EVERYTHING from Modules 4 and 5.

Requirements:
  ✓ Rocket sprite (player) moves left/right
  ✓ Asteroid sprites fall from above (random speed and position)
  ✓ Score increases every second survived
  ✓ 3 lives — lose one per asteroid hit
  ✓ Sound effect on hit (with try/except fallback)
  ✓ MENU → PLAYING → GAME_OVER state machine
  ✓ Game-over screen shows final score and high score
  ✓ Press SPACE to restart

This is YOUR design. Use all your prior code as reference.
Check your ex05_multiple_levels.py — it has the state machine already!

Run with: uv run python curriculum/module5-pygame-intermediate/projects/space_dodge_game.py
"""

import pygame
import sys
import random

# ------------------------------------------------------------------
# YOUR CONSTANTS HERE
# ------------------------------------------------------------------
WIDTH, HEIGHT = 800, 600
# TODO: define colors, game states, etc.

# ------------------------------------------------------------------
# YOUR CLASSES HERE
# ------------------------------------------------------------------

class Rocket(pygame.sprite.Sprite):
    """The player's rocket ship."""
    # TODO: __init__, update()
    pass


class Asteroid(pygame.sprite.Sprite):
    """A falling asteroid — the enemy."""
    # TODO: __init__, update()
    pass


# ------------------------------------------------------------------
# HELPER FUNCTIONS
# ------------------------------------------------------------------

def draw_text(surface, text, font, color, center):
    """Render centered text."""
    # TODO: implement
    pass


def init_sound():
    """Initialize sound safely."""
    try:
        pygame.mixer.init()
        return True
    except pygame.error:
        return False


# ------------------------------------------------------------------
# MAIN GAME
# ------------------------------------------------------------------

def main():
    pygame.init()
    # TODO: rest of the game here
    pass


main()
