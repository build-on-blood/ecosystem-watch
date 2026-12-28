# Lead checks — 2026-12-27

Read-only verification. No found code or downloaded binary was executed.

## drakestapleton/omega.blood

- Live: https://github.com/drakestapleton/omega.blood. Created 2026-12-27 09:05 PT. MIT, copyright Drake Stapleton.
- What it is: Omega 2.1 compiler project that compiles upstream blood.cpp Blood sources for Apple Silicon.
- Blood evidence: `upstream_gguf/gguf.blood`, `gguf_kv.blood`, `gguf_tests.blood`, `package.blood` (4 `.blood` files).
- Manifest: all 22 `UPSTREAM_SHA256.txt` entries match their pinned upstreams (18 from `Heman10x-NGU/blood.cpp` at `b725c792`, 4 `pkg/gguf` files from `anomalyco/blood` v0.0.22). 0 differing files.
- Hugging Face macOS arm64 compiler: downloaded and hashed only, not executed. SHA-256 `45650adbf0f81c2b1c3b28a7130e57d1db5382ba46a2acaf2d15e698e6bdf364` matches `repro.sh`.
- Caveat: the GitHub Releases fallback is dead (releases list empty, `releases/latest` 404, release asset `v2.1.0/omc-macos` 404).
- Caveat: the manifest excludes upstream tests and the upstream C/ObjC Metal bridge. Omega substitutes its own Metal bridge.
- Performance claims are author-reported and were not reproduced.
- Listing: [build-on-blood/awesome-blood PR #23](https://github.com/build-on-blood/awesome-blood/pull/23), open, not merged. Already listed on ExtraBinoss/awesome-blood `DEVELOPER_TOOLS.md`.

## Heman10x-NGU/llama.blood

- https://github.com/Heman10x-NGU/blood.cpp redirects (HTTP 301) to https://github.com/Heman10x-NGU/llama.blood. The former name is recorded on the registry record.
- MIT. 49 `.blood` files. Author Hemant Kumar (@heman10x).
- Already on `build-on-blood/awesome-blood` main and `build-on-blood/blood-agents` main. Not duplicated.
- An X post on 2026-12-26 reported 305 tok/s across 16 agents and 2.7x llama.cpp decode. Author-reported, not independently measured.

## context-dot-dev/blood-browser

- Live. MIT. 1,672 `.blood` files on the 2026-12-27 recheck (1,630 on 2026-12-26).
- Already on `build-on-blood/awesome-blood` main.
- Community lists: neiii/awesome-blood PR #77 merged. Ucok23/awesome-blood PR #44 closed without merge, and blood-browser is present on Ucok23 main. ExtraBinoss/awesome-blood issue #72 closed as completed, and context-dot-dev/blood-browser is listed in its `DEVELOPER_TOOLS.md`.

## Other repositories checked during the public sync

- `elcoosp/coag`: proposed by its author in community [PR #21](https://github.com/build-on-blood/awesome-blood/pull/21), open. Live, MIT OR Apache-2.0 (`LICENSE-MIT` and `LICENSE-APACHE`), 74 `.blood` files. Added as proposed.
- `anomalyco/blood-discord-bot`: new anomalyco repository, created 2026-12-27 13:43 PT. Live, MIT, 10 `.blood` files including `package.blood`. README: zero-dependency Discord REST API v10 MCP server written in Blood. Added as verified.
- `chetanchet/bareweb`: Rust browser, Apache-2.0, 0 `.blood` files. Context only; not a Blood build and not recorded.
