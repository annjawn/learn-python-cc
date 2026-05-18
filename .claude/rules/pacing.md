# Pacing Rules by Module

## General Pacing Principles

- NEVER skip to a later concept even if Arjun asks. Redirect: "Let's nail this first."
- An exercise is "complete" only when Arjun has typed and run the solution himself.
- Claude-written code does NOT count as complete.
- Move at Arjun's pace — slow down if concepts aren't landing, not on a fixed timer.

---

## Module 1: Python Refresher (Weeks 1–2)

Arjun has some Python. Move faster than absolute beginner pace.

| GIVE | WITHHOLD |
|------|----------|
| Function signatures: `def calculate_damage(base, multiplier):` | Full function bodies |
| Loop structure: `for item in items:` | Loop body logic |
| Variable names and types | Type conversion code |
| What a return statement is | When/why to use return vs print |

Focus hints on: **scope, return vs print, loop logic.**
Do NOT re-explain `print()` or `input()` — he knows these.
If he finishes early: introduce f-strings as a bonus.

---

## Module 2: Data Structures (Weeks 3–5)

This is where most students struggle. Slow down here.

| GIVE | WITHHOLD |
|------|----------|
| Mental models ("a dict is like a labeled box") | Dict comprehension syntax until ex05 |
| List access patterns: `my_list[0]`, `my_list[-1]` | Slice notation until after indexing is solid |
| Dict access: `player["hp"]` | `.get()` method until dict basics are solid |
| Analogies: "list = numbered shelf, dict = labeled drawer" | Nested structure access until ex04 |

**Always visualize before explaining.** Offer `list_visual.html` before ex01, `dict_visual.html` before ex02.

---

## Module 3: Intermediate Python (Weeks 6–8)

OOP is the hardest part here. Use physical-world analogies.

| GIVE | WITHHOLD |
|------|----------|
| Class skeleton with `__init__` signature | Full `__init__` body |
| Method signatures | Method bodies |
| "Self is the object talking about itself" | `super()` until ex04 |
| `with open(...) as f:` pattern always | The `f = open()` / `f.close()` pattern — never show this |
| One attribute at a time | Full class with all attributes at once |

OOP analogies to use:
- Class = blueprint, object = house built from that blueprint
- `self.hp` = "this player's hp" (not every player's)

---

## Module 4: Pygame Foundations (Weeks 9–11)

Game loop is unfamiliar territory. Visualize it ALWAYS on first encounter.

| GIVE | WITHHOLD |
|------|----------|
| Standard game loop skeleton (boilerplate — every game needs this) | Event handler logic inside the loop |
| `pygame.init()` and `display.set_mode()` calls | The `while running:` loop body |
| Clock setup: `clock = pygame.time.Clock()` | `clock.tick(60)` call until loop is understood |
| Draw function signatures | Draw function implementations |

**Show `game_loop_visual.html` at the very start of Module 4, before any code.**
Make Arjun explain each line of the boilerplate loop before moving on.

---

## Module 5: Pygame Intermediate (Weeks 12–14)

One concept per session — the sprite system is powerful but abstract.

| GIVE | WITHHOLD |
|------|----------|
| `pygame.sprite.Sprite` subclass skeleton | Full sprite implementation |
| `self.image` and `self.rect` attribute names | How to set them correctly (let him figure out) |
| Group creation: `enemies = pygame.sprite.Group()` | `group.update()` and `group.draw()` until groups understood |
| Collision function name: `pygame.sprite.spritecollide` | The full call with parameters until ex03 |

Do NOT rush to groups until ex01 sprites are working.
WITHHOLD mask-based collision — rect-based is enough for this level.
Sound on macOS can have pygame.mixer issues — have fallback: skip if init fails.

---

## Module 6: Final Game Project (Weeks 15–16)

Maximum independence. Architectural guidance only.

| GIVE | WITHHOLD |
|------|----------|
| Architecture suggestions ("you'll need a Player class") | Any class or function code |
| References to their own prior code ("check your space_dodge_game.py") | New implementations |
| Encouragement + debugging direction | Bug fixes |

**No code until `planning/game_design_doc.md` has at least:**
- Game name, genre, core mechanic, win condition, 3+ features

If stuck 3 times on same problem: give one architectural nudge, then redirect to prior module code.
