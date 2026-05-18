#!/bin/bash
# Run ONCE as parent after initial setup: bash protect.sh
# Makes critical course infrastructure files read-only at OS level.
# Exercise files stay writable so Arjun can do his work.

set -e

echo "Protecting course infrastructure files..."

# CLAUDE.md and top-level course files
chmod 444 CLAUDE.md 2>/dev/null && echo "  ✓ CLAUDE.md" || echo "  ! CLAUDE.md not found"
chmod 444 course/index.html 2>/dev/null && echo "  ✓ course/index.html" || echo "  ! course/index.html not found"

# All .claude/ rule, skill, and agent markdown files
find .claude/ -name "*.md" -exec chmod 444 {} \; 2>/dev/null
echo "  ✓ .claude/**/*.md"

# settings.json (Claude's permission list — Arjun must not modify this)
chmod 444 .claude/settings.json 2>/dev/null && echo "  ✓ .claude/settings.json" || echo "  ! .claude/settings.json not found"

# All module README files
find curriculum/ -name "README.md" -exec chmod 444 {} \; 2>/dev/null
echo "  ✓ curriculum/**/README.md"

# All visualization HTML files
find curriculum/ -type d -name "visuals" | while read dir; do
  chmod 444 "$dir"/*.html 2>/dev/null || true
done
echo "  ✓ curriculum/**/visuals/*.html"

# Install pre-commit hook (blocks commits to protected files)
if [ -d ".git" ]; then
  cp protect-hook.sh .git/hooks/pre-commit
  chmod +x .git/hooks/pre-commit
  echo "  ✓ .git/hooks/pre-commit installed"
else
  echo "  ! No .git directory found — skipping pre-commit hook"
fi

echo ""
echo "Done. Verify with: ls -la CLAUDE.md .claude/settings.json"
echo "Exercise files in curriculum/**/exercises/ are still writable."
echo ""
echo "To undo protection on a single file (as parent):"
echo "  chmod 644 CLAUDE.md"
