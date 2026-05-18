"""
Exercise 3: The Game Loop with FPS Cap
========================================
Objective: Add a Clock to cap your game at 60 frames per second.
Without a clock, your game runs as fast as the CPU allows — that's bad.
With clock.tick(60), it runs at a consistent 60 FPS on any machine.

Also: display the current FPS in the window title bar.

Run with: uv run python curriculum/module4-pygame-foundations/exercises/ex03_game_loop.py
"""

import pygame
import sys

WIDTH, HEIGHT = 800, 600
BG_COLOR = (20, 20, 40)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))

    # ------------------------------------------------------------------
    # STEP 1: Create the Clock
    # The clock keeps track of how fast each frame is running.
    # ------------------------------------------------------------------
    # TODO: clock = pygame.time.Clock()

    frame_count = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # ------------------------------------------------------------------
        # STEP 2: Count frames
        # ------------------------------------------------------------------
        # TODO: increment frame_count by 1

        # ------------------------------------------------------------------
        # STEP 3: Update window title with FPS every 30 frames
        # clock.get_fps() returns the current FPS as a float
        # ------------------------------------------------------------------
        if frame_count % 30 == 0:
            # TODO: fps = clock.get_fps()
            # TODO: pygame.display.set_caption(f"Game — FPS: {fps:.0f}")
            pass

        # DRAW
        screen.fill(BG_COLOR)

        # Draw a simple frame counter on screen using text
        # (We'll learn proper font rendering in the mini project)
        pygame.display.flip()

        # ------------------------------------------------------------------
        # STEP 4: Cap the frame rate
        # This is the LAST thing in your loop — it makes the loop sleep
        # just long enough to stay at 60 FPS.
        # ------------------------------------------------------------------
        # TODO: clock.tick(60)

    pygame.quit()
    sys.exit()


main()

# Challenge: Try clock.tick(10) instead of 60 — notice how slow it feels?
# Then try clock.tick(120). Does it feel snappier?
# This is why FPS matters in games.
