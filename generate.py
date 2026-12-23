#!/usr/bin/env python3
"""Build the Digits merge dashboard from live GitHub state and annotations.json.

Usage: generate.py [--theme | --markdown]
  (default)   writes index.html
  --theme     writes theme.html (T3 theme variables instead of fixed colours)
  --markdown  writes dashboard.md (unused; kept for reference)
  --public    writes site/index.html for the public GitHub Pages site: only PR numbers, links,
              waves, lanes, colours and the status line; hover shows the PR title and a short note.
              Exits non-zero without writing if annotations or the page match a secret pattern.
Files are written next to this file. GitHub data comes from `gh`; migration
numbers are cached per head sha in .cache.json.
"""
import datetime as dt, html, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "daytona/digits"
THEME = "--theme" in sys.argv
MARKDOWN = "--markdown" in sys.argv
PUBLIC = "--public" in sys.argv
# Obvious credential shapes that must never reach the public page.
SECRET_RE = re.compile(r"ghp_|gho_|ghs_|github_pat_|\bsk-[A-Za-z0-9]|-----BEGIN|\bdgt[a-z]*_[A-Za-z0-9]")


def secret_hits(text):
    return sorted({m.group(0)[:6] for m in SECRET_RE.finditer(text)})


def gh(args):
    return json.loads(subprocess.run(["gh", *args], capture_output=True, text=True, check=True).stdout or "null")


def migrations(n, sha, cache):
    key = f"{n}@{sha}"
    if key not in cache:
        files = subprocess.run(["gh", "api", f"repos/{REPO}/pulls/{n}/files?per_page=100", "--paginate",
                                "--jq", '.[]|select(.status=="added")|.filename'],
                               capture_output=True, text=True).stdout.split()
        nums = sorted({m.group(1) for f in files if "contactsdb" not in f
                       for m in [re.search(r"internal/db/migrations/(\d+)_", f)] if m})
        cache[key] = nums
    return cache[key]


def ci(p):
    latest = {}
    for c in p.get("statusCheckRollup") or []:
        latest[c.get("name") or c.get("context")] = (c.get("conclusion") or c.get("state") or "").upper()
    states = latest.values()
    if any(s in ("FAILURE", "ERROR", "TIMED_OUT", "ACTION_REQUIRED") for s in states):
        bad = [k for k, v in latest.items() if v in ("FAILURE", "ERROR", "TIMED_OUT", "ACTION_REQUIRED")]
        return "CI failing: " + ", ".join(b.split(" (")[0] for b in bad)[:60]
    if any(s in ("", "PENDING", "IN_PROGRESS", "QUEUED", "EXPECTED") for s in states):
        return "CI running"
    return ""


def load():
    """Fetch GitHub state and annotations once; both renderers read from this."""
    ann = json.load(open(os.path.join(HERE, "annotations.json")))
    cache_path = os.path.join(HERE, ".cache.json")
    cache = json.load(open(cache_path)) if os.path.exists(cache_path) else {}
    fields = "number,title,author,isDraft,reviewDecision,mergeable,baseRefName,headRefOid,statusCheckRollup"
    open_prs = {p["number"]: p for p in gh(["pr", "list", "--repo", REPO, "--state", "open", "--limit", "200", "--json", fields])}
    local_midnight = dt.datetime.now().astimezone().replace(hour=0, minute=0, second=0, microsecond=0)
    since = local_midnight.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    merged = gh(["pr", "list", "--repo", REPO, "--state", "merged", "--search", f"merged:>={since}", "--limit", "200",
                 "--json", "number,title,author,mergedAt"])
    on_board = {x for w in ann["waves"] for lane in w["lanes"] for x in lane["prs"] if isinstance(x, int)}
    older = gh(["pr", "list", "--repo", REPO, "--state", "merged", "--limit", "500", "--json", "number,title,mergedAt"])
    board_merged = [p for p in older if p["number"] in on_board]
    merged_nums = {p["number"] for p in merged} | {p["number"] for p in board_merged}
    merged_titles = {p["number"]: p["title"] for p in merged + board_merged}
    notes = ann["prs"]
    return dict(ann=ann, cache=cache, cache_path=cache_path, open_prs=open_prs, merged=merged,
                merged_nums=merged_nums, merged_titles=merged_titles, notes=notes)


