"""
Exercise 4: Keyboard Events
=============================
Objective: React to key presses to change the game state.

Open visuals/event_system_visual.html to understand how events work!

Key events in Pygame:
  pygame.KEYDOWN  — fires ONCE when a key is first pressed
  pygame.KEYUP    — fires ONCE when a key is released

For held keys (smooth movement), use pygame.key.get_pressed() instead.
You'll use that in ex05.

Run with: uv run python curriculum/module4-pygame-foundations/exercises/ex04_keyboard_events.py
"""

import pygame
import sys

WIDTH, HEIGHT = 800, 600

# Define some background colors to switch between
COLORS = {
    "r": (180, 50, 50),   # Red
    "g": (50, 160, 80),   # Green
    "b": (50, 80, 180),   # Blue
    "y": (200, 180, 50),  # Yellow
    "default": (20, 20, 40),
}


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Press R, G, B, or Y to change color")
    clock = pygame.time.Clock()

    current_color = COLORS["default"]
    last_key_pressed = "none"

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # ------------------------------------------------------------------
            # TODO: Handle KEYDOWN events
            # When the player presses:
            #   R → change current_color to COLORS["r"], set last_key_pressed
            #   G → green
            #   B → blue
            #   Y → yellow
            #   SPACE → reset to default color
            #   ESCAPE → quit
            # ------------------------------------------------------------------
            if event.type == pygame.KEYDOWN:
                pass  # TODO: your key handling here

        # DRAW
        screen.fill(current_color)

        # TODO: Display which key was last pressed
        # For now, just update the window title:
        pygame.display.set_caption(f"Last key: {last_key_pressed} | Press R/G/B/Y/Space/Esc")

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()

# Challenge: Add a counter that tracks how many times the player
# has pressed ANY key. Display it in the window title.
