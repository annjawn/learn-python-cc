---
name: visualize
description: Generate an interactive HTML visualization for a concept Arjun is studying
---

# /visualize Skill

When Arjun runs `/visualize [concept]`:

1. Identify the concept from his argument or from context (current module/exercise).

2. Match to the visualization table in `.claude/rules/visualization.md`.

3. Generate a **self-contained HTML file** following these rules:
   - Inline CSS only (no external stylesheets)
   - Inline JavaScript only (no CDN, no external scripts)
   - Dark background: `#1a1a2e`
   - Color scheme: blue=indices, green=values, orange=keys, red=errors/collisions
   - Interactive: hover states, click-to-animate where useful
   - Caption at the top: "This shows: [concept name]"
   - Works completely offline

4. Save the file to the correct path from `.claude/rules/visualization.md`.
   - If the module's `visuals/` folder doesn't exist: save to `sandbox/visual_[concept].html`

5. Tell Arjun:
   > "Open `[path/filename.html]` in your browser — try clicking/hovering on the elements."

6. Ask: "Which part of this is still confusing?"

## What Makes a Good Visual

- **Lists:** numbered boxes in a row, each box clickable to show index + value info card
- **Dicts:** two-column layout of key → value pairs, hover highlights the pair
- **Game loop:** SVG flowchart with an animated dot traveling the loop path; "Step" button
- **Collision:** two draggable colored rectangles; overlap zone turns red automatically
- **OOP:** left side = blueprint (class), right side = two objects with their own attribute values
- **State machine:** circle nodes connected by arrows, click a node to "activate" it

All visuals should feel like something from a cool game tutorial — not a textbook.
