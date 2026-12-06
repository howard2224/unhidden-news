#!/usr/bin/env bash
# The repo news pipeline driver, run by .github/workflows/news-pipeline.yml.
#   pipeline/run.sh scout     hourly: the scouts read the feed list and save finds
#   pipeline/run.sh publish   six-hourly: scouts, then rules + AI pick, record,
#                             build and push the site, the live-page check, then social
#   pipeline/run.sh social    hourly: queue posts for newly published stories, post due ones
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
push_state() { # push_state MESSAGE: commit the state folder and push the pipeline-state branch
  (cd "$STATE_DIR" && git add -A && { git diff --cached --quiet || git commit -q -m "$1"; } && \
   for i in 1 2 3; do git push -q origin HEAD:refs/heads/pipeline-state && exit 0; sleep $((i * 10)); done; exit 1)
}

log "News pipeline: $MODE run at $(date -u +%Y-%m-%dT%H:%M:%SZ)"
if [ "$MODE" = "social" ]; then
  step "social posting" python3 pipeline/social.py || status=1
else
  step "scouts" python3 pipeline/scout.py || status=1
fi

if [ "$MODE" = "publish" ]; then
  if step "pick (rules, then the AI judgment step)" python3 pipeline/pick.py; then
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
        step "social posting" python3 pipeline/social.py || status=1
      elif [ "$status" = 0 ]; then
        log "FAIL: the publish never reached main"; status=1
      fi
    fi
  else
    status=1
  fi
fi

[ "$status" = 0 ] && log "RESULT: PASS" || log "RESULT: FAIL"
cp "$REPORT_TMP" "$STATE_DIR/report.txt"
cp "$REPORT_TMP" "$STATE_DIR/report-$MODE.txt"
push_state "$MODE run report ($( [ "$status" = 0 ] && echo pass || echo FAIL ))" \
  || { echo "FAIL: could not push the run report"; status=1; }
exit "$status"
