"""
Final Game Project
==================
This is YOUR game. Build it here.

Before writing any code:
  1. Complete planning/game_design_doc.md
  2. Complete planning/pseudocode.md

Then come back here and start building.

Run with: uv run python curriculum/module6-final-project/game/main.py

References (your own work!):
  - space_dodge_game.py  ← game loop, sprites, state machine
  - ex05_multiple_levels.py ← state machine skeleton
  - ex03_oop_basics.py   ← class and object pattern
"""

import pygame
import sys

# TODO: Build your game here.
# Start simple — get a window open first.

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("My Game")  # Change this to your game name!
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((15, 15, 30))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()
