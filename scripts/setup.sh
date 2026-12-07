#!/usr/bin/env bash
# One-command setup for any AI taking over Unhidden News (AGENTS.md).
#   bash scripts/setup.sh
# It installs the one dependency (Pillow), runs the preflight (config files, branches, social
# lanes; social lanes with no secrets are SKIP, never FAIL), runs every offline test in
# pipeline/tests, and prints the handoff: last run, what is next, what is blocked.
# It changes nothing in the repo and pushes nothing. Exit 1 when preflight or a test fails.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)" || exit 1
status=0

echo "== 1. Dependency: Pillow"
if python3 -c "import PIL" 2>/dev/null; then
  echo "OK: Pillow is installed"
else
  pip install --quiet pillow 2>/dev/null || pip install --quiet --user pillow 2>/dev/null \
    || echo "WARN: could not install Pillow; the build's image checks need it: pip install pillow"
fi

echo "== 2. Preflight"
python3 pipeline/handoff.py preflight || status=1

echo "== 3. Offline tests (pipeline/tests)"
if PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s pipeline/tests 2>&1 | grep -E "^(Ran |OK|FAILED)"; then
  :
fi
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s pipeline/tests >/dev/null 2>&1 || status=1

echo "== 4. Handoff (where the operation left off)"
python3 pipeline/handoff.py status

echo
if [ "$status" = 0 ]; then
  echo "SETUP: PASS. Next: do what NEXT says above. Full instructions: AGENTS.md"
else
  echo "SETUP: FAIL. Fix the FAIL lines above, then run bash scripts/setup.sh again."
fi
exit "$status"
