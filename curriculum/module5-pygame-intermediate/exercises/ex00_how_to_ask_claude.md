# Reflection: How to Ask Claude — Module 5

**Read before starting sprites and collision.**

---

## You've Come Far

Stop for a second and think about what you could do before this course vs. now.

Tell Claude: what's the thing you're most surprised you can do now?

(Claude will log it. Your future self will enjoy reading it.)

---

## Sprites Are Just OOP in a Game

If `class Player` was confusing in Module 3, here's the connection:
- A `pygame.sprite.Sprite` is just a class with special game powers.
- Everything you learned about `self` applies here.

Before asking any sprite question, ask `/visualize OOP` to refresh your memory.

---

## How to Debug Collision

Collision bugs are almost always one of:
1. The rect is wrong (not matching the image)
2. The sprite groups aren't set up right
3. The collision check is in the wrong place in the game loop

When you hit a collision bug, tell Claude:
- Which of those three you've already ruled out
- What you expected to happen vs. what actually happened

---

## Module 5 Is Where It Gets Real

You're close to building an actual game. Don't rush.
Every exercise in Module 5 builds directly into Module 6.

If something doesn't make sense — ask. Don't skip it.

---

Ready? Open `ex01_sprites.py`.
