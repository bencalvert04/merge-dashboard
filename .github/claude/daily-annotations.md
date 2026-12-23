You maintain `annotations.json` for the Digits merge dashboard. Today is {{TODAY}} (America/Denver).
Rebuild it for the new day. Edit only `annotations.json` in the current directory; do not create other files.

Input: `{{PRS_JSON}}` holds the live state of daytona/digits:
- `open`: every open PR with title, author, draft, review decision, mergeable, base and head branch,
  CI ("green", "CI running" or "CI failing: ..."), and the migration numbers it adds.
- `merged_today`: PRs merged since local midnight.

Rules:
1. Keep every top-level key (`_public`, `_help`, `waves`, `prs`, `upcoming`) and the existing JSON style
   (2-space indent). The result must be valid JSON.
2. The board is the whole product implementation; it is finished when everything is green.
   Never drop merged PRs: keep them where they are (they show green). Drop only PRs that were
   closed without merging, from the lanes and from `prs`.
   Lane entries may also be planned work with no PR yet, written as objects
   `{"plan": "short label", "owner": "...", "issue": N}` (`issue` optional). Keep them. When an open
   PR clearly implements one (same issue in its title or body, or same label and owner), replace the
   object with the PR number in the same position.
3. Place every open PR that is in no lane:
   - PRs that add migrations go in the wave and lane for migrations, ordered by their lowest
     migration number (lower merges first).
   - A PR whose `base` is another open PR's `head` goes in that PR's lane, right after it.
   - Otherwise put it in the lane whose existing PRs it is most like (same owner, same area),
     or in a new lane named for its area. Drop waves and lanes left empty.
4. Each `prs` entry has `label` (2-4 words), `owner`, `note` (short, under 60 characters) and,
   only when it applies, `needs`.
   - Keep an existing `owner`. For a new PR, use the owner of the PR it stacks on or of similar PRs
     in the same lane; if the author is raycshaw, use "Ray"; otherwise leave `owner` out.
   - Set `needs` to "Ray to approve" when a PR is not a draft, CI is green, it has no conflicts and
     review is not APPROVED. Set it to "Ben to ..." only if the existing entry already says so.
     Remove `needs` when it no longer applies. Never invent other people.
   - Rewrite stale notes from the state (e.g. "conflicts with main", "CI failing", "after #N").
5. The page is public. Never put secrets, tokens, keys, commit shas, file paths, security findings,
   customer, carrier-contract, pricing or legal details, or links to notes into any field.
6. Leave `upcoming` unchanged.
