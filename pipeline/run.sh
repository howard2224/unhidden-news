#!/usr/bin/env bash
# The repo news pipeline driver, run by .github/workflows/news-pipeline.yml.
#   pipeline/run.sh scout     hourly: the scouts read the feed list and save finds, the rules
#                             write the shortlist (top 30), and a picks batch that an AI pushed
#                             to the news-picks branch since the last run is published
#   pipeline/run.sh publish   six-hourly: the same, but it fails loudly when no picks batch has
#                             come in for 7 hours; then build and push the site, the live-page
#                             check, then social
# No AI runs here and no AI key is needed: any AI picks from the shortlist (see PICKS.md).
#   pipeline/run.sh social    hourly: queue posts for newly published stories, post due ones
#   pipeline/run.sh pick      four times a day, ahead of each publish: refresh the shortlist,
#                             then the timed pick step (pipeline/cycle.py): the pick stands as
#                             a step of the repo's own clock, and a turn with the writing
#                             still open fails loudly, named, never skipped in silence.
#                             The cycle report (pipeline/cycle.py report) is appended to
#                             scout, publish and social reports in the shape of record.
# The run state (finds, ids, reports) lives on the pipeline-state branch, so hourly
# runs add no commits to main; only a publish touches main (the picks, then the site).
# Every run writes report.txt on that branch, pass or fail, so the result can be read
# in the repo. The run exits 1 when any step fails or is skipped.
set -uo pipefail
MODE="${1:-scout}"
cd "${NEWS_REPO_DIR:-$(git rev-parse --show-toplevel)}"
git config user.name "Unhidden News pipeline"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
REPORT_TMP="$(mktemp)"
status=0
log() { echo "$*" | tee -a "$REPORT_TMP"; }
step() { # step NAME CMD...: runs CMD, logs its output, returns its exit code
  local name="$1"; shift
  log "== $name"
  "$@" 2>&1 | tee -a "$REPORT_TMP"
  local rc=${PIPESTATUS[0]}
  [ "$rc" -ne 0 ] && log "FAIL: $name exited $rc"
  return "$rc"
}
push_paths() { # push_paths MESSAGE PATH...: commit the paths and push to main, rebasing on new commits
  local msg="$1"; shift
  git add -A -- "$@"
  git diff --cached --quiet && return 0
  git commit -q -m "$msg" || return 1
  for i in 1 2 3 4 5; do
    if git pull -q --rebase origin main && git push -q origin HEAD:main; then return 0; fi
    git rebase --abort 2>/dev/null
    sleep $((i * 10))
  done
  return 1
}

# The state branch, in its own folder.
STATE_DIR="$(mktemp -d)/state"
git worktree prune
trap 'git worktree remove --force "$STATE_DIR" 2>/dev/null' EXIT
if git fetch -q origin "+refs/heads/pipeline-state:refs/remotes/origin/pipeline-state" 2>/dev/null; then
  git worktree add -q -B pipeline-state "$STATE_DIR" origin/pipeline-state
else
  git worktree add -q --detach "$STATE_DIR"
  (cd "$STATE_DIR" && git checkout -q --orphan pipeline-state && git rm -rqf . && \
   echo "Run state of the news pipeline (finds, ids, reports). Written by pipeline/run.sh." > README.md)
fi
[ -d "$STATE_DIR" ] || { echo "FAIL: could not open the pipeline-state branch"; exit 1; }
export NEWS_STATE_DIR="$STATE_DIR"

# The picks branch, read only: an AI writes picks.json there (PICKS.md); the pipeline never pushes it.
PICKS_DIR="$(mktemp -d)/picks"
trap 'git worktree remove --force "$STATE_DIR" 2>/dev/null; git worktree remove --force "$PICKS_DIR" 2>/dev/null' EXIT
if git fetch -q origin "+refs/heads/news-picks:refs/remotes/origin/news-picks" 2>/dev/null; then
  git worktree add -q --detach "$PICKS_DIR" origin/news-picks
else
  mkdir -p "$PICKS_DIR"
fi
export NEWS_PICKS_DIR="$PICKS_DIR"
push_state() { # push_state MESSAGE: commit the state folder and push the pipeline-state branch
  (cd "$STATE_DIR" && git add -A && { git diff --cached --quiet || git commit -q -m "$1"; } && \
   for i in 1 2 3; do git push -q origin HEAD:refs/heads/pipeline-state && exit 0; sleep $((i * 10)); done; exit 1)
}

# Social pre-flight (Will, 2026-12-07): the first step of every publish and social run. It names each
# blocked leg in one BLOCKER line and never stops the run: healthy legs go on.
if [ "$MODE" = "publish" ] || [ "$MODE" = "social" ]; then
  step "social pre-flight (blockers per leg)" python3 pipeline/preflight.py check || log "note: the social pre-flight could not run"
fi

log "News pipeline: $MODE run at $(date -u +%Y-%m-%dT%H:%M:%SZ)"

