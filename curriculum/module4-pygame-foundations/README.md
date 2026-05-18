# Module 4: Pygame Foundations

**Weeks 9–11** | 5 exercises + 1 mini project + 2 HTML visualizations

## FIRST: Install Pygame

Before anything else, run this in your terminal:

```bash
uv add pygame
```

Then verify it works:
```bash
uv run python -c "import pygame; print(pygame.version.ver)"
```

## BEFORE WRITING ANY CODE: Open the Game Loop Visualization

```
curriculum/module4-pygame-foundations/visuals/game_loop_visual.html
```

Open it in your browser and study it. Every Pygame game you'll ever write follows that loop.

## Exercises

| File | What You'll Build |
|------|-------------------|
| `ex01_window_setup.py` | A window that stays open until you close it |
| `ex02_drawing_shapes.py` | A game scene with sky, ground, and a player shape |
| `ex03_game_loop.py` | A proper loop with FPS cap and frame counter |
| `ex04_keyboard_events.py` | Background color changes with key presses |
| `ex05_moving_object.py` | A square that moves with WASD, bounces off edges |

## Mini Project

**`bouncing_ball.py`** — A circle that:
- Bounces around the window
- Changes color on each bounce
- Tracks and displays the bounce count on screen
- Uses `pygame.font` for text display

## Skills You'll Have After This Module

- Open a Pygame window and keep it open
- Use the game loop (init → events → update → draw → tick)
- Draw rectangles and circles with colors
- Handle keyboard events
- Move an object with velocity
- Cap the frame rate with a Clock

## How to Run

```bash
uv run python curriculum/module4-pygame-foundations/exercises/ex01_window_setup.py
```

## The Game Loop (memorize this shape)

```python
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE: move things, check collisions
    # DRAW: fill background, draw everything
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```
