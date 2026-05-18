# Module 5: Pygame Intermediate

**Weeks 12–14** | 5 exercises + 1 mini project + 2 HTML visualizations

## What This Module Covers

Professional game structure. The sprite system, collision detection, sound, and a proper state machine. By the end you'll have a real dodge game with lives, a score, and a game-over screen.

## BEFORE STARTING: Open These Visualizations

1. `visuals/collision_visual.html` — see how rect-based collision works
2. `visuals/state_machine_visual.html` — understand MENU → PLAYING → GAME OVER

## Exercises

| File | What You'll Build |
|------|-------------------|
| `ex01_sprite_class.py` | A Player class that subclasses `pygame.sprite.Sprite` |
| `ex02_sprite_groups.py` | Multiple Enemy sprites managed by a Group |
| `ex03_collision_detection.py` | Player-enemy collision with `spritecollide()` |
| `ex04_sound_effects.py` | Sound on collision, background music |
| `ex05_multiple_levels.py` | MENU → PLAYING → GAME_OVER state machine |

## Mini Project

**`space_dodge_game.py`** — A vertical scroller where:
- Rocket sprite (player) dodges incoming asteroid sprites
- Score increments every second you survive
- 3 lives — lose one each time an asteroid hits
- Sound plays on each hit
- Game-over screen shows final score
- Press SPACE to restart

## Skills You'll Have After This Module

- Subclass `pygame.sprite.Sprite`
- Use `pygame.sprite.Group` to manage many sprites
- Detect collisions with `spritecollide()`
- Play sound effects with `pygame.mixer.Sound`
- Build a game state machine

## How to Run

```bash
uv run python curriculum/module5-pygame-intermediate/exercises/ex01_sprite_class.py
```

## The Sprite Pattern (memorize this)

```python
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill((74, 158, 255))
        self.rect = self.image.get_rect()
        self.rect.center = (400, 300)

    def update(self):
        # Move, check boundaries, etc.
        pass
```