# Gate Zero (Will's order, 2026-12-07): every run is a REAL WORK order on the gate. The primer (roster,
# desks' skills, handoffs, house rules) is saved first as gate/primer.md on pipeline-state, then the
# run's order is filed. Publishing and social posting run only when that order stands ROUTED in the
# gate ledger (pipeline/gate.py allow); anything else closes them for this run (fail closed).
export GATE_RUN_ID="$MODE-$(date -u +%Y%m%dT%H%M%SZ)-$$"
step "gate: primer (roster and house rules)" python3 pipeline/gate.py primer || status=1
step "gate: file this run as an order" python3 pipeline/gate.py open --mode "$MODE" || status=1
gate_allows() { step "gate: allow $1" python3 pipeline/gate.py allow --step "$1"; }
if [ "$MODE" = "social" ]; then
  if gate_allows social; then
    step "social posting" python3 pipeline/social.py || status=1
  else
    status=1
  fi
else
  step "scouts" python3 pipeline/scout.py || status=1
fi

if [ "$MODE" != "social" ]; then
  step "shortlist (rules only, top 30)" python3 pipeline/pick.py shortlist || status=1
  push_state "Shortlist $(date -u +%Y-%m-%dT%H:%MZ)" || log "note: could not save the shortlist yet"
  step "fast-road scan" python3 pipeline/cycle.py fastcheck || status=1
fi

if [ "$MODE" = "pick" ]; then
  step "the pick step (timed, on the repo's own clock)" python3 pipeline/cycle.py pick || status=1
  step "cycle report" python3 pipeline/cycle.py report || status=1
elif [ "$MODE" != "social" ]; then
  REQUIRE=""
  [ "$MODE" = "publish" ] && REQUIRE="--require"
  if ! gate_allows publish; then
    log "the gate has not allowed publishing this run: no picks entered, nothing built or pushed"
    status=1
  elif step "picks (enter a new batch from the news-picks branch)" python3 pipeline/pick.py apply $REQUIRE; then
    IDS="$(python3 pipeline/pending.py)"
    if [ -n "$IDS" ]; then
      push_state "Picks $IDS entered" || log "note: could not save the run state yet"
      if ! push_paths "News pipeline: picks $IDS entered in the record" build/input/repo-picks.json; then
        log "FAIL: could not push the picks"; status=1; IDS=""
      fi
    fi
    if [ -n "$IDS" ]; then
      published=0
      for attempt in 1 2 3; do
        git fetch -q origin main && git reset -q --hard origin/main
        if ! step "build (admit $IDS)" python3 build/build.py --catch-up "$IDS"; then
          status=1; break
        fi
        git add -A
        if git diff --cached --quiet; then
          log "FAIL: the build changed nothing on the site"; status=1; break
        fi
        git commit -q -m "News pipeline: publish $IDS"
        if git push -q origin HEAD:main; then published=1; break; fi
        log "push raced another commit (attempt $attempt); rebuilding on the new main"
        sleep 15
      done
      if [ "$published" = 1 ]; then
        log "== published to main"
        if [ -n "${GH_TOKEN:-}" ] && [ -n "${GITHUB_REPOSITORY:-}" ]; then
          gh api -X POST "repos/$GITHUB_REPOSITORY/pages/builds" >/dev/null 2>&1 \
            && log "asked GitHub Pages to build" || log "note: the Pages build request was not accepted; the push itself starts one"
        fi
        step "live-page check" python3 pipeline/check_live.py || status=1
        if gate_allows social; then
          step "social posting" python3 pipeline/social.py || status=1
        else
          status=1
        fi
      elif [ "$status" = 0 ]; then
        log "FAIL: the publish never reached main"; status=1
      fi
    fi
  else
    status=1
  fi
  step "cycle report" python3 pipeline/cycle.py report || status=1
fi

if [ "$MODE" = "social" ]; then
  step "cycle report" python3 pipeline/cycle.py report || status=1
fi

step "gate: record the run under its order (gate/runs.jsonl)" python3 pipeline/gate.py close --mode "$MODE" --status "$status" \
  || log "note: the gate record was not written this run"
[ "$status" = 0 ] && log "RESULT: PASS" || log "RESULT: FAIL"
# Missed-post alarm (Will, 2026-12-07): an enabled leg that posted 0 is a MISSED POST, put at the TOP
# of the run report, never a footnote.
if [ "$MODE" = "publish" ] || [ "$MODE" = "social" ]; then
  step "missed-post alarm" python3 pipeline/preflight.py missed || true
  BANNER="$(python3 pipeline/preflight.py banner 2>/dev/null || true)"
  if [ -n "$BANNER" ]; then
    { echo "$BANNER"; echo; cat "$REPORT_TMP"; } > "$REPORT_TMP.top" && mv "$REPORT_TMP.top" "$REPORT_TMP"
  fi
fi
cp "$REPORT_TMP" "$STATE_DIR/report.txt"
cp "$REPORT_TMP" "$STATE_DIR/report-$MODE.txt"
# The machine-readable handoff for the next AI (AGENTS.md): last run, what's next, what's blocked.
# Written into the state checkout so the push below saves it. It never changes the run's result.
step "handoff state (handoff.json)" python3 pipeline/handoff.py write --mode "$MODE" --status "$status" \
  || log "note: handoff.json was not written this run"
push_state "$MODE run report ($( [ "$status" = 0 ] && echo pass || echo FAIL ))" \
  || { echo "FAIL: could not push the run report"; status=1; }
exit "$status"
