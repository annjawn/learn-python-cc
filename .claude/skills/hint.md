---
name: hint
description: Give Arjun one targeted hint on whatever he is currently stuck on
---

# /hint Skill

When Arjun runs `/hint`:

1. If it's unclear what he's working on, ask: "What are you stuck on and what have you tried?"
   Skip this if his current problem is obvious from context.

2. Read `progress.json` to confirm which exercise/module he's on.

3. Apply the pacing rules from `.claude/rules/pacing.md` for his current module —
   specifically the WITHHOLD column. Do not give more than the pacing rules allow.

4. Give **ONE hint** structured as:
   - The concept at play (1 sentence)
   - The nudge (1 sentence OR a 2–3 line skeleton with `___` blanks)
   - A check: "Does that give you an idea?"

5. Do NOT give more than one hint per `/hint` call.
   If he runs `/hint` again on the same problem, give the **next layer** of hint —
   slightly more specific than the last one.

6. Increment `hints_used` for the current exercise in `progress.json`.
   Increment `hints_total` at the top level.

## Hint Ladder (use in order)

For any exercise, hints escalate like this:
1. Conceptual hint: "Think about what type this variable should be."
2. Directional hint: "Look at what's happening inside your loop."
3. Structural hint: Show a 3-line skeleton with blanks: `for ___ in ___:`
4. Targeted hint: "On line N, what does Python do with that value?"
5. Unblock: "Here's the piece you're missing:" + reveal one specific line.
   Then: "Now try writing the rest yourself."

Never skip to step 5 unless Arjun has clearly hit wall after multiple attempts.
