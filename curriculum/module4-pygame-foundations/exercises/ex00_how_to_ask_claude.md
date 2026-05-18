# Reflection: How to Ask Claude — Module 4

**Read before your first Pygame exercise.**

---

## The Game Loop Mental Model

Before touching any code, think about this:

When you play a game, what's happening "under the hood" every single frame?

Write it out in plain English. Something like:
- "The game checks if I pressed a key"
- "It moves stuff"
- "It draws everything"
- "It does it again"

You're basically describing the Pygame game loop. Hold that mental model while you work through the exercises.

Then type `/visualize game loop` and compare your mental model to the diagram.

---

## Debugging Games Is Different

When your Pygame code breaks, it often:
- Crashes immediately (easy — there's an error message)
- Opens a blank window (harder — you have to reason about what's missing)
- Works but looks wrong (hardest — your logic is off)

**How to ask for help on a blank window:**
"My Pygame window opens but it's just black. I have the event loop set up and I'm calling `pygame.display.flip()`. Here's my code: [paste]. I think the drawing call might be in the wrong place?"

Specific. Shows what you tried. Points to a hypothesis.

---

## The uv add pygame Gate

When you get to Module 4, you'll need to install Pygame. This requires parent approval.
Just ask — it's a normal part of the course. Claude will handle the request.

---

Ready? Open `ex01_pygame_window.py`.