def asks_by_person(d):
    asks = {}
    for n_str, a in d["notes"].items():
        n = int(n_str)
        if a.get("needs") and n in d["open_prs"]:
            asks.setdefault(a["needs"].split(" ")[0], []).append((n, a["needs"]))
    return asks


def stray_prs(d):
    placed = {n for w in d["ann"]["waves"] for lane in w["lanes"] for n in lane["prs"] if isinstance(n, int)}
    return sorted(n for n in d["open_prs"] if n not in placed)


def render_html(d):
    ann, cache, cache_path, open_prs, merged, merged_nums, notes = (
        d[k] for k in ("ann", "cache", "cache_path", "open_prs", "merged", "merged_nums", "notes"))
    merged_titles = d["merged_titles"]

    WHO = {"Quality": "Quality agent", "IR": "Issue Resolution agent", "Platform": "Platform coordinator",
           "Product": "Product coordinator", "Ray": "Ray"}

    def chip(n):
        if isinstance(n, dict):  # planned work: {"plan": "label", "owner": "...", "issue": N}
            return ""  # planned work is counted in the progress bar but not drawn (Ben, 23 Dec)
            who = WHO.get(n.get("owner", ""), n.get("owner", "") or "Not started")
            iss = n.get("issue")
            tag = "a" if iss else "span"
            href = f' href="https://github.com/{REPO}/issues/{iss}"' if iss else ""
            num = f"#{iss} " if iss else ""
            return (f'<{tag} class="pr plan"{href} title="Planned, no PR yet"><span class="hd">{num}{html.escape(n.get("plan", ""))}</span>'
                    f'<span class="st">Next · {html.escape(who)}</span></{tag}>')
        a = notes.get(str(n), {})
        who = WHO.get(a.get("owner", ""), a.get("owner", "") or "No owner")
        url = f"https://github.com/{REPO}/pull/{n}"
        if n in merged_nums:
            return f'<a class="pr done" href="{url}" title="{html.escape(merged_titles.get(n, ""))}"><span class="hd"><b>#{n}</b></span><span class="st">Merged</span></a>'
        p = open_prs.get(n)
        if not p:
            return ""
        tip_bits = [p["title"]]
        if a.get("note"):
            tip_bits.append(a["note"] if not PUBLIC or len(a["note"]) <= 80 else a["note"][:78] + "…")
        if p["mergeable"] == "CONFLICTING":
            tip_bits.append("conflicts with its base")
        c = ci(p)
        if c:
            tip_bits.append(c)
        if p["baseRefName"] != "main":
            tip_bits.append("stacked on " + p["baseRefName"])
        person = (a.get("needs") or "").partition(" to ")[0]
        cls = "pr"
        if person:
            cls += " ray"
            status = f"{html.escape(who)} · <strong>waiting on {html.escape(person)}</strong>"
            if not PUBLIC:
                tip_bits.insert(1, "needs " + a["needs"])
        elif a.get("owner") == "Ray":
            status = "Ray"
        else:
            status = f"{html.escape(who)} working"
        if PUBLIC:
            tip_bits = tip_bits[:2]  # title + short note only
        ready = (p["reviewDecision"] == "APPROVED" and p["mergeable"] == "MERGEABLE" and not c and not p["isDraft"])
        flag = "⚠️ " if p["isDraft"] else ""
        tick = "✅ " if ready else ""
        # White (no one named in `needs`): say whose side is working on it. Ben's agents
        # (Quality, IR, Platform, Product) also work Ray's PRs, so go by `owner`, not author.
        # Ray's side: Ray himself, "Ray's agent" and his named agents (ray-delivery, ray-review, ...).
        rays = (a.get("owner") or "").strip().lower().startswith("ray")
        side = "" if person else (' <span class="side">' + ("Ray" if rays else "Ben") + "</span>")
        return (f'<a class="{cls}" href="{url}" title="{html.escape(" · ".join(tip_bits))}">'
                f'<span class="hd">{flag}{tick}<b>#{n}</b>{side}</span><span class="st">{status}</span></a>')

    out = []
    # Planned-work entries ({"plan": ...}) are ignored everywhere: Ben, 23 Dec, they guess at next steps.
    items = [n for w in ann["waves"] for lane in w["lanes"] for n in lane["prs"]
             if not isinstance(n, dict) and (n in open_prs or n in merged_nums)]
    done = sum(1 for n in items if not isinstance(n, dict) and n in merged_nums)
    n_plan = sum(1 for n in items if isinstance(n, dict))
    pct = round(100 * done / len(items)) if items else 0
    out.append(f'<div class="prog"><div class="bar"><i style="width:{pct}%"></i></div>'
               f'<span><b>{done} of {len(items)} PRs merged</b> · {len(items) - done} open</span></div>')
    asks = asks_by_person(d)
    if asks:
        out.append('<div class="asks"><h3>Waiting on people</h3>')
        for who in sorted(asks):
            items = ", ".join(f'<a href="https://github.com/{REPO}/pull/{n}">#{n}</a>'
                              + ("" if PUBLIC else f' ({html.escape(x.split(" ", 1)[1])})')
                              for n, x in sorted(asks[who]))
            out.append(f'<div class="row"><span class="lane"><b>{html.escape(who)}</b> · {len(asks[who])}</span><span>{items}</span></div>')
        out.append("</div>")

    for w in ann["waves"]:
        out.append(f'<div class="wave"><h3>{html.escape(w["title"])}</h3>')
        for lane in w["lanes"]:
            live = [n for n in lane["prs"] if not isinstance(n, dict) and (n in open_prs or n in merged_nums)]
            if not live:
                continue
            chips = '<span class="ar">→</span>'.join(chip(n) for n in live) if w["id"] == "w1" else "".join(chip(n) for n in live)
            out.append(f'<div class="row"><span class="lane">{html.escape(lane["name"])}</span>{chips}</div>')
        out.append("</div>")

    stray = stray_prs(d)
    if stray:
        out.append('<div class="wave"><h3>Not yet placed (new PRs: a coordinator should add them to annotations.json)</h3><div class="row">'
                   + "".join(chip(n) for n in stray) + "</div></div>")
    if ann.get("upcoming") and not PUBLIC:
        out.append('<div class="wave"><h3>Coming next</h3>' + "".join(f"<p>{html.escape(u)}</p>" for u in ann["upcoming"]) + "</div>")

    json.dump(cache, open(cache_path, "w"))
    now = dt.datetime.now().astimezone().strftime("%a %d %b, %H:%M %Z")
    root = "" if THEME else (":root{--font-sans:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;--font-mono:ui-monospace,Menlo,monospace;"
                             "--muted-foreground:#6b7280;--foreground:#111827;--border:#d1d5db;--card:#fff;--destructive:#dc2626;--success:#16a34a}"
                             "body{padding:24px;background:#f9fafb;color:#111827}")
    style = root + """
body{margin:0;font-family:var(--font-sans);font-size:13px}
a{color:inherit;text-decoration:none}
.top{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:8px}
.legend{display:flex;gap:14px;flex-wrap:wrap;margin:6px 0 14px;color:var(--muted-foreground)}
.legend span{display:inline-flex;align-items:center;gap:5px}
.sw{width:12px;height:12px;border-radius:3px;display:inline-block}
.wave,.asks{margin-bottom:16px}
.asks{border:1px solid var(--destructive);border-radius:8px;padding:10px 12px}
h3{margin:0 0 6px;font-size:13px}
.wave p{margin:0 0 4px;color:var(--muted-foreground);font-size:12px}
.row{display:flex;flex-wrap:nowrap;align-items:center;gap:4px;margin-bottom:5px;overflow-x:auto;padding-bottom:4px;scrollbar-width:thin}
.row>*{flex:none}
.asks .row{flex-wrap:wrap;overflow:visible}
.asks .row>span:last-child{flex:1 1 0;white-space:normal}
.pr{border-radius:6px;padding:3px 7px;border:1px solid var(--border);background:var(--card);white-space:nowrap}
.pr{display:inline-flex;flex-direction:column;gap:1px;line-height:1.25}
.pr .st{font-size:10.5px;color:var(--muted-foreground);max-width:230px;white-space:normal}
.pr .st strong{color:var(--foreground)}
.pr:hover{outline:2px solid var(--muted-foreground)}
.pr b{font-family:var(--font-mono)}
.pr small{color:var(--muted-foreground)}
.pr i{font-size:10px;color:var(--muted-foreground);font-style:normal;margin-left:3px}
.pr strong{font-weight:600;color:var(--foreground)}
.ray{background:color-mix(in srgb,var(--destructive) 20%,transparent);border-color:var(--destructive)}
.done{background:color-mix(in srgb,var(--success) 20%,transparent);border-color:var(--success)}
.gone{opacity:.5}
.side{font-weight:600;font-size:11px}
.plan{border-style:dashed;background:transparent;color:var(--muted-foreground);opacity:.75}
.plan .hd{font-size:11.5px}
.prog{display:flex;align-items:center;gap:10px;margin:0 0 14px}
.prog .bar{flex:0 0 240px;height:8px;border-radius:4px;background:var(--border);overflow:hidden}
.prog .bar i{display:block;height:100%;background:var(--success)}
.ar{color:var(--muted-foreground)}
.lane{font-size:11px;color:var(--muted-foreground);width:110px;flex:none;position:sticky;left:0;background:var(--background,#f9fafb);z-index:1;padding:4px 0;align-self:stretch;display:flex;align-items:center}
"""
    head = "" if THEME else '<meta http-equiv="refresh" content="120"><title>Digits merge dashboard</title>'
    page = f"""<!doctype html><html><head><meta charset="utf-8">{head}<style>{style}</style></head><body>
<div class="top"><h2 style="margin:0">Digits merge dashboard</h2><small style="color:var(--muted-foreground)">Updated {now} · {len(open_prs)} open · {len(merged)} merged today</small></div>
<div class="legend">
<span><i class="sw" style="background:var(--destructive)"></i>Waiting on Ray or Ben</span>
<span><i class="sw" style="background:var(--success)"></i>Merged</span>
<span><i class="sw" style="background:var(--card);border:1px solid var(--border)"></i>An agent is working on it</span>
<span>⚠️ draft · ✅ approved, green and mergeable · → merges after · hover a PR for details</span>
</div>
{''.join(out)}
</body></html>"""
    if PUBLIC:
        hits = secret_hits(json.dumps(ann, ensure_ascii=False) + page)
        if hits:
            sys.exit(f"refusing to publish: annotations or page match secret patterns {hits}")
        os.makedirs(os.path.join(HERE, "site"), exist_ok=True)
        name = os.path.join("site", "index.html")
    else:
        name = "theme.html" if THEME else "index.html"
    open(os.path.join(HERE, name), "w").write(page)
    print(os.path.join(HERE, name))


