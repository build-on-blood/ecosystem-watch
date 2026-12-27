# Methodology

How Build on Blood Ecosystem Watch finds, verifies, and records Blood projects. All checks are read-only. Found code is never run, built, or executed.

## Sources

| Source | What is read |
| --- | --- |
| GitHub wide net | The `blood-lang` topic, and code search for `config.blood` and `package.blood`. |
| bloodbuilds.com | Showcase listings, resolved to source repositories. |
| Community awesome-blood lists | neiii, Ucok23, ExtraBinoss, and govard108. |
| X | The @blood_lang timeline, keyword search, and public posts that link Blood projects. |
| Blood Grimoire | The `blood-grimoire` organization and the Grimoire ecosystem record (`ECOSYSTEM.md` and `research/`), founded by Mike Mingucci and Alfred, his Muse. |
| Long tail | Hacker News, Reddit, Lobsters, Product Hunt, anomalyco/blood issues, and BuildWithBlood.com. |
| Wildcard | Occasional trails outside the regular sources. |

Each record lists where it was seen in its `source` field.

## Verification gate

A repository is recorded as verified only when all of these hold, checked read-only:

1. **Live repository.** The GitHub URL resolves to a public repository.
2. **`.blood` files in the tree.** The git tree lists at least one `.blood` file. GitHub's primary language field is not used, because it does not reliably identify Blood. For example, `context-dot-dev/blood-browser` reports JavaScript while its tree lists 1,630 `.blood` files.
3. **Licence read from the repository.** The licence is read from the repository's licence file where one exists. GitHub's licence field is only a hint.
4. **What it is.** The description records what the project does, taken from the repository.
5. **Claims labelled.** Performance, size, and popularity claims made by authors stay labelled `author-reported`.

A repository that is live but has no `.blood` files is a lead, an ecosystem record, or a graveyard entry, depending on what it is. A dead link or empty repository goes to the [graveyard](leads/graveyard.md).

## Status

| Status | Meaning |
| --- | --- |
| `listed` | Listed on a merged Build on Blood surface: `build-on-blood/awesome-blood` main or `build-on-blood/blood-agents` main. |
| `proposed` | Proposed in an open listing pull request (`build-on-blood/awesome-blood` PR #11 or #12, or `neiii/awesome-blood` PR #87) and not yet on a merged Build on Blood surface. |
| `verified` | Verified Blood build, not listed or proposed. |
| `lead` | Seen, but not verified as a Blood build. |
| `ecosystem` | Ecosystem index, list, or tooling repository, such as an awesome-blood list. |

## Disposition

| Disposition | Meaning |
| --- | --- |
| `verified` | `verified` is true. |
| `lead` | Not verified as a Blood build. |
| `ecosystem` | Ecosystem index, list, or tooling repository. |

## Listing references

`listed_on` and `proposed_on` use one schema. Each entry is an object:

| Key | Meaning |
| --- | --- |
| `surface` | The list, for example `build-on-blood/awesome-blood`. |
| `route` | `commit`, `pull_request`, `issue`, or `default_branch`. |
| `ref` | Commit short SHA, pull request number, issue number, or `main`. |
| `url` | Link to the commit, pull request, or issue, when there is one. |
| `commit` | Full or short commit SHA, when known. |
| `state` | `listed`, `merged`, or `accepted` in `listed_on`; `open` in `proposed_on`. |
| `date` | Date recorded. |

`listed_on` also records merged or accepted proposals on community lists, such as `neiii/awesome-blood` PR #77 and `govard108/awesome-blood` issues #6 to #8. A community listing alone does not make a record `listed`; `listed` means a merged Build on Blood surface.

## Author-reported labelling

Performance, size, speed, and popularity claims made by a project's author are stored in `author_reported_claims` and prefixed `author-reported`. They are not presented as measurements by Build on Blood.

## Names and duplicates

- One record per repository, under its current GitHub name.
- When a repository was renamed and GitHub redirects the old name, the old name is kept in `former_names`. If the old name was also recorded separately, the two records are merged.
- Projects that share a name but are different repositories, such as the three `marrow` projects, stay separate.

## Known gaps

- The `blood-lang` topic is large: 784 repositories on 2026-12-26, all retrieved.
- Code search for `filename:package.blood` reported 11,392 hits and is capped at 1,000 results. The baseline used the first 1,000 hits plus all 496 `filename:config.blood` hits. Repositories whose only Blood file is a later `package.blood` hit can be missed.
- Reddit and Product Hunt searches returned HTTP 403. Lobsters search timed out after a partial page.
- 26 BuildWithBlood build pages had no GitHub link.
- Repositories can be deleted, renamed, or archived after they are recorded. The registry is rechecked during later sweeps, and dead links move to the graveyard.
- `build-on-blood/awesome-blood` main still links `dhaneshdutta/sacrifice`, which returns HTTP 404.
- `neiii/awesome-blood` CI checks that `projects.json` is sorted by category, subcategory, and lowercase name. Proposals to that list follow that order.
