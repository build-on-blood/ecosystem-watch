#!/usr/bin/env python3
"""Regenerate registry/seen-registry.md from registry/seen-registry.json.

Deterministic: the output depends only on the JSON contents. Records are
sorted by lowercase repo name, then lowercase URL. Run from anywhere:

    python3 scripts/render_registry.py
    python3 scripts/render_registry.py --check   # fail if the .md is stale
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "registry", "seen-registry.json")
DST = os.path.join(ROOT, "registry", "seen-registry.md")

STATUS_ORDER = ["listed", "proposed", "verified", "lead", "ecosystem"]


def cell(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "yes" if value else "no"
    text = str(value)
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def refs(items):
    out = []
    for o in items:
        label = o["surface"]
        if o["route"] == "pull_request":
            label += " PR #" + str(o["ref"])
        elif o["route"] == "issue":
            label += " issue #" + str(o["ref"])
        elif o["route"] == "commit":
            label += "@" + str(o["ref"])
        else:
            label += " " + str(o["ref"])
        out.append(label + " (" + o["state"] + ")")
    return "; ".join(out)


def render(data):
    records = sorted(data["records"], key=lambda r: (r["repo"].lower(), r["url"].lower()))
    counts = {s: 0 for s in STATUS_ORDER}
    for r in records:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    verified = sum(1 for r in records if r["verified"])
    archived = sum(1 for r in records if r["archived"])

    lines = []
    lines.append("# Seen registry")
    lines.append("")
    lines.append(
        "Build on Blood Ecosystem Watch. %d records, sorted by repository name. "
        "Generated from `registry/seen-registry.json` by `scripts/render_registry.py`; "
        "edit the JSON, then regenerate this file. Last updated %s."
        % (len(records), data["updated"])
    )
    lines.append("")
    lines.append("| Status | Records | Meaning |")
    lines.append("| --- | ---: | --- |")
    meaning = {
        "listed": "Listed on a merged Build on Blood surface (`build-on-blood/awesome-blood` or `build-on-blood/blood-agents`)",
        "proposed": "Proposed in an open listing pull request, not yet merged",
        "verified": "Verified Blood build (live repo with `.blood` files), not listed or proposed",
        "lead": "Seen, but not verified as a Blood build",
        "ecosystem": "Ecosystem index, list, or tooling repository",
    }
    for s in STATUS_ORDER:
        lines.append("| %s | %d | %s |" % (s, counts.get(s, 0), meaning[s]))
    lines.append("| **Total** | **%d** | |" % len(records))
    lines.append("")
    lines.append("Verified records: %d. Archived repositories (flagged archived: yes): %d." % (verified, archived))
    lines.append("")
    lines.append(
        "| Repository | URL | Licence | Status | Disposition | .blood files | Verified | Archived | Former names | Listed on | Proposed on | Description |"
    )
    lines.append("| --- | --- | --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- |")
    for r in records:
        desc = r["one_liner"]
        if desc.startswith("Repo description: "):
            desc = desc[len("Repo description: "):]
        lines.append(
            "| "
            + " | ".join(
                [
                    cell(r["repo"]),
                    cell(r["url"]),
                    cell(r["licence"]),
                    cell(r["status"]),
                    cell(r["disposition"]),
                    cell(r["blood_files"]),
                    cell(r["verified"]),
                    cell(r["archived"]),
                    cell(", ".join(r["former_names"])),
                    cell(refs(r["listed_on"])),
                    cell(refs(r["proposed_on"])),
                    cell(desc),
                ]
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def main():
    with open(SRC, encoding="utf-8") as f:
        data = json.load(f)
    text = render(data)
    if "--check" in sys.argv:
        current = open(DST, encoding="utf-8").read() if os.path.exists(DST) else ""
        if current != text:
            print("FAIL: registry/seen-registry.md is out of date; run scripts/render_registry.py")
            return 1
        print("PASS: registry/seen-registry.md matches registry/seen-registry.json")
        return 0
    with open(DST, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("Wrote registry/seen-registry.md (%d records)" % len(data["records"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
