"""
Exercise 2: Drawing Shapes
===========================
Objective: Draw a simple game scene using rectangles and circles.
Colors in Pygame are (R, G, B) tuples — you learned those in Module 2!

Run with: uv run python curriculum/module4-pygame-foundations/exercises/ex02_drawing_shapes.py
"""

import pygame
import sys

WIDTH, HEIGHT = 800, 600

# Colors (R, G, B)
SKY_BLUE    = (100, 160, 230)
GRASS_GREEN = (60, 140, 60)
BROWN       = (120, 80, 40)
WHITE       = (255, 255, 255)
YELLOW      = (255, 220, 50)
RED         = (200, 50, 50)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Drawing Shapes")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # ------------------------------------------------------------------
        # DRAW YOUR SCENE BELOW
        # Note: drawing order matters — things drawn later appear ON TOP
        # ------------------------------------------------------------------

        # TODO 1: Fill the sky (whole background)
        # screen.fill(SKY_BLUE)

        # TODO 2: Draw the ground (a green rectangle at the bottom)
        # pygame.draw.rect(screen, color, (x, y, width, height))
        # The ground should span the full width, about 150px tall at the bottom

        # TODO 3: Draw the sun (a yellow circle in the top-right)
        # pygame.draw.circle(screen, color, (center_x, center_y), radius)

        # TODO 4: Draw a tree trunk (a brown rectangle)

        # TODO 5: Draw tree leaves (a green circle on top of the trunk)

        # TODO 6: Draw a player character (a red rectangle)
        # Put them somewhere on the ground

        pygame.display.flip()

    pygame.quit()
    sys.exit()


main()

# Challenge: Draw a simple house — a rectangle for the walls
# and a triangle for the roof.
# Hint: pygame.draw.polygon(screen, color, [(x1,y1), (x2,y2), (x3,y3)])
