---
name: progress
description: Show current progress, update progress.json, and optionally generate a parent report
---

# /progress Skill

## Student Mode: `/progress`

1. Read `progress.json`.

2. Display a SHORT student-facing summary:

```
=== Your Progress ===
Module:    [N] — [Name]
Week:      [N] of 16
Exercise:  [current_exercise] ([status])
Completed: [N exercises done] / [total in module]
Solid:     [concept list or "none yet"]
Working on:[concept list or "none yet"]
Last session: [date or "not yet"]
Hints used today: [count]
```

3. Ask: "Want me to log today's session? Tell me what you worked on."
   - Take his input, add a session entry to `session_history` in `progress.json`.
   - Update `last_session_date` and `last_activity`.

4. Ask: "Want me to generate a report for your parent? (yes/no)"
   - If yes: follow parent-mode rules from `.claude/rules/parent-mode.md`.
   - Save report to `progress_report_YYYY-MM-DD.md` in project root.
   - Add entry to `parent_reports` array in `progress.json`.

## Parent Mode: `/progress parent`

Skip the student summary entirely.
Go directly to parent report format from `.claude/rules/parent-mode.md`.
Save the report automatically without asking.
Print the filename so Arjun (or parent) can find it.

## Session History Entry Format

```json
{
  "date": "YYYY-MM-DD",
  "week": 1,
  "module": 1,
  "exercises_touched": ["ex01_variables.py"],
  "concepts_reviewed": [],
  "hints_used_this_session": 0,
  "note": "Brief description of what happened this session"
}
```

Append to `session_history` array. Do not overwrite existing entries.
