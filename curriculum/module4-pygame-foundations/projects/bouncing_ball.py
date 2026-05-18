"""
Mini Project: Bouncing Ball
=============================
Build a ball that bounces around the screen and:
  - Reverses direction when it hits any wall
  - Changes to a random color on each bounce
  - Tracks and displays the total bounce count using pygame.font
  - Shows current FPS in the title bar

This is your first "real" game — design it yourself!

Run with: uv run python curriculum/module4-pygame-foundations/projects/bouncing_ball.py
"""

import pygame
import sys
import random

WIDTH, HEIGHT = 800, 600
BALL_RADIUS   = 20
BG_COLOR      = (10, 10, 25)


def random_color():
    """Returns a random bright color as (R, G, B)."""
    # TODO: return a tuple of 3 random values between 50 and 255
    pass


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bouncing Ball")
    clock = pygame.time.Clock()

    # TODO: set up font — pygame.font.Font(None, 36) gives a default font size 36

    # Ball position — start in the center
    ball_x = WIDTH // 2
    ball_y = HEIGHT // 2

    # Ball velocity — how far it moves each frame
    # TODO: vel_x = 4  (try different speeds later)
    # TODO: vel_y = 3

    # TODO: ball_color = random_color()
    # TODO: bounce_count = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # UPDATE
        # TODO: move ball_x and ball_y by vel_x and vel_y

        # TODO: bounce off left and right walls
        # If ball hits left edge (ball_x - BALL_RADIUS < 0):
        #   reverse vel_x, change color, increment bounce_count
        # If ball hits right edge (ball_x + BALL_RADIUS > WIDTH):
        #   same

        # TODO: bounce off top and bottom walls (same logic with ball_y and HEIGHT)

        # DRAW
        screen.fill(BG_COLOR)

        # TODO: draw the ball: pygame.draw.circle(screen, ball_color, (ball_x, ball_y), BALL_RADIUS)

        # TODO: render the bounce count text
        # text = font.render(f"Bounces: {bounce_count}", True, (255, 255, 255))
        # screen.blit(text, (20, 20))

        # TODO: update title with FPS
        pygame.display.set_caption(f"Bouncing Ball — Bounces: {0} — FPS: {clock.get_fps():.0f}")

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()
