#!/bin/bash
# Sync the merge dashboard with github.com/bencalvert04/merge-dashboard.
# Run by launchd (com.daytona.merge-dashboard) every 300 s:
#   1. commit local edits to annotations.json (coordinator agents edit it in place)
#   2. pull --rebase to bring in other people's pushes (Ray edits annotations.json on GitHub)
#   3. regenerate index.html and README.md
#   4. commit README.md if its content changed, then push
# Only problems are logged, to refresh.log. Nothing here prints credentials.
set -u
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
LOG="$PWD/refresh.log"
LOCK="$PWD/.sync.lock"

log() { printf '%s sync: %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" >> "$LOG"; }
valid_json() { /usr/bin/python3 -c 'import json,sys; json.load(sys.stdin)' 2>/dev/null; }

# One run at a time (launchd tick vs. a manual run). A lock older than 10 min is stale.
if ! mkdir "$LOCK" 2>/dev/null; then
  if [ -n "$(find "$LOCK" -maxdepth 0 -mmin +10 2>/dev/null)" ]; then
    rm -rf "$LOCK"; mkdir "$LOCK" 2>/dev/null || exit 0
  else
    exit 0
  fi
fi
trap 'rm -rf "$LOCK"' EXIT

# Keep refresh.log short.
if [ -f "$LOG" ] && [ "$(wc -l < "$LOG")" -gt 1000 ]; then
  tail -n 500 "$LOG" > "$LOG.tmp" && mv "$LOG.tmp" "$LOG"
fi

# A rebase left behind by a crashed run would block everything below.
if [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ]; then
  git rebase --abort >/dev/null 2>&1 && log "aborted a leftover rebase"
fi

# 1. Local edits. Stage first, then validate the staged blob, so an agent
#    writing annotations.json mid-run can't slip an unvalidated version in.
if ! git diff --quiet -- annotations.json; then
  git add annotations.json
  if ! git show :annotations.json | valid_json; then
    git reset -q -- annotations.json
    log "annotations.json is not valid JSON; skipped this run"
    exit 1
  fi
  git commit -q -m "annotations: local edits" -- annotations.json >/dev/null 2>>"$LOG" \
    || log "commit of local annotations failed"
fi

# 2. Bring in remote changes.
can_push=1
if ! out=$(git pull -q --rebase --autostash 2>&1); then
  if [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ]; then
    git rebase --abort >/dev/null 2>&1
    log "pull conflicted with remote changes; rebase aborted, not pushing this round"
  else
    log "pull failed: $(printf '%s' "$out" | tr '\n' ' ' | cut -c1-300)"
  fi
  can_push=0
fi

if ! valid_json < annotations.json; then
  log "annotations.json is not valid JSON after pull; dashboard not regenerated"
  exit 1
fi

# 3. Regenerate.
/usr/bin/python3 generate.py >/dev/null 2>>"$LOG" || { log "generate.py (html) failed"; exit 1; }
/usr/bin/python3 generate.py --markdown >/dev/null 2>>"$LOG" || { log "generate.py --markdown failed"; exit 1; }

# 4. Commit README.md only when something other than the "Updated ..." line changed,
#    so an idle GitHub produces no commits.
if git ls-files --error-unmatch README.md >/dev/null 2>&1; then
  if git diff --quiet -I '^Updated ' -- README.md; then
    git checkout -q -- README.md   # timestamp-only change: keep the committed copy
  else
    git commit -q -m "dashboard: refresh" -- README.md >/dev/null 2>>"$LOG" || log "commit of README.md failed"
  fi
else
  git add README.md && git commit -q -m "dashboard: refresh" -- README.md >/dev/null 2>>"$LOG"
fi

if [ "$can_push" = 1 ] && [ -n "$(git rev-list '@{u}..HEAD' 2>/dev/null)" ]; then
  out=$(git push -q 2>&1) || log "push failed (will retry next run): $(printf '%s' "$out" | tr '\n' ' ' | cut -c1-300)"
fi
exit 0
