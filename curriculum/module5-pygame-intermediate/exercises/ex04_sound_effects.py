"""
Exercise 4: Sound Effects
===========================
Objective: Play a sound when the player gets hit, and background music.

NOTE: pygame.mixer can sometimes fail to initialize on macOS.
We always use a try/except when setting up sound. If it fails,
the game continues silently — no crash!

You don't have real audio files yet, so this exercise uses
pygame's built-in beep generator instead.

Run with: uv run python curriculum/module5-pygame-intermediate/exercises/ex04_sound_effects.py
"""

import pygame
import sys
import random
import numpy as np

WIDTH, HEIGHT = 800, 600
BG_COLOR = (15, 15, 30)


def create_beep_sound(frequency=440, duration_ms=200, volume=0.3):
    """
    Creates a simple beep sound using math (no audio file needed).
    Returns a pygame.mixer.Sound object, or None if mixer failed.
    """
    try:
        sample_rate = 44100
        num_samples = int(sample_rate * duration_ms / 1000)
        t = np.linspace(0, duration_ms / 1000, num_samples, False)
        wave = (np.sin(2 * np.pi * frequency * t) * volume * 32767).astype(np.int16)
        stereo = np.column_stack([wave, wave])
        sound = pygame.sndarray.make_sound(stereo)
        return sound
    except Exception:
        return None


def init_sound():
    """Initialize mixer safely. Returns True if successful."""
    # ------------------------------------------------------------------
    # ALWAYS initialize sound with a try/except — it can fail on macOS
    # ------------------------------------------------------------------
    try:
        pygame.mixer.init()
        return True
    except pygame.error:
        print("Sound unavailable — continuing silently.")
        return False


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((74, 158, 255))
        self.original_image = self.image.copy()
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 80))
        self.speed = 5
        self.hit_flash = 0  # frames left of red flash

    def flash_red(self):
        """Flash red for 20 frames."""
        self.hit_flash = 20
        self.image.fill((255, 80, 80))

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]: self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: self.rect.x += self.speed
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

        if self.hit_flash > 0:
            self.hit_flash -= 1
            if self.hit_flash == 0:
                self.image = self.original_image.copy()


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill((255, 74, 110))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - 30)
        self.rect.y = -30
        self.speed = random.randint(3, 7)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()


def main():
    pygame.init()
    sound_enabled = init_sound()

    # ------------------------------------------------------------------
    # TODO: Create sound effects (or set to None if sound_enabled is False)
    # hit_sound = create_beep_sound(220, 150) if sound_enabled else None
    # low_sound = create_beep_sound(110, 300) if sound_enabled else None
    # ------------------------------------------------------------------

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dodge with Sound!")
    clock = pygame.time.Clock()

    player = Player()
    all_sprites = pygame.sprite.Group(player)
    enemies = pygame.sprite.Group()

    lives = 3
    score = 0
    spawn_timer = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        spawn_timer += 1
        if spawn_timer >= 45:
            spawn_timer = 0
            e = Enemy()
            all_sprites.add(e)
            enemies.add(e)

        all_sprites.update()

        hits = pygame.sprite.spritecollide(player, enemies, True)
        if hits and player.hit_flash == 0:
            lives -= 1
            player.flash_red()
            # TODO: play hit_sound if it's not None
            # hit_sound.play()
            if lives <= 0:
                running = False

        score += 1

        screen.fill(BG_COLOR)
        all_sprites.draw(screen)
        pygame.display.set_caption(f"Score: {score//60} | Lives: {lives} | Sound: {'On' if sound_enabled else 'Off'}")
        pygame.display.flip()
        clock.tick(60)

    print(f"Game over! Score: {score//60}")
    pygame.quit()
    sys.exit()


main()

# Challenge: Load a real .wav file from assets/sounds/ and play it.
# pygame.mixer.Sound("assets/sounds/hit.wav")
