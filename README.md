# Digits merge dashboard

Updated Wed 23 Dec, 11:36 MST, refreshes about every 5 min. 33 open · 30 merged today.

🟢 merged today · 🔴 waiting on a named person (`needs`) · 🟡 CI running or failing · ⚪ agents working. Draft, conflicts, approved and stacked PRs are marked after the emoji. In wave 1, PRs merge in lane order.

## Waiting on people

- **Ben** (1): [#380](https://github.com/daytona/digits/pull/380) (to approve 1 new error string)
- **Ray** (11): [#195](https://github.com/daytona/digits/pull/195) (to approve), [#202](https://github.com/daytona/digits/pull/202) (to resolve conflicts (or OK us doing it)), [#430](https://github.com/daytona/digits/pull/430) (to approve), [#450](https://github.com/daytona/digits/pull/450) (to approve), [#473](https://github.com/daytona/digits/pull/473) (to approve), [#474](https://github.com/daytona/digits/pull/474) (to approve), [#476](https://github.com/daytona/digits/pull/476) (to approve), [#477](https://github.com/daytona/digits/pull/477) (to approve), [#484](https://github.com/daytona/digits/pull/484) (to approve), [#485](https://github.com/daytona/digits/pull/485) (to approve), [#488](https://github.com/daytona/digits/pull/488) (to approve)

## Wave 1: Ray's MVP list (migrations land in number order)

| Lane | Status | PR | Label | Owner | Note | Needs | CI | Migrations |
|---|---|---|---|---|---|---|---|---|
| Message flow | 🟢 merged | [#345](https://github.com/daytona/digits/pull/345) |  | Quality |  |  |  |  |
| Message flow | 🟢 merged | [#339](https://github.com/daytona/digits/pull/339) |  | Quality |  |  |  |  |
| Message flow | 🟢 merged | [#357](https://github.com/daytona/digits/pull/357) |  | Quality |  |  |  |  |
| Fixes | 🟢 merged | [#342](https://github.com/daytona/digits/pull/342) |  | Quality |  |  |  |  |
| Fixes | 🟢 merged | [#355](https://github.com/daytona/digits/pull/355) |  | Quality |  |  |  |  |
| Fixes | 🟢 merged | [#369](https://github.com/daytona/digits/pull/369) |  | Quality |  |  |  |  |
| Fixes | 🟢 merged | [#392](https://github.com/daytona/digits/pull/392) |  | Quality |  |  |  |  |
| Fixes | 🟢 merged | [#382](https://github.com/daytona/digits/pull/382) |  | Quality |  |  |  |  |
| Fixes | 🟢 merged | [#373](https://github.com/daytona/digits/pull/373) |  | Quality |  |  |  |  |
| Fixes | 🟢 merged | [#340](https://github.com/daytona/digits/pull/340) |  | Quality |  |  |  |  |
| Send gate / flow | 🟢 merged | [#349](https://github.com/daytona/digits/pull/349) | blocks | Quality | merged |  |  |  |
| Send gate / flow | 🟢 merged | [#358](https://github.com/daytona/digits/pull/358) | held decisions | Quality | merged |  |  |  |
| Send gate / flow | ⚪ conflicts | [#353](https://github.com/daytona/digits/pull/353) | first-text limits | Quality | testing merge with #358; then push |  |  | 00029 |
| Send gate / flow | ⚪ conflicts | [#366](https://github.com/daytona/digits/pull/366) | account UUIDs | Quality | after #353; UUID compile fixes |  |  | 00030 |
| Agent API | 🟡 conflicts | [#193](https://github.com/daytona/digits/pull/193) | contacts | Product | fixing conflicts + cubic threads |  | CI running |  |
| Agent API | 🔴 conflicts, approved, stacked on t3/contacts-124-refresh | [#202](https://github.com/daytona/digits/pull/202) | Agent API | Product | 7 conflicts; Ray to resolve or OK us | **Ray to resolve conflicts (or OK us doing it)** |  | 00031–00034 |
| Agent API | ⚪ stacked on t3/agent-api-126-session | [#371](https://github.com/daytona/digits/pull/371) | key auth | Quality | after #202 |  |  |  |
| Storage keys | 🔴 | [#380](https://github.com/daytona/digits/pull/380) | hold copies | Quality | ready; 1 error string awaits Ben | **Ben to approve 1 new error string** | CI running | 00035 |
| Storage keys | ⚪ stacked on claude/173-held-evidence | [#414](https://github.com/daytona/digits/pull/414) | hold batches | IR | waits on #380 (Quality) |  |  |  |
| Storage keys | 🔴 conflicts | [#195](https://github.com/daytona/digits/pull/195) | Postgres keys | Product | ready; rebuild holds after #380 | **Ray to approve** |  |  |
| Number keys | 🟢 merged | [#365](https://github.com/daytona/digits/pull/365) | merged | IR | merged |  |  |  |
| Number keys | ⚪ conflicts | [#404](https://github.com/daytona/digits/pull/404) | master-key check | Quality | after #365 and #380 |  |  | 00036 |
| Sends | 🟡 | [#363](https://github.com/daytona/digits/pull/363) | sweep lock | Quality | merging on CI |  | CI running |  |
| Sends | ⚪ stacked on fix/344-sweep-lock-budget | [#411](https://github.com/daytona/digits/pull/411) | send leases | Quality | after #363 and #404 |  |  | 00037 |
| Sends | ⚪ conflicts | [#413](https://github.com/daytona/digits/pull/413) | stuck text | Quality | after #411; clock fix pending |  |  |  |
| US only | 🟡 conflicts | [#228](https://github.com/daytona/digits/pull/228) | US + DC only | Quality | applying Ben's position |  | CI running |  |
| US only | ⚪ conflicts, stacked on claude/151-us-only-destinations | [#375](https://github.com/daytona/digits/pull/375) | NANPA list | Quality | after #228 |  |  |  |
| US only | 🟢 merged | [#356](https://github.com/daytona/digits/pull/356) | unopenable inbound | Quality | merged |  |  |  |

## Wave 2: Ray's other PRs (Issue Resolution, any order)

| Lane | Status | PR | Label | Owner | Note | Needs | CI | Migrations |
|---|---|---|---|---|---|---|---|---|
| Security / docs | 🟢 merged | [#368](https://github.com/daytona/digits/pull/368) |  | Quality |  |  |  |  |
| Security / docs | 🟢 merged | [#389](https://github.com/daytona/digits/pull/389) |  | Quality |  |  |  |  |
| Security / docs | 🟢 merged | [#407](https://github.com/daytona/digits/pull/407) |  | Quality |  |  |  |  |
| Security / docs | 🟢 merged | [#354](https://github.com/daytona/digits/pull/354) |  | Quality |  |  |  |  |
| Security / docs | 🟢 merged | [#374](https://github.com/daytona/digits/pull/374) |  | Quality |  |  |  |  |
| Security / docs | 🟢 merged | [#410](https://github.com/daytona/digits/pull/410) |  | IR | merged |  |  |  |
| Triage / checks | 🟢 merged | [#396](https://github.com/daytona/digits/pull/396) | Playwright UTC | IR | merging (first of UI batch) |  |  |  |
| Triage / checks | 🟢 merged | [#398](https://github.com/daytona/digits/pull/398) | GrantUnavailable | IR | merging after #406 |  |  |  |
| Triage / checks | ⚪ | [#415](https://github.com/daytona/digits/pull/415) | project-key name | IR | fresh check, then merge |  |  |  |
| UI | 🟢 merged | [#406](https://github.com/daytona/digits/pull/406) | tailwind optional | IR | merging after #376 |  |  |  |
| UI | 🟡 | [#391](https://github.com/daytona/digits/pull/391) | superadmin parity | IR | merges last, after #398 |  | CI running |  |
| UI | 🟢 merged | [#376](https://github.com/daytona/digits/pull/376) | dashboard storage | IR | merging after #396 |  |  |  |
| Platform / identity | 🟢 merged | [#386](https://github.com/daytona/digits/pull/386) | merged | IR | merged |  |  |  |
| Platform / identity | 🟢 merged | [#385](https://github.com/daytona/digits/pull/385) | merged | IR | merged |  |  |  |
| Platform / identity | 🟢 merged | [#381](https://github.com/daytona/digits/pull/381) | merged | IR | merged |  |  |  |
| Platform / identity | 🟢 merged | [#412](https://github.com/daytona/digits/pull/412) | merged | IR | merged (via #381) |  |  |  |
| Billing / CI | 🟢 merged | [#397](https://github.com/daytona/digits/pull/397) | merged | IR | merged |  |  |  |
| Billing / CI | 🟢 merged | [#377](https://github.com/daytona/digits/pull/377) | merged | IR | merged |  |  |  |
| Storage | 🟡 | [#384](https://github.com/daytona/digits/pull/384) | messages partitions | IR | CI running; then fresh check |  | CI running |  |

## Wave 3: Platform (migrations 57-68 merge after wave 1)

| Lane | Status | PR | Label | Owner | Note | Needs | CI | Migrations |
|---|---|---|---|---|---|---|---|---|
| With migration | 🔴 conflicts | [#474](https://github.com/daytona/digits/pull/474) | minted keys | Platform | merging main; must merge before R1 | **Ray to approve** |  | 00057 |
| With migration | 🔴 | [#476](https://github.com/daytona/digits/pull/476) | org closures | Platform | fixing cubic comments | **Ray to approve** |  | 00062 |
| With migration | 🔴 stacked on platform/w4-orgclosure | [#477](https://github.com/daytona/digits/pull/477) | key changes | Platform | fixing cubic comments; after #476 | **Ray to approve** |  | 00068 |
| No migration | 🔴 conflicts | [#430](https://github.com/daytona/digits/pull/430) | sign-up guard | Platform | merging main; sign-up caps stack on it | **Ray to approve** |  |  |
| No migration | 🔴 conflicts | [#450](https://github.com/daytona/digits/pull/450) | platform user | Platform | waiting for review | **Ray to approve** |  |  |
| No migration | 🔴 conflicts | [#473](https://github.com/daytona/digits/pull/473) | superadmin | Platform | merging main to clear conflicts | **Ray to approve** |  |  |
| No migration | ⚪ | [#487](https://github.com/daytona/digits/pull/487) | local stack | Platform | fixing cubic comments; after R1 |  |  |  |
| No migration | 🟡 | [#448](https://github.com/daytona/digits/pull/448) | decision docs | Platform | one doc correction, then final review |  | CI running |  |
| No migration | ⚪ | [#475](https://github.com/daytona/digits/pull/475) | closure check | Platform | held until Ray's wave 1 lands |  |  |  |
| Billing stack | 🔴 conflicts | [#488](https://github.com/daytona/digits/pull/488) | billing holds | Platform | needs main merged; then review | **Ray to approve** |  |  |
| Billing stack | ⚪ stacked on platform/b3-holds | [#494](https://github.com/daytona/digits/pull/494) | charge outbox | Platform | after #488 |  |  | 00067 |
| Billing stack | ⚪ stacked on platform/w2-charge-outbox | [#495](https://github.com/daytona/digits/pull/495) | wallet client | Platform | after #494 |  |  |  |

## Wave 4: Product (migrations 71+ go last)

| Lane | Status | PR | Label | Owner | Note | Needs | CI | Migrations |
|---|---|---|---|---|---|---|---|---|
| Open | 🔴 conflicts | [#485](https://github.com/daytona/digits/pull/485) | carrier lifecycle | Product | ready; no migration | **Ray to approve** |  |  |
| Open | 🔴 conflicts | [#484](https://github.com/daytona/digits/pull/484) | 23 Dec decisions (docs) | Product | docs for 23 Dec decisions | **Ray to approve** |  |  |
| Open | ⚪ conflicts | [#493](https://github.com/daytona/digits/pull/493) | erasure | Product | ready; after waves 1 and 3 |  |  | 00071 |

## Parked

| Lane | Status | PR | Label | Owner | Note | Needs | CI | Migrations |
|---|---|---|---|---|---|---|---|---|
|  | ⚪ draft | [#203](https://github.com/daytona/digits/pull/203) | Python SDK demo | Ray | Ray's demo; may be closed |  |  |  |

## Merged today (30)

[#354](https://github.com/daytona/digits/pull/354), [#342](https://github.com/daytona/digits/pull/342), [#355](https://github.com/daytona/digits/pull/355), [#339](https://github.com/daytona/digits/pull/339), [#357](https://github.com/daytona/digits/pull/357), [#369](https://github.com/daytona/digits/pull/369), [#373](https://github.com/daytona/digits/pull/373), [#340](https://github.com/daytona/digits/pull/340), [#368](https://github.com/daytona/digits/pull/368), [#389](https://github.com/daytona/digits/pull/389), [#374](https://github.com/daytona/digits/pull/374), [#345](https://github.com/daytona/digits/pull/345), [#392](https://github.com/daytona/digits/pull/392), [#407](https://github.com/daytona/digits/pull/407), [#410](https://github.com/daytona/digits/pull/410), [#382](https://github.com/daytona/digits/pull/382), [#385](https://github.com/daytona/digits/pull/385), [#386](https://github.com/daytona/digits/pull/386), [#365](https://github.com/daytona/digits/pull/365), [#412](https://github.com/daytona/digits/pull/412), [#356](https://github.com/daytona/digits/pull/356), [#397](https://github.com/daytona/digits/pull/397), [#381](https://github.com/daytona/digits/pull/381), [#377](https://github.com/daytona/digits/pull/377), [#349](https://github.com/daytona/digits/pull/349), [#396](https://github.com/daytona/digits/pull/396), [#376](https://github.com/daytona/digits/pull/376), [#406](https://github.com/daytona/digits/pull/406), [#398](https://github.com/daytona/digits/pull/398), [#358](https://github.com/daytona/digits/pull/358)

## Coming next

- Platform, still local: R1 authorization routes (review pending) and the lanes stacked on it (W15, W16, W18, W26, W24, dashboard D/W23/W25), W2→W1→W9 and W3 on billing holds, W13 sign-up caps (after #430), delete-org wallet guard, MVP access-key sign-in.
- Product, opening soon: erasure, groups, KYC, policy, SMS core, storage, surfaces, voice, contacts. Their user-facing changes come to Ben as one batch.

## How to edit

- Change `annotations.json` in this repo (edit on GitHub or push). It syncs into the dashboard within about 5 min.
- Keep it valid JSON. An invalid file is not picked up.
- Edit only your own PRs' entries under `prs`.
- Use `needs` only when a PR is waiting on a named person, e.g. `"Ben to approve"`.
- This README is generated; edits to it are overwritten.