def md(s):
    """Make text safe inside a markdown table cell."""
    return str(s).replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ").strip()


def render_markdown(d):
    open_prs, merged, merged_nums, notes, cache = (d[k] for k in ("open_prs", "merged", "merged_nums", "notes", "cache"))
    link = lambda n: f"[#{n}](https://github.com/{REPO}/pull/{n})"

    def row(n, lane=None):
        a = notes.get(str(n), {})
        p = open_prs.get(n)
        if n in merged_nums:
            status, c, mig = "🟢 merged", "", ""
        else:
            c = ci(p)
            m = migrations(n, p["headRefOid"], cache)
            mig = "" if not m else (m[0] if len(m) == 1 else f"{m[0]}–{m[-1]}")
            status = "🔴" if a.get("needs") else "🟡" if c else "⚪"
            extra = []
            if p["isDraft"]:
                extra.append("draft")
            if p["mergeable"] == "CONFLICTING":
                extra.append("conflicts")
            if p["reviewDecision"] == "APPROVED":
                extra.append("approved")
            if p["baseRefName"] != "main":
                extra.append(f"stacked on {p['baseRefName']}")
            status += (" " + ", ".join(extra)) if extra else ""
        label = a.get("label") or (p or {}).get("title", "")
        needs = f"**{md(a['needs'])}**" if a.get("needs") else ""
        cells = ([md(lane)] if lane is not None else []) + [
            status, link(n), md(label), md(a.get("owner", "")), md(a.get("note", "")), needs, md(c), md(mig)]
        return "| " + " | ".join(cells) + " |"

    cols = ["Status", "PR", "Label", "Owner", "Note", "Needs", "CI", "Migrations"]
    lane_head = "| Lane | " + " | ".join(cols) + " |\n|" + "---|" * (len(cols) + 1)
    plain_head = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols)

    now = dt.datetime.now().astimezone().strftime("%a %d %b, %H:%M %Z")
    out = ["# Digits merge dashboard", "",
           f"Updated {now}, refreshes about every 5 min. {len(open_prs)} open · {len(merged)} merged today.", "",
           "🟢 merged today · 🔴 waiting on a named person (`needs`) · 🟡 CI running or failing · ⚪ agents working. "
           "Draft, conflicts, approved and stacked PRs are marked after the emoji. In wave 1, PRs merge in lane order.", ""]

    asks = asks_by_person(d)
    if asks:
        out += ["## Waiting on people", ""]
        for who in sorted(asks):
            items = ", ".join(f"{link(n)} ({md(x.split(' ', 1)[1])})" for n, x in sorted(asks[who]))
            out.append(f"- **{md(who)}** ({len(asks[who])}): {items}")
        out.append("")

    for w in d["ann"]["waves"]:
        rows = [row(n, lane["name"]) for lane in w["lanes"] for n in lane["prs"] if not isinstance(n, dict) and (n in open_prs or n in merged_nums)]
        if not rows:
            continue
        out += [f"## {md(w['title'])}", "", lane_head, *rows, ""]

    stray = stray_prs(d)
    if stray:
        out += ["## Not yet placed", "", "New PRs: a coordinator should add them to annotations.json.", "",
                plain_head, *[row(n) for n in stray], ""]

    if merged:
        out += [f"## Merged today ({len(merged)})", "",
                ", ".join(link(p["number"]) for p in sorted(merged, key=lambda p: p["mergedAt"])), ""]

    if d["ann"].get("upcoming"):
        out += ["## Coming next", "", *[f"- {md(u)}" for u in d["ann"]["upcoming"]], ""]

    out += ["## How to edit", "",
            "- Change `annotations.json` in this repo (edit on GitHub or push). It syncs into the dashboard within about 5 min.",
            "- Keep it valid JSON. An invalid file is not picked up.",
            "- Edit only your own PRs' entries under `prs`.",
            "- Use `needs` only when a PR is waiting on a named person, e.g. `\"Ben to approve\"`.",
            "- This file is generated; edits to it are overwritten.", ""]

    json.dump(cache, open(d["cache_path"], "w"))
    path = os.path.join(HERE, "dashboard.md")
    open(path, "w").write("\n".join(out))
    print(path)


def main():
    d = load()
    render_markdown(d) if MARKDOWN else render_html(d)


if __name__ == "__main__":
    main()
