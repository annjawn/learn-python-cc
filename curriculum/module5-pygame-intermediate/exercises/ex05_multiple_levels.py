"""
Exercise 5: State Machine — Multiple Game States
==================================================
Objective: Build a game with 3 states: MENU → PLAYING → GAME_OVER.

Open visuals/state_machine_visual.html to see the flow!

A "state machine" is just a variable that tracks which screen/mode you're in.
You switch states based on what happens (start game, player dies, etc.).

Run with: uv run python curriculum/module5-pygame-intermediate/exercises/ex05_multiple_levels.py
"""

import pygame
import sys
import random

WIDTH, HEIGHT = 800, 600
BG_COLOR = (15, 15, 30)

# Game states — just string constants
MENU      = "menu"
PLAYING   = "playing"
GAME_OVER = "game_over"

WHITE  = (255, 255, 255)
BLUE   = (74, 158, 255)
RED    = (255, 74, 110)
MUTED  = (112, 112, 160)
GREEN  = (74, 255, 145)


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 80))
        self.speed = 6

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: self.rect.x += self.speed
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))


class Enemy(pygame.sprite.Sprite):
    def __init__(self, speed_boost=0):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - 30)
        self.rect.y = -30
        self.speed = random.randint(3, 7) + speed_boost

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()


def draw_text(surface, text, font, color, center):
    """Helper: render centered text."""
    rendered = font.render(text, True, color)
    rect = rendered.get_rect(center=center)
    surface.blit(rendered, rect)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge Game")
    clock = pygame.time.Clock()

    font_big   = pygame.font.Font(None, 64)
    font_med   = pygame.font.Font(None, 36)
    font_small = pygame.font.Font(None, 24)

    # ------------------------------------------------------------------
    # Game state and data
    # ------------------------------------------------------------------
    state = MENU
    lives = 3
    score = 0
    high_score = 0
    spawn_timer = 0
    frame_count = 0

    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    player = None

    def start_game():
        nonlocal player, lives, score, spawn_timer, frame_count
        all_sprites.empty()
        enemies.empty()
        player = Player()
        all_sprites.add(player)
        lives = 3
        score = 0
        spawn_timer = 0
        frame_count = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                # ------------------------------------------------------------------
                # TODO: State transitions
                # ------------------------------------------------------------------
                if state == MENU and event.key == pygame.K_SPACE:
                    # TODO: start_game(), then change state to PLAYING
                    pass

                elif state == GAME_OVER and event.key == pygame.K_SPACE:
                    # TODO: start_game(), then change state to PLAYING
                    pass

                elif event.key == pygame.K_ESCAPE:
                    running = False

        # ------------------------------------------------------------------
        # UPDATE (only when playing)
        # ------------------------------------------------------------------
        if state == PLAYING:
            frame_count += 1
            score = frame_count // 60  # score = seconds survived

            spawn_timer += 1
            if spawn_timer >= 40:
                spawn_timer = 0
                speed_boost = score // 10  # gets harder over time
                e = Enemy(speed_boost)
                all_sprites.add(e)
                enemies.add(e)

            all_sprites.update()

            hits = pygame.sprite.spritecollide(player, enemies, True)
            if hits:
                lives -= 1
                if lives <= 0:
                    # TODO: change state to GAME_OVER
                    # TODO: update high_score if score > high_score
                    pass

        # ------------------------------------------------------------------
        # DRAW
        # ------------------------------------------------------------------
        screen.fill(BG_COLOR)

        if state == MENU:
            # TODO: draw the menu screen
            # draw_text(screen, "DODGE!", font_big, BLUE, (WIDTH//2, HEIGHT//3))
            # draw_text(screen, "Press SPACE to start", font_med, WHITE, (WIDTH//2, HEIGHT//2))
            # draw_text(screen, "LEFT / RIGHT to dodge", font_small, MUTED, (WIDTH//2, HEIGHT//2 + 50))
            pass

        elif state == PLAYING:
            all_sprites.draw(screen)
            # TODO: draw score and lives in top corners
            # draw_text(screen, f"Score: {score}", font_med, WHITE, (80, 30))
            # draw_text(screen, f"Lives: {lives}", font_med, WHITE, (WIDTH-80, 30))
            pass

        elif state == GAME_OVER:
            # TODO: draw the game over screen
            # Show score, high score, and "Press SPACE to play again"
            pass

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


main()

# Challenge: Add a level system — every 15 seconds the game announces
# "Level 2!" and enemies get permanently faster.
