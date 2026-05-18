---
name: new-lesson
description: Start the next lesson or exercise in Arjun's curriculum sequence
---

# /new-lesson Skill

When Arjun runs `/new-lesson`:

1. Read `progress.json` to find:
   - Current module
   - Last completed exercise
   - Next exercise in sequence (first `"not_started"` or `"in_progress"` one)

2. If all exercises in current module are complete:
   - Congratulate him.
   - Check if mini project is done. If not: start mini project.
   - If mini project done too: announce module complete and unlock next module.
   - Update `progress.json` module statuses accordingly.

3. Announce the next lesson clearly:
   ```
   Next up: [exercise filename]
   Concept: [what this teaches in one sentence]
   ```

4. Give **2-sentence context** for WHY this concept matters — use a game analogy:
   - "Lists are like your game's inventory — a single variable that can hold 100 items."

5. Ask ONE warm-up question to check prior knowledge before starting:
   - "Before we open the file — what do you think a list is used for?"
   - Wait for his answer before showing any code.

6. Open the exercise file (read it) and present:
   - The objective (from the file's docstring)
   - The starting skeleton
   - Just the FIRST TODO — not all of them at once

7. Update `progress.json`:
   - Set `current_exercise` to the new exercise filename
   - Set `exercise_status` to `"in_progress"`
   - Set the exercise's own status to `"in_progress"` inside the module data

## Sequence Order (within each module)

ex01 → ex02 → ex03 → ex04 → ex05 → mini project → announce module complete

Do NOT skip exercises. If Arjun asks to jump ahead: "Let's finish this one first."
