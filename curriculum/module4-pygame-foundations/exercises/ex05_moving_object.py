"""
Exercise 5: Moving an Object
==============================
Objective: Move a square around the screen with WASD keys.
The square should bounce off the window edges (not disappear).

This uses pygame.key.get_pressed() — different from KEYDOWN events!
  KEYDOWN fires once per press.
  get_pressed() tells you what's held down RIGHT NOW every frame.

Run with: uv run python curriculum/module4-pygame-foundations/exercises/ex05_moving_object.py
"""

import pygame
import sys

WIDTH, HEIGHT = 800, 600
BG_COLOR      = (15, 15, 30)
PLAYER_COLOR  = (74, 158, 255)
PLAYER_SIZE   = 40
SPEED         = 5  # pixels per frame


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("WASD to move — bounce off edges!")
    clock = pygame.time.Clock()

    # ------------------------------------------------------------------
    # Player position — start in the center of the screen
    # ------------------------------------------------------------------
    # TODO: player_x = WIDTH // 2
    # TODO: player_y = HEIGHT // 2

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # ------------------------------------------------------------------
        # UPDATE: Read keys and move the player
        # pygame.key.get_pressed() returns a dict of every key's state
        # keys[pygame.K_w] is True if W is held, False if not
        # ------------------------------------------------------------------
        keys = pygame.key.get_pressed()

        # TODO: if keys[pygame.K_w]: player_y -= SPEED  (move up)
        # TODO: if keys[pygame.K_s]: player_y += SPEED  (move down)
        # TODO: if keys[pygame.K_a]: player_x -= SPEED  (move left)
        # TODO: if keys[pygame.K_d]: player_x += SPEED  (move right)

        # ------------------------------------------------------------------
        # BOUNDARY CHECK: Keep the player inside the window
        # The player rect goes from player_x to player_x + PLAYER_SIZE
        # So the right edge is player_x + PLAYER_SIZE
        # ------------------------------------------------------------------
        # TODO: if player_x < 0: player_x = 0
        # TODO: if player_x + PLAYER_SIZE > WIDTH: player_x = WIDTH - PLAYER_SIZE
        # TODO: same for y-axis

        # ------------------------------------------------------------------
        # DRAW
        # ------------------------------------------------------------------
        screen.fill(BG_COLOR)

        # TODO: draw the player rectangle
        # pygame.draw.rect(screen, PLAYER_COLOR, (player_x, player_y, PLAYER_SIZE, PLAYER_SIZE))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()

# Challenge: Instead of stopping at the edges, make the square
# TELEPORT to the opposite edge — like Pac-Man wrapping around the screen.
# (Replace the boundary clamp with wrapping math.)
