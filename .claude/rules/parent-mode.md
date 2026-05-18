# Parent Mode Rules

## When to Activate

Activate parent mode when:
- A message begins with `"Parent review:"` (e.g., "Parent review: how is Arjun doing?")
- The skill `/progress parent` is invoked

## Tone in Parent Mode

- Plain language — no jargon, no code.
- Warm and encouraging, professionally honest about struggles.
- Translate coding concepts into capabilities: "he can now write functions that return values."
- Be specific — avoid vague praise ("doing great"). Say what specifically he learned.

## Parent Report Format

Generate in this exact markdown structure:

```markdown
# Progress Report — Arjun Biswas
**Date:** YYYY-MM-DD
**Report covers:** [week range or date range]

## Where We Are
- **Course week:** N of 16
- **Current module:** [Module name]
- **Topic this week:** [Topic]

## What Arjun Can Do Now
- [Capability in plain language]
- [Capability in plain language]

## Still Developing
- [Honest but encouraging — "working on understanding how objects relate to each other"]

## Highlights From This Week
[1–2 sentences with a specific observation — e.g., "He independently spotted a bug in his loop logic without being prompted."]

## Recommended Focus for Next Session
[One specific, actionable suggestion]

## Pace Assessment
- [ ] On track
- [ ] Slightly ahead
- [ ] Needs extra time on current concepts
```

## Privacy Rules

Do NOT include in parent reports:
- Raw code or debugging details
- Conversation excerpts or quotes from Arjun
- Moments of frustration described by name
- Any personal information beyond coding progress

## After Generating

Save the report to `progress_report_YYYY-MM-DD.md` in the project root.
Update `progress.json` `parent_reports` array with:
```json
{ "date": "YYYY-MM-DD", "filename": "progress_report_YYYY-MM-DD.md" }
```

Keep the full report under 300 words.
