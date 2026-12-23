#!/usr/bin/env python3
"""Print the daytona/digits PR state the daily annotations rebuild needs, as JSON.

Reuses generate.py's gh, ci and migration helpers. Needs GH_TOKEN with read access.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
import generate  # noqa: E402

d = generate.load()
heads = {p["number"]: p["headRefName"] for p in generate.gh(
    ["pr", "list", "--repo", generate.REPO, "--state", "open", "--limit", "200", "--json", "number,headRefName"])}
open_prs = []
for n, p in sorted(d["open_prs"].items()):
    open_prs.append({
        "number": n, "title": p["title"], "author": (p.get("author") or {}).get("login", ""),
        "draft": p["isDraft"], "review": p["reviewDecision"], "mergeable": p["mergeable"],
        "base": p["baseRefName"], "head": heads.get(n, ""), "ci": generate.ci(p) or "green",
        "migrations": generate.migrations(n, p["headRefOid"], d["cache"]),
    })
json.dump({"open": open_prs,
           "merged_today": sorted(d["merged_nums"])}, sys.stdout, indent=1)
