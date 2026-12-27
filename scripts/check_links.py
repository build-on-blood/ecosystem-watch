#!/usr/bin/env python3
"""Read-only checker for the Build on Blood Ecosystem Watch registry.

Offline checks (default):
  * registry/seen-registry.json parses and matches the registry schema
  * record_count and counts agree with the records
  * records are sorted by lowercase repo, then lowercase URL
  * no duplicate repo names, URLs, or former names
  * repo, owner, name and URL agree with each other
  * status, disposition, listed_on and proposed_on are consistent
  * registry/seen-registry.md is up to date with the JSON

Online checks (--online), read-only HTTP requests only:
  * each repository URL is requested with redirects followed
  * HTTP status, redirects to a renamed repository, and archived state are reported

Exit status is 0 when every check passes, 1 otherwise.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "registry", "seen-registry.json")
MD = os.path.join(ROOT, "registry", "seen-registry.md")

STATUSES = {"listed", "proposed", "verified", "lead", "ecosystem"}
DISPOSITIONS = {"verified", "lead", "ecosystem"}
ROUTES = {"commit", "pull_request", "issue", "default_branch"}
LISTED_STATES = {"listed", "merged", "accepted"}
PROPOSED_STATES = {"open"}
RECORD_FIELDS = [
    "repo", "owner", "name", "url", "former_names", "first_seen", "last_activity",
    "source", "licence", "status", "disposition", "verified", "archived", "blood_files",
    "one_liner", "evidence", "author_reported_claims", "listed_on", "proposed_on", "notes",
]
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def check_ref(errors, repo, field, o):
    if not isinstance(o, dict):
        errors.append("%s: %s entry is not an object" % (repo, field))
        return
    for k in ("surface", "route", "ref", "state", "date"):
        if k not in o:
            errors.append("%s: %s entry missing %s" % (repo, field, k))
    if o.get("route") not in ROUTES:
        errors.append("%s: %s entry has unknown route %r" % (repo, field, o.get("route")))
    allowed = LISTED_STATES if field == "listed_on" else PROPOSED_STATES
    if o.get("state") not in allowed:
        errors.append("%s: %s entry has state %r" % (repo, field, o.get("state")))


def offline(data):
    errors = []
    if not isinstance(data, dict) or not isinstance(data.get("records"), list):
        return ["top level must be an object with a records list"]
    records = data["records"]
    if data.get("record_count") != len(records):
        errors.append("record_count %r != %d records" % (data.get("record_count"), len(records)))

    seen_repo, seen_url, seen_former = {}, {}, {}
    for i, r in enumerate(records):
        repo = r.get("repo", "#%d" % i)
        missing = [f for f in RECORD_FIELDS if f not in r]
        extra = [f for f in r if f not in RECORD_FIELDS]
        if missing:
            errors.append("%s: missing fields %s" % (repo, missing))
        if extra:
            errors.append("%s: unexpected fields %s" % (repo, extra))
        if missing:
            continue
        if not isinstance(repo, str) or not REPO_RE.match(repo):
            errors.append("%s: repo is not owner/name" % repo)
            continue
        if repo != r["owner"] + "/" + r["name"]:
            errors.append("%s: owner/name do not match repo" % repo)
        if r["url"].lower() != ("https://github.com/" + repo).lower():
            errors.append("%s: url %s does not match repo" % (repo, r["url"]))
        if r["status"] not in STATUSES:
            errors.append("%s: unknown status %r" % (repo, r["status"]))
        if r["disposition"] not in DISPOSITIONS:
            errors.append("%s: unknown disposition %r" % (repo, r["disposition"]))
        for f in ("verified", "archived"):
            if not isinstance(r[f], bool):
                errors.append("%s: %s is not boolean" % (repo, f))
        if r["blood_files"] is not None and not isinstance(r["blood_files"], int):
            errors.append("%s: blood_files is not an integer or null" % repo)
        for f in ("source", "former_names", "author_reported_claims", "listed_on", "proposed_on"):
            if not isinstance(r[f], list):
                errors.append("%s: %s is not a list" % (repo, f))
        if r["verified"] and r["disposition"] != "verified":
            errors.append("%s: verified record with disposition %r" % (repo, r["disposition"]))
        if not r["verified"] and r["disposition"] == "verified":
            errors.append("%s: unverified record with disposition verified" % repo)

        for o in r["listed_on"]:
            check_ref(errors, repo, "listed_on", o)
        for o in r["proposed_on"]:
            check_ref(errors, repo, "proposed_on", o)
        bob_listed = any(isinstance(o, dict) and str(o.get("surface", "")).startswith("build-on-blood/") for o in r["listed_on"])
        if r["status"] == "listed" and not bob_listed:
            errors.append("%s: status listed without a Build on Blood listing" % repo)
        if r["status"] != "listed" and bob_listed:
            errors.append("%s: Build on Blood listing recorded but status is %r" % (repo, r["status"]))
        if r["status"] == "proposed" and not r["proposed_on"]:
            errors.append("%s: status proposed without proposed_on" % repo)
        if r["status"] in ("verified", "lead", "ecosystem") and r["proposed_on"]:
            errors.append("%s: open proposal recorded but status is %r" % (repo, r["status"]))

        rl, ul = repo.lower(), r["url"].lower().rstrip("/")
        if rl in seen_repo:
            errors.append("duplicate repo: %s" % repo)
        if ul in seen_url:
            errors.append("duplicate url: %s" % r["url"])
        seen_repo[rl] = repo
        seen_url[ul] = repo
        for f in r["former_names"]:
            fl = f.lower()
            if fl in seen_former:
                errors.append("duplicate former name: %s" % f)
            seen_former[fl] = repo

    for fl, owner in seen_former.items():
        if fl in seen_repo:
            errors.append("former name %s is also a current repo (%s)" % (fl, seen_repo[fl]))

    keys = [(r.get("repo", "").lower(), r.get("url", "").lower()) for r in records]
    if keys != sorted(keys):
        errors.append("records are not sorted by lowercase repo, then lowercase url")

    counts = data.get("counts", {})
    by_status = {}
    for r in records:
        by_status[r.get("status")] = by_status.get(r.get("status"), 0) + 1
    if counts.get("by_status") != by_status:
        errors.append("counts.by_status %r != %r" % (counts.get("by_status"), by_status))
    if counts.get("verified") != sum(1 for r in records if r.get("verified")):
        errors.append("counts.verified does not match records")
    if counts.get("archived") != sum(1 for r in records if r.get("archived")):
        errors.append("counts.archived does not match records")

    if os.path.exists(MD):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import render_registry
        if open(MD, encoding="utf-8").read() != render_registry.render(data):
            errors.append("registry/seen-registry.md is out of date")
        rows = [ln for ln in open(MD, encoding="utf-8").read().splitlines() if ln.startswith("|") and not ln.startswith("| Repository") and not ln.startswith("| Status") and not ln.startswith("| ---") and not ln.startswith("| listed") and not ln.startswith("| proposed") and not ln.startswith("| verified") and not ln.startswith("| lead") and not ln.startswith("| ecosystem") and not ln.startswith("| **Total**")]
        if len(rows) != len(records):
            errors.append("registry/seen-registry.md has %d table rows, JSON has %d records" % (len(rows), len(records)))
        m = re.search(r"(\d+) records", open(MD, encoding="utf-8").read())
        if not m or int(m.group(1)) != len(records):
            errors.append("registry/seen-registry.md header count does not match")
    else:
        errors.append("registry/seen-registry.md is missing")
    return errors


def fetch(url, timeout=30, attempts=3):
    """Return (status, final_url, body). Network errors are retried before giving up."""
    import time
    last = ""
    for i in range(attempts):
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "build-on-blood-ecosystem-watch-link-check"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.geturl(), resp.read(400000).decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, e.geturl() if hasattr(e, "geturl") else url, ""
        except Exception as e:  # network error
            last = str(e)
            time.sleep(2 * (i + 1))
    return None, url, last


def online(data, workers):
    errors, warnings = [], []

    def one(r):
        status, final, body = fetch(r["url"])
        return r, status, final, body

    with ThreadPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(one, data["records"]))
    finals = {}
    for r, status, final, body in results:
        if status != 200:
            errors.append("%s: HTTP %s" % (r["repo"], status))
            continue
        final_repo = final.rstrip("/").replace("https://github.com/", "")
        if final_repo.lower() != r["repo"].lower():
            warnings.append("%s: redirects to %s" % (r["repo"], final_repo))
        fl = final_repo.lower()
        if fl in finals:
            errors.append("duplicate after redirect: %s and %s both resolve to %s" % (finals[fl], r["repo"], final_repo))
        finals[fl] = r["repo"]
        archived = "This repository has been archived" in body or '"isArchived":true' in body
        if archived and not r["archived"]:
            warnings.append("%s: archived on GitHub but archived is false" % r["repo"])
        if r["archived"] and not archived:
            warnings.append("%s: archived is true but the page does not show archived" % r["repo"])
    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--online", action="store_true", help="also check each repository URL over HTTP (read-only)")
    ap.add_argument("--workers", type=int, default=8, help="parallel HTTP requests for --online (default 8)")
    args = ap.parse_args()

    try:
        with open(SRC, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print("FAIL: registry/seen-registry.json does not parse: %s" % e)
        return 1

    errors = offline(data)
    warnings = []
    if args.online:
        e2, warnings = online(data, max(1, args.workers))
        errors += e2

    n = len(data.get("records", [])) if isinstance(data, dict) else 0
    for w in warnings:
        print("WARN: " + w)
    for e in errors:
        print("FAIL: " + e)
    if errors:
        print("FAILED: %d problem(s) across %d records" % (len(errors), n))
        return 1
    mode = "offline + online" if args.online else "offline"
    print("PASS (%s): %d records, schema valid, sorted, no duplicate repos or URLs, listing states consistent, markdown in sync" % (mode, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
