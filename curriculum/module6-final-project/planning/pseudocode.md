# Pseudocode Plan

**Write this BEFORE writing Python.**
Pseudocode is just your game logic in plain English — no syntax required.
This forces you to think about the problem before the code.

---

## Game Loop (fill this in)

```
WHILE game is running:
    handle events:
        [what events do you listen for?]
        [e.g., if player presses LEFT ARROW: move player left]

    update:
        [what moves or changes every frame?]
        [e.g., move enemies down by their speed]
        [e.g., check if player collides with any enemy]

    draw:
        [what order do you draw things?]
        [e.g., fill background, draw enemies, draw player, draw score]
```

---

## Player System

```
Player starts at:
    position: [x, y]
    speed: [how many pixels per frame]
    lives: [how many]

Player can:
    - [action 1, e.g., move left and right]
    - [action 2, e.g., shoot a bullet]

When player is hit:
    - [what happens? e.g., lose 1 life]
    - [what changes? e.g., brief flash, invincibility frames]
```

---

## [Your Second System Here — e.g., Enemy System]

```
Enemies spawn:
    [how often?]
    [where on screen?]

Enemies move:
    [how?]

When enemy goes off screen:
    [what happens?]
```

---

## [Your Third System Here — e.g., Score System]

```
Score starts at: [value]
Score increases when: [condition]
High score is saved: [how?]
```

---

## State Machine

```
States: MENU → PLAYING → GAME_OVER → (back to MENU)

In MENU:
    Show: [what?]
    Transition to PLAYING when: [what key/event?]

In PLAYING:
    Transition to GAME_OVER when: [what condition?]

In GAME_OVER:
    Show: [what?]
    Transition to MENU when: [what key?]
```
