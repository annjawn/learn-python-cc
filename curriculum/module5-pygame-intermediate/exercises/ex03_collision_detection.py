"""
Exercise 3: Collision Detection
=================================
Objective: Detect when the player sprite touches an enemy sprite.

Open visuals/collision_visual.html to understand rect-based collision!

pygame.sprite.spritecollide(sprite, group, dokill) returns a list of
sprites from 'group' that are touching 'sprite'.
  dokill=True  → immediately removes the colliding sprites
  dokill=False → just returns them, you decide what to do

Run with: uv run python curriculum/module5-pygame-intermediate/exercises/ex03_collision_detection.py
"""

import pygame
import sys
import random

WIDTH, HEIGHT = 800, 600
BG_COLOR = (15, 15, 30)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((74, 158, 255))
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT - 80)
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill((255, 74, 110))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - 30)
        self.rect.y = -30
        self.speed = random.randint(2, 6)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Arrow keys to dodge — LEFT/RIGHT")
    clock = pygame.time.Clock()

    player = Player()
    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    all_sprites.add(player)

    # TODO: lives = 3
    score = 0
    spawn_timer = 0
    frame_count = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        spawn_timer += 1
        if spawn_timer >= 50:
            spawn_timer = 0
            e = Enemy()
            all_sprites.add(e)
            enemies.add(e)

        frame_count += 1
        if frame_count % 60 == 0:
            score += 1

        all_sprites.update()

        # ------------------------------------------------------------------
        # COLLISION CHECK
        # ------------------------------------------------------------------
        # TODO: hits = pygame.sprite.spritecollide(player, enemies, True)
        # (dokill=True removes the enemy from all groups when hit)
        #
        # TODO: if hits:
        #   - reduce lives by len(hits)
        #   - flash the player color (change image fill to red briefly)
        #   - if lives <= 0: running = False

        # DRAW
        screen.fill(BG_COLOR)
        all_sprites.draw(screen)

        # TODO: update title to show lives and score
        pygame.display.set_caption(f"Score: {score} | Lives: {0}")

        pygame.display.flip()
        clock.tick(60)

    print(f"Game over! Final score: {score}")
    pygame.quit()
    sys.exit()


main()

# Challenge: Instead of killing the enemy on hit, make the player
# briefly flash red and become invincible for 60 frames after a hit.
# (This is called "invincibility frames" — a very common game mechanic!)
