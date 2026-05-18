#!/bin/bash
# Git pre-commit hook — blocks commits that modify protected files.
# Installed to .git/hooks/pre-commit by protect.sh

PROTECTED_PATTERNS=(
  "^CLAUDE\.md$"
  "^\.claude/"
  "^course/"
  "^curriculum/.*/README\.md$"
  "^curriculum/.*/visuals/.*\.html$"
  "^protect\.sh$"
  "^protect-hook\.sh$"
  "^CODEOWNERS$"
)

STAGED_FILES=$(git diff --cached --name-only)

for pattern in "${PROTECTED_PATTERNS[@]}"; do
  MATCHES=$(echo "$STAGED_FILES" | grep -E "$pattern" || true)
  if [ -n "$MATCHES" ]; then
    echo "ERROR: Blocked commit — protected file modified:"
    echo "$MATCHES" | sed 's/^/  /'
    echo ""
    echo "These files are part of course infrastructure."
    echo "Ask a parent to make this change manually."
    exit 1
  fi
done

exit 0
