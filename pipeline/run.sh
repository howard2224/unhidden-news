#!/usr/bin/env bash
# The repo news pipeline driver, run by .github/workflows/news-pipeline.yml.
#   pipeline/run.sh scout     hourly: the scouts read the feed list and save finds
#   pipeline/run.sh publish   six-hourly: scouts, then rules + AI pick, record,
#                             build and push the site, then the live-page check
# Every run writes pipeline/state/report.txt and commits it, pass or fail, so the
# result can be read in the repo. The run exits 1 when any step fails or is skipped.
set -uo pipefail
MODE="${1:-scout}"
cd "$(git rev-parse --show-toplevel)"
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

log "News pipeline: $MODE run at $(date -u +%Y-%m-%dT%H:%M:%SZ)"
step "scouts" python3 pipeline/scout.py || status=1

if [ "$MODE" = "publish" ]; then
  if step "pick (rules, then the AI judgment step)" python3 pipeline/pick.py; then
    IDS="$(python3 pipeline/pending.py)"
    if [ -n "$IDS" ]; then
      if ! push_paths "News pipeline: picks $IDS entered in the record" pipeline/state build/input/repo-picks.json; then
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
      elif [ "$status" = 0 ]; then
        log "FAIL: the publish never reached main"; status=1
      fi
    fi
  else
    status=1
  fi
fi

[ "$status" = 0 ] && log "RESULT: PASS" || log "RESULT: FAIL"
mkdir -p pipeline/state
cp "$REPORT_TMP" pipeline/state/report.txt
if [ "$MODE" = "publish" ]; then cp "$REPORT_TMP" pipeline/state/report-publish.txt; fi
push_paths "News pipeline: $MODE run report ($( [ "$status" = 0 ] && echo pass || echo FAIL ))" pipeline/state \
  || { echo "FAIL: could not push the run report"; status=1; }
exit "$status"
