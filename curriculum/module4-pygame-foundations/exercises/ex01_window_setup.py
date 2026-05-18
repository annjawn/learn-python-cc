"""
Exercise 1: Window Setup
========================
Objective: Open a Pygame window that stays open until you close it.
This is the "Hello World" of game development.

Run with: uv run python curriculum/module4-pygame-foundations/exercises/ex01_window_setup.py
"""

import pygame
import sys


def main():
    # ------------------------------------------------------------------
    # STEP 1: Initialize Pygame
    # This must be the first thing you call before using anything else.
    # ------------------------------------------------------------------
    # TODO: call pygame.init()

    # ------------------------------------------------------------------
    # STEP 2: Create the window (the "surface" you draw on)
    # pygame.display.set_mode() takes a tuple: (width, height)
    # ------------------------------------------------------------------
    WIDTH = 800
    HEIGHT = 600
    # TODO: create the screen with pygame.display.set_mode((WIDTH, HEIGHT))
    # TODO: set the window title with pygame.display.set_caption("My First Window")

    # ------------------------------------------------------------------
    # STEP 3: The game loop
    # A game loop runs forever until the player closes the window.
    # Every "frame" it handles events and redraws the screen.
    # ------------------------------------------------------------------
    running = True

    while running:
        # EVENTS: check what the player did
        for event in pygame.event.get():
            # TODO: if event.type == pygame.QUIT: set running to False

            pass  # Remove this pass when you add your code

        # DRAW: fill the screen with a color (so it's not black by default)
        # TODO: screen.fill((30, 30, 50))  ← R, G, B values 0-255

        # DISPLAY: show everything we drew
        # TODO: pygame.display.flip()

    # ------------------------------------------------------------------
    # STEP 4: Clean up when the loop ends
    # ------------------------------------------------------------------
    # TODO: pygame.quit()
    # TODO: sys.exit()


main()

# Challenge: Add an ESC key to also quit the game.
# Hint: in the events loop, check if event.type == pygame.KEYDOWN
# and event.key == pygame.K_ESCAPE
