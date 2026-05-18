"""
Exercise 1: The Sprite Class
==============================
Objective: Build a Player class that extends pygame.sprite.Sprite.

A Sprite is just a game object with two required attributes:
  self.image — the Surface (picture) for the sprite
  self.rect  — the rectangle that says WHERE it is on screen

Pygame draws sprites by using self.rect to position self.image.

Run with: uv run python curriculum/module5-pygame-intermediate/exercises/ex01_sprite_class.py
"""

import pygame
import sys

WIDTH, HEIGHT = 800, 600
BG_COLOR = (15, 15, 30)


class Player(pygame.sprite.Sprite):
    """A player sprite that can move with WASD."""

    def __init__(self):
        # ------------------------------------------------------------------
        # STEP 1: Always call the parent __init__ first!
        # ------------------------------------------------------------------
        super().__init__()

        # ------------------------------------------------------------------
        # STEP 2: Set up self.image (what the sprite looks like)
        # For now, use a solid color rectangle.
        # ------------------------------------------------------------------
        # TODO: self.image = pygame.Surface((40, 40))
        # TODO: self.image.fill((74, 158, 255))  ← blue color

        # ------------------------------------------------------------------
        # STEP 3: Set up self.rect (where the sprite is on screen)
        # get_rect() creates a Rect from the image's size.
        # ------------------------------------------------------------------
        # TODO: self.rect = self.image.get_rect()
        # TODO: self.rect.center = (WIDTH // 2, HEIGHT // 2)  ← start in center

        self.speed = 5

    def update(self):
        """Called every frame — handle movement here."""
        keys = pygame.key.get_pressed()

        # TODO: move self.rect.x and self.rect.y based on WASD keys
        # Hint: self.rect.x -= self.speed  ← moves left

        # TODO: clamp to screen boundaries so the sprite can't leave
        # self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sprite — WASD to move")
    clock = pygame.time.Clock()

    # Create the player sprite
    player = Player()

    # Put it in a sprite group (even if it's alone — good habit)
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # UPDATE: call update() on all sprites in the group
        all_sprites.update()

        # DRAW
        screen.fill(BG_COLOR)
        # all_sprites.draw(screen) draws every sprite in the group
        all_sprites.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()

# Challenge: Change self.image to be a circle instead of a rectangle.
# Hint: pygame.draw.circle(self.image, color, center, radius)
# But first, make the Surface transparent: self.image.set_colorkey((0,0,0))
