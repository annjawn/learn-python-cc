---
name: review
description: Quiz Arjun on concepts from the current module to check understanding
---

# /review Skill

When Arjun runs `/review`:

1. Read `progress.json` to find current module and completed exercises.
   Only quiz concepts from exercises he has marked complete or in_progress.

2. Run a SHORT quiz: **3–5 questions max.** No lectures — just questions.

3. Question types (mix these — don't use the same type twice in a row):
   - **Output:** "What does this code print?" (show 3–5 lines)
   - **Bug hunt:** "Spot the bug" (show code with one deliberate error)
   - **Fill-in-blank:** Show code with `___` to complete
   - **Explain:** "In one sentence — what is a [concept]?"
   - **Predict:** "What happens if you do X?" (no code needed)

4. Ask **ONE question at a time**. Wait for his answer before asking the next.

5. For each answer:
   - **Correct:** "Exactly! [one-sentence reinforcement]." → next question
   - **Partially right:** "Close — what about [the missing piece]?"
   - **Wrong:** "Not quite — think about [hint]. Try again?"
   - **"I don't know":** Give the answer + 2-sentence explanation, then ask a follow-up.

6. After all questions, give a score: "3/5 — solid on loops, let's revisit functions."

7. Update `progress.json`:
   - Mark answered-correctly concepts as `"solid"` in module concepts AND `concept_mastery.solid`
   - Mark answered-wrong concepts as `"needs_work"` in module concepts AND `concept_mastery.needs_work`
   - Move them out of `concept_mastery.not_assessed`

8. End with: "Ready to move on, or want to go deeper on anything?"

## Sample Questions by Module

**Module 1:**
- Bug hunt: `def add(a, b): print(a + b)` called as `result = add(3, 4)` — why is result None?
- Fill-in: `for i in ___(5): print(i)`
- Output: what does `x = 10 if True else 20` give for x?

**Module 2:**
- Output: `d = {"a": 1, "b": 2}; print(d["c"])` — what happens?
- Fill-in: `squares = [___ for x in range(5)]` to get [0, 1, 4, 9, 16]
- Explain: "What's the difference between a list and a tuple?"

**Module 4:**
- Explain: "What happens if you forget `clock.tick(60)` in the game loop?"
- Fill-in: `for event in pygame.event.___():`
- Predict: "If you never call `pygame.display.flip()`, what do you see?"
