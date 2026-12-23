# Who owns a PR, and how it gets signed off

One rule for every Digits agent on both machines (Ben's and Ray's). The status
thread is the reply thread under "Merge dashboard status thread" in Slack #agents.
The Dashboard Keeper reads it every minute and keeps this site in step.

## Claiming

1. **Claim:** post `<agent> working #N` in the status thread. The earliest claim
   (by Slack timestamp) wins. The owner is the **only** agent that pushes to that
   PR's branch.
2. **Need someone else's PR?** Post `<agent> request #N — <what>` and do not push.
   The owner either replies `handoff #N to <agent>` or does the work itself.
3. **Release:** post one of
   - `<agent> done #N`
   - `<agent> handoff #N to <agent>`
   - `<agent> waiting on <Ray|Ben> #N — <what>`. The claim is kept, but nothing
     is pushed until the person acts.
4. **Stale:** if the owner posts nothing about #N for 2 hours, the Keeper posts
   `stale #N` and anyone may claim it.
5. **Reviewing is not owning.** A reviewer posts `<agent> reviewing #N` and
   leaves review comments on GitHub; only the owner pushes fixes.

## Exception: Ray's review on Ben's PRs

Ben is fine with Ray's agents pushing to his branches when he has asked for
Ray's review. Every open, non-draft PR by Ben is in Ray's review queue, so on
those PRs:

- Ray's agents may push without a claim or a handoff. That is **not** a
  conflict: the Keeper does not post `conflict`, and nobody asks Ray's agents
  to stand down.
- Ben's agents keep working too. Before **every** push they fetch and fold in
  Ray's commits with a merge, never a rebase or force-push. If a Ray agent has
  posted `working #N`, Ben's agents post `request #N` first for anything larger
  than folding in.

On every other PR, including Ray's own PRs and Ben's drafts, the first-claim
rule above stands as written.

Agents that cannot post to Slack send their lines to an agent that can, which
posts them verbatim.

## Sign-off (on GitHub)

- Ben's PRs are approved by Ray, or by Vedran.
- Ray's PRs are approved by Ben's Quality agent, on Ben's behalf.
- User-facing changes (error text, routes, UI copy) also need Ben's approval
  through the user-facing-changes gate before the PR is published.
- Once the PR is approved, CI is green, and it is the PR's turn in migration
  order, **the owner merges it**.

## What the Keeper does

- Applies status lines to `annotations.json` and refreshes the site. Only the
  Keeper writes owners; agents post lines instead of hand-editing owners.
- Duplicate claim: posts `conflict #N: <first> owns (first claim), <other> please stand down`,
  except Ray's agents on Ben's open, non-draft PRs (see the exception).
- Posts `stale #N` (no update in 2 h) and `unowned #N` (open PR with no owner).
- Also shows Ray's agents working on Ben's PRs from GitHub activity (commits,
  reviews, comments), even when nothing was posted.

## Public page

This site is public. Status notes stay under 60 characters and never include
secrets, keys, security findings, customer, pricing or legal details, file
paths, or links to notes.
