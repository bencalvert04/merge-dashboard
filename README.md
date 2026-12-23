# Digits merge dashboard

The dashboard page is built by the `refresh` workflow from live daytona/digits state plus
`annotations.json`, and published to GitHub Pages. **The page is public**: it shows only PR
numbers and links, waves, lanes, colours and a status line; hover shows the PR title and a short note.

## How to edit

- Change `annotations.json` (on GitHub or by push). A push to it refreshes the page.
- Keep it valid JSON; an invalid file fails the refresh and nothing is published.
- Edit only your own PRs' entries under `prs`.
- Use `needs` only when a PR is waiting on a named person, e.g. `"Ray to approve"`.
- No secrets, security details, customer, pricing or legal info, commit shas or note links:
  the refresh fails on obvious secret patterns, but the rest is on you.

Colours: red = waiting on Ray or Ben · white = an agent is working on it · green = merged today
(stays in place until the daily reset).

## Files

- `generate.py`: builds the page (`--public` for the Pages site; no flag for the local `index.html`).
- `annotations.json`: waves, lanes and per-PR label, owner, note and `needs`.
- `.github/workflows/refresh.yml`: every ~5 min, on push and on demand; generates and deploys.
- `.github/workflows/daily-annotations.yml`: 06:00 MST; Claude rebuilds `annotations.json` for the day
  (prompt: `.github/claude/daily-annotations.md`, input from `.github/claude/prefetch.py`).
- `sync.sh`: optional, run by hand on Ben's Mac to push local `annotations.json` edits.
