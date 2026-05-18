"""
Exercise 2: Sprite Groups
===========================
Objective: Manage multiple sprites using a Group.
Groups let you update() and draw() EVERY sprite with ONE line of code.

Run with: uv run python curriculum/module5-pygame-intermediate/exercises/ex02_sprite_groups.py
"""

import pygame
import sys
import random

WIDTH, HEIGHT = 800, 600
BG_COLOR = (15, 15, 30)


class Enemy(pygame.sprite.Sprite):
    """An enemy that falls from the top of the screen."""

    def __init__(self):
        super().__init__()

        # TODO: self.image = pygame.Surface((30, 30))
        # TODO: self.image.fill((255, 74, 110))  ← red color

        # TODO: self.rect = self.image.get_rect()
        # Spawn at a random x position at the top of the screen:
        # TODO: self.rect.x = random.randint(0, WIDTH - 30)
        # TODO: self.rect.y = -30  ← start just off the top

        # TODO: self.speed = random.randint(2, 5)  ← random falling speed

    def update(self):
        """Move down every frame. Remove self when off screen."""
        # TODO: self.rect.y += self.speed
        # TODO: if self.rect.top > HEIGHT: self.kill()  ← removes from all groups


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sprite Groups — enemies raining down")
    clock = pygame.time.Clock()

    # ------------------------------------------------------------------
    # Create groups
    # ------------------------------------------------------------------
    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()  # we'll use this for collision in ex03

    # Spawn 5 enemies to start
    for _ in range(5):
        enemy = Enemy()
        all_sprites.add(enemy)
        enemies.add(enemy)

    spawn_timer = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Spawn a new enemy every 60 frames (1 second at 60 FPS)
        spawn_timer += 1
        if spawn_timer >= 60:
            spawn_timer = 0
            new_enemy = Enemy()
            all_sprites.add(new_enemy)
            enemies.add(new_enemy)

        # UPDATE — one line updates ALL sprites in the group
        all_sprites.update()

        # DRAW
        screen.fill(BG_COLOR)
        # One line draws ALL sprites in the group:
        all_sprites.draw(screen)

        # Show enemy count in title
        pygame.display.set_caption(f"Enemies alive: {len(enemies)}")

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()

# Challenge: Add a Player sprite (from ex01) to the scene too.
# Put the player in all_sprites but NOT in enemies.
