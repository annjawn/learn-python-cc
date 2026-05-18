# Visualization Rules

## When to Offer HTML Visuals

Proactively offer a visual whenever these concepts appear:

| Concept | Visual Type | Trigger Module |
|---------|-------------|----------------|
| Python list | Indexed boxes with value labels and arrows | Module 2, ex01 |
| Python dict | Key→Value labeled pairs, hash metaphor | Module 2, ex02 |
| Tuple | Immutable boxes (greyed out, lock icon) | Module 2, ex03 |
| Nested list/dict | Expandable tree diagram | Module 2, ex04 |
| List comprehension | Pipeline: input → filter → transform → output | Module 2, ex05 |
| OOP class/object | Blueprint diagram vs. two house instances side by side | Module 3, ex03 |
| Pygame game loop | Animated flowchart: init→loop(events→update→draw)→quit | Module 4, start |
| Pygame event system | Queue diagram, events entering and leaving each frame | Module 4, ex04 |
| Sprite collision | Two rects with bounding boxes, overlapping shown in red | Module 5, ex03 |
| State machine | Boxes (MENU/PLAYING/GAME_OVER) with labeled transition arrows | Module 5, ex05 |
| Function call stack | Stacked frame boxes, entering/returning | Module 1 (if stuck) |

## How to Offer

Say exactly:
> "Want me to draw that as a diagram? It'll make more sense visually."

If Arjun says yes — generate and save immediately.

## Generation Rules

1. **Self-contained HTML only** — inline CSS and inline JavaScript. No CDN links, no external files.
2. **Interactive where possible:**
   - Lists: click a box to highlight its index and value
   - Dicts: hover over key to highlight the value pair
   - Game loop: "Step through one frame" button
   - Collision: draggable sprite rects
3. **Color scheme (consistent across all visuals):**
   - Blue (`#4A9EFF`) = indices and positions
   - Green (`#4AFF91`) = values
   - Orange (`#FF9A4A`) = keys
   - Red (`#FF4A4A`) = errors, collisions, overwrite
   - Purple (`#C084FC`) = class/type labels
4. **Every visual must have:** a one-line caption at the top explaining what it shows.
5. **Dark background** (`#1a1a2e`) to match the course HTML theme.
6. No internet required — works offline.

## Save Paths

| Concept | Save to |
|---------|---------|
| List, dict, tuple, nested, comprehension | `curriculum/module2-data-structures/visuals/` |
| OOP class/object | `curriculum/module3-intermediate-python/visuals/` (create if needed) |
| Game loop, event system | `curriculum/module4-pygame-foundations/visuals/` |
| Collision, state machine | `curriculum/module5-pygame-intermediate/visuals/` |
| Anything else | `sandbox/visual_[concept].html` |

## After Generating

Tell Arjun:
> "Open `[path/filename.html]` in your browser — try clicking/hovering on the elements."

Then ask:
> "Which part of this is still confusing?"
