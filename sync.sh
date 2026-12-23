#!/bin/bash
# Optional helper, run by hand (nothing schedules it): push local edits of annotations.json
# to github.com/bencalvert04/merge-dashboard, after pulling others' changes.
# On a conflict it aborts the rebase, leaves the local commit, and says so.
set -u
cd "$(dirname "$0")" || exit 1
valid_json() { /usr/bin/python3 -c 'import json,sys; json.load(sys.stdin)' 2>/dev/null; }

if ! git diff --quiet -- annotations.json; then
  git add annotations.json
  if ! git show :annotations.json | valid_json; then
    git reset -q -- annotations.json; echo "annotations.json is not valid JSON; nothing pushed" >&2; exit 1
  fi
  git commit -q -m "annotations: local edits" -- annotations.json
fi
if ! git pull -q --rebase --autostash; then
  if [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ]; then git rebase --abort; fi
  echo "pull conflicted with remote changes; rebase aborted, nothing pushed. Resolve by hand." >&2; exit 1
fi
[ -n "$(git rev-list '@{u}..HEAD')" ] && git push -q
/usr/bin/python3 generate.py >/dev/null   # refresh the local index.html too
