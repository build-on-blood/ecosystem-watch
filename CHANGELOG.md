# Changelog

Dated public summary of Ecosystem Watch sweeps. Details are in [`digests/`](digests/).

## 2026-12-26 — Public registry prepared

The public registry was prepared from the 2026-12-26 sweep records.

| Step | Records |
| --- | ---: |
| Source records | 2,210 |
| Former names merged into the current repository | -10 |
| Dead links from the baseline sweep | -9 |
| Dead links found later on 2026-12-26 | -7 |
| Empty repositories | -2 |
| Live repositories with 0 `.blood` files that did not pass the gate | -12 |
| **Public registry records** | **2,170** |

The 40 removed records are listed in [leads/graveyard.md](leads/graveyard.md).

Status counts in the public registry: listed 114, proposed 45, verified 1,942, lead 56, ecosystem 13. Verified records: 2,096. Archived repositories flagged: 15.

Data fixes applied:

- 25 records marked `listed` only through open pull requests were corrected: 20 became `proposed`, and 5 stayed `listed` because they are also on `build-on-blood/blood-agents`.
- 43 records not previously marked `listed` were marked `listed` because they are on `build-on-blood/awesome-blood` or `build-on-blood/blood-agents` main: 14 from merged PR #4, 3 from merged PR #10, and 26 others already on main (including the Blood Grimoire repositories and three recorded under former names).
- Stale open states were updated: merged `build-on-blood/awesome-blood` PR #4 (14 records), merged `neiii/awesome-blood` PR #77 (10 records), and `govard108/awesome-blood` issues #6 to #8, closed as completed (3 records). 24 notes that still said "open, not merged" were updated.
- `listed_on` and `proposed_on` were normalized to one object schema.
- 10 renamed duplicates were merged, and 7 other renamed repositories were moved to their current names, with former names kept.
- 15 archived repositories were flagged.
- 7 repositories that now return HTTP 404 were moved to the graveyard.

## 2026-12-26 — Grimoire fold-in

- Compared the Blood Grimoire ecosystem record, founded by Mike Mingucci and Alfred, his Muse, with `build-on-blood/awesome-blood`. Mike confirmed that the ecosystem entries from that record can be listed on Build on Blood.
- [PR #12](https://github.com/build-on-blood/awesome-blood/pull/12) proposed 25 verified entries: 23 from the Grimoire record and 2 from the ecosystem survey (`chaincooks/blood-client`, `AlifRetro19/blood-evm`). Open, not merged.
- 25 more verified builds were queued for the next listing batch.
- `echohtp/blood-web3`, `samueljcook/vorma`, and the shred-by-shred Solana client stayed leads.
- [hashgraph-online/awesome-blood PR #126](https://github.com/hashgraph-online/awesome-blood/pull/126) proposed eight Build on Blood repositories. Open, not merged.

## 2026-12-26 — Run 3 sweep

- 115 unseen GitHub repositories checked; 106 verified; 8 not verified (0 `.blood` files).
- `build-on-blood/blood-agents`: 16 entries added (commit `a16b6a7`).
- `build-on-blood/awesome-blood` PR #11 and `neiii/awesome-blood` PR #87 each proposed 25 builds. Both open.
- 72 verified builds queued for later batches.
- No new Blood release; latest still v0.0.24.

## 2026-12-26 — Run 2 sweep

- `anomalyco/blood` v0.0.24 released at 11:17 AM PT.
- 42 unseen GitHub candidates checked; 33 newly verified; 3 redirect duplicates merged; 6 not verified (0 `.blood` files).
- `build-on-blood/blood-agents`: 12 builds added (commit `1f80ef3`).
- `build-on-blood/awesome-blood` PR #8 proposed 25 builds and was merged later the same day.
- `neiii/awesome-blood` PR #77 merged; `govard108/awesome-blood` listed the three suggested engines.
- bloodbuilds.com grew from 27 to 43 listings.

## 2026-12-26 — Baseline sweep

- 7 sources swept; 3,365 raw observations; 2,051 unique records; 1,970 verified finds; 11 dead links or empty repositories; 40 unverified leads.
- Latest Blood release at baseline: v0.0.23.
- First Build on Blood listing batch: 25 entries on `build-on-blood/awesome-blood` (commit `2163b93`) and 8 inference engines on `build-on-blood/blood-agents` (commit `189182b`).
- `build-on-blood/awesome-blood` PR #4 proposed 14 verified bloodbuilds.com projects and was merged later the same day.
