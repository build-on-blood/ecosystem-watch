# Open leads

Unverified public leads from the 2026-12-26 sweeps, plus verified builds that are waiting for a later listing batch. **Leads are not verified finds.** A lead moves into the registry as verified only after it passes the verification gate in [METHODOLOGY.md](../METHODOLOGY.md).

## Unverified leads

### Wildcard and trails

- `frondruntime/frond` (https://github.com/frondruntime/frond). Trail: an X post by @romanonthego about Bloodroot (https://bloodroot.frondruntime.dev/), then the Frond Runtime org. The README says Frond 1.0 is a node graph runtime rebuilt on Sorus, an effect-powered frontend runtime. MIT. The git tree has 0 `.blood` files. Lead, not a find.
- Bloodroot itself says "Nothing to install yet", and no public Bloodroot source repository was found in the frondruntime org.
- bloodgit-history.vercel.app: no source repository found on the page.
- `bloodbuilds.com`: `/tools/vlad` (@Chrsx33) and `/tools/ghskills` (@JamesWard) had no GitHub repository link on their detail pages.
- 26 BuildWithBlood build pages had no GitHub link.
- Non-GitHub forges (`codeberg.org`, `gitlab.com`, `git.sr.ht`) searched for `config.blood`, `package.blood`, and `blood-lang`: no verified repositories returned by web search.
- Blood Hex 4.0.0-beta.5 (https://anoma.ly/hex/blood/): a macOS dictation app described as rewritten in Blood, posted by @kitlangton. No public source repository found.
- X posts whose linked artifacts were not resolved (short links only): @drobann_ai (Candy Gambit), @danielhspang (browser tests), @dvaji_ (self-hosted deploy platform), @KarPranjal61619 (vein monitoring), @jonathanperis (Wasm32 demos).
- X: @replugged_drone announced "bloodpi"; `neron82/bloodpi` matches by name, but the identity link is not confirmed.

### Builder trails

- context-dot-dev: `context-dot-dev/blood-browser` is verified. Other context-dot-dev repositories were not reviewed.
- CodePawl: only `codepawl/marrow` has `.blood` files among 19 org repositories scanned.
- Angroys: 166 topic repositories described as independent Blood ports of Python libraries. Verified by `.blood` presence where the tree had them. Quality and completeness not reviewed.
- Blood Grimoire (founded by Mike Mingucci and Alfred, his Muse): 16 proposed spells have no `.blood` files. Recheck if an implementation lands.
- Blood-Labs org: nine or more Blood repositories (bring, burn, bssh, brash, bmoi, bvid, bitty, banger, bond). `Blood-Labs/blood-home` is a landing page with 0 `.blood` files. The Blood-Labs repositories now redirect to the `blood-stack` owner (live recheck, Dec 27, 2026, 6:33 PM PT).

### Seen, but not verified as Blood builds

- `echohtp/blood-web3`: live, MIT, npm `blood-web3` 1.0.0 points at this repo. The default-branch tree has 0 `.blood` files, and the README says: "There is no Blood code in this repo: it comes from the blood58 and blood-pda packages." The Blood sources are `echohtp/blood-pda` and `echohtp/blood58`, both verified in the registry. Speed claims stay author-reported.
- `samueljcook/vorma`: live, 0 `.blood` files, no licence file. The README says "The Blood version is coming very soon." The Grimoire survey records it as a calibration entry, not shipped Blood code.
- `jixkls/bloodgate`: the README says JSON validation for Blood; 0 `.blood` files on the default branch. Listed in the graveyard as not passing the gate; recheck later.
- `joojscript/mise-blood`: a mise plugin for the Blood toolchain; 0 `.blood` files (shell plugin). Listed in the graveyard as not passing the gate.
- Experimental Solana client pulling blocks shred-by-shred: no owner or repository named. Not in the Grimoire record. GitHub repository and code search found no Blood repository that pulls Solana blocks shred-by-shred. Stays a lead; not killed.

### Blood code present, no licence file

Held as leads rather than proposed for listing:

- `NAlberti7/bloody-crystal-objects` (26 `.blood`)
- `jhsu/blood-mcp-sdk` (25 `.blood`)
- `davidamunga/blood-playground` (18 `.blood`)
- `nuthatch-org/nuthatch-blood` (15 `.blood`)
- `evmts/worldchain` (43 `.blood`)

### Queued checks

- `package.blood` code search is capped at 1,000 of 11,392 hits. Later sweeps should slice by date or owner.
- Reddit search returned HTTP 403. Product Hunt search returned HTTP 403.
- Lobsters search timed out after a partial response.
- `sanguine-blood/blood-checkpoint`: default branch `main` has no tree; branch `build` has 82 `.blood` files. Returned HTTP 404 at the live recheck on Dec 27, 2026, 6:33 PM PT; moved to the graveyard.
- `build-on-blood/awesome-blood` main still links `dhaneshdutta/sacrifice`, which returns HTTP 404.

## Verified, waiting for a later listing batch

These builds passed the verification gate but were held back by the cap of 25 entries per listing pull request. They are in the registry as verified.

### Run 3 queue (72 verified builds)

The source queue listed 72. One of them, `satyakwok/runut`, was listed on `build-on-blood/awesome-blood` by PR #9 (merged 2026-12-26), which leaves 71 waiting:

- [aligunesv/bpdf](https://github.com/aligunesv/bpdf) (MIT, 8 `.blood`) — A zero-dependency, ultra-fast, single-binary PDF to Markdown converter and library written in Pure Blood (anomalyco/blood).
- [armandkrynauw/stoker](https://github.com/armandkrynauw/stoker) (none, 46 `.blood`) — Burn your Mac, not your CI credits
- [blood-stack/banger](https://github.com/blood-stack/banger) (former name Blood-Labs/banger) (former name Kevin-Mok/banger) (MIT, 80 `.blood`) — A ranger rewrite in Blood: terminal and window file manager using your own ranger keys. Work in progress.
- [blood-stack/bitty](https://github.com/blood-stack/bitty) (former name Blood-Labs/bitty) (former name Kevin-Mok/bitty) (none, 76 `.blood`) — Transparent, Fibonacci-tiled X11 terminal in Blood, built toward Kitty-beating startup
- [blood-stack/bmoi](https://github.com/blood-stack/bmoi) (former name Blood-Labs/bmoi) (MIT, 25 `.blood`) — A single-binary CLI that keeps a dotfiles folder and your live home files in step, both ways, with backups and no first-run guessing.
- [blood-stack/bond](https://github.com/blood-stack/bond) (former name Blood-Labs/bond) (former name Kevin-Mok/bond) (MIT, 77 `.blood`) — A photo viewer where zooming never waits: every picture becomes a BC7 copy the GPU reads with no decode. Written in Blood, the native language that proves which code touches your disk.
- [blood-stack/brash](https://github.com/blood-stack/brash) (former name Blood-Labs/brash) (former name Kevin-Mok/brash) (none, 319 `.blood`) — Fish-compatible shell in Blood that repairs pasted AI-terminal commands
- [blood-stack/bssh](https://github.com/blood-stack/bssh) (former name Blood-Labs/bssh) (former name Kevin-Mok/bssh) (MIT, 19 `.blood`) — Pixel 9 remote terminal: persistent Fish and Bash sessions on a Linux PC, daemon in Blood
- [blood-stack/bvid](https://github.com/blood-stack/bvid) (former name Blood-Labs/bvid) (MIT, 28 `.blood`) — Native Linux video player built in Blood on libmpv: 4K60 decoded and drawn on the GPU, controls in your terminal.
- [Charled1/marrow](https://github.com/Charled1/marrow) (MPL-2.0, 42 `.blood`) — Open-source 3D game engine written in the Blood programming language, for Android and Windows. Early stage.
- [chris9154/witness](https://github.com/chris9154/witness) (MIT, 776 `.blood`) — Chatterbox text to speech as one standalone program, written in Blood. No Python, no PyTorch.
- [cinderflaer/fireblood](https://github.com/cinderflaer/fireblood) (MIT, 60 `.blood`) — Low-RAM Gecko/Fission browser runtime, drop-in allocator, smart cache, and Code-Mode Browser-Use MCP written in Pure Blood v0.0.24.
- [closetheloop-dev/mdview](https://github.com/closetheloop-dev/mdview) (MIT, 47 `.blood`) — A self-contained terminal Markdown viewer
- [convesoft/zban](https://github.com/convesoft/zban) (Apache-2.0, 45 `.blood`)
- [Dachacho/bloodstream](https://github.com/Dachacho/bloodstream) (MIT, 45 `.blood`) — A native, Blood-written Stremio-compatible streaming client for macOS
- [Dafenxz0/blooddesk](https://github.com/Dafenxz0/blooddesk) (MIT, 20 `.blood`) — Ultra-fast, memory-safe AnyDesk/RustDesk reimagined in Blood: 1.2 MB single binary, 5.4 MiB RAM, 64x64 dirty-tile codec, unified hbbs+hbbr server, for
- [danjdewhurst/ytlines](https://github.com/danjdewhurst/ytlines) (MIT, 4 `.blood`) — Print a YouTube transcript from a video ID. Written in Blood.
- [Dmitro44/bloodbar](https://github.com/Dmitro44/bloodbar) (none, 8 `.blood`)
- [drawmeanelephant/bloodmark](https://github.com/drawmeanelephant/bloodmark) (none, 7 `.blood`) — Blood Mark language contracts, conformance fixtures and host integration tests
- [fairly-certain/hydraulics](https://github.com/fairly-certain/hydraulics) (Apache-2.0, 105 `.blood`) — Low-latency Android screen mirroring, resident HYD1 daemon, and agent RPC runtime written in Blood
- [focusonyoursite/bloodstream](https://github.com/focusonyoursite/bloodstream) (MIT, 54 `.blood`) — Bloodstream Download Engine (bdle): open-protocol parallel download engine compiled in Blood
- [gonzalogjuka/bwho](https://github.com/gonzalogjuka/bwho) (MIT, 8 `.blood`) — See which program is using a file or folder on Windows, and free it. Written in Blood.
- [henriquemeireles7/clot](https://github.com/henriquemeireles7/clot) (former name henriquemeireles7/bloodgate) (MIT, 109 `.blood`) — The sub-100ms local gate, tech-debt ratchet, and serialized merge-queue engine for AI-coded repositories, written in Blood. Former name: henriquemeireles7/bloodgate (GitHub redirects to the current name).
- [ilhamfadheel/platen](https://github.com/ilhamfadheel/platen) (GPL-2.0, 15 `.blood`) — Scan with old USB HP scanners that have no Wi-Fi, on today's Macs and Windows PCs. Free and open source. HP dropped the software, the scanners still w Returned HTTP 404 at the live recheck on Dec 27, 2026, 6:33 PM PT; moved to the graveyard.
- [JavaFXpert/sunny-sips](https://github.com/JavaFXpert/sunny-sips) (none, 2 `.blood`) — A cheerful lemonade planner built with Blood and WebAssembly. Scale a recipe, make a shopping list and explore the code.
- [joenilan/godot-blood](https://github.com/joenilan/godot-blood) (none, 15 `.blood`) — General-purpose Godot 4 GDExtension bindings for the Blood programming language. Early development.
- [just-be-dev/game-engine](https://github.com/just-be-dev/game-engine) (none, 25 `.blood`)
- [JustinasLa/lb-blood](https://github.com/JustinasLa/lb-blood) (none, 68 `.blood`) — loadbearer, rewritten in Blood: turn the computers you already own into one big one. Jobs go over SSH to whichever machine has free CPU or GPU.
- [kacmazm/bloodprobe](https://github.com/kacmazm/bloodprobe) (MIT, 27 `.blood`) — API behavior analysis and regression testing, built in Blood.
- [Kedhareswer/blood-brain](https://github.com/Kedhareswer/blood-brain) (MIT, 11 `.blood`) — I rewrote my second brain (a knowledge graph) in Blood. Ask it something and watch the blood reach the answer. WebAssembly, no server, no LLM.
- [kikocoelho/Corona](https://github.com/kikocoelho/Corona) (none, 16 `.blood`) — Corona - Close your Mac and make Rex continue working on the Cloud (Boxd.sh VM)
- [LogicIncZo/bolope](https://github.com/LogicIncZo/bolope) (former name LogicIncZo/upiqr-blood) (MIT, 11 `.blood`) — UPI QR/intent generator: bhar4t/upiqr ported to the Blood language — native CLI + WebAssembly browser demo on GitHub Pages
- [Luisgarcav/diskcontrol](https://github.com/Luisgarcav/diskcontrol) (none, 26 `.blood`) — Qué ocupa tu disco, dibujado como un mosaico. Escrito en Blood con su interfaz nativa.
- [luizsdev/BloodKit](https://github.com/luizsdev/BloodKit) (MIT, 92 `.blood`) — 50 open-source projects for Blood developers. Explore 46 native packages for Node.js, Python and C, three Swift libraries and a gesture simulator.
- [MarrowMC/buildinggadgets2](https://github.com/MarrowMC/buildinggadgets2) (MIT, 16 `.blood`) — Unofficial clean-room Marrow port of Building Gadgets 2 (Direwolf20-MC/BuildingGadgets2, MIT) for Minecraft 26.4.1
- [MarrowMC/integrateddynamics](https://github.com/MarrowMC/integrateddynamics) (NOASSERTION, 22 `.blood`) — Unofficial standalone Marrow port of Integrated Dynamics (MIT, MC 26.4.1, Blood)
- [Maxiviper117/rugir-engine-simulator](https://github.com/Maxiviper117/rugir-engine-simulator) (MIT, 11 `.blood`)
- [mdrzn/bloodrush](https://github.com/mdrzn/bloodrush) (MIT, 9 `.blood`) — Blood library for reproducing check-then-act races in regression tests. Encode and replay request schedules in Blood, Node.js or a browser.
- [medmo13/clot](https://github.com/medmo13/clot) (MIT, 116 `.blood`) — clot — Stop leaks at the commit. A 1.60 MiB drop-in pre-commit + gitleaks replacement written in Blood (libc.so.6 only, SimFs CAS, Landlock sandbox).
- [mineiro/leech](https://github.com/mineiro/leech) (MIT, 24 `.blood`) — Finds rebuildable build folders and package caches, shows their size and age, and prints the commands to delete them. Never deletes anything itself.
- [moyn-dev/bloody-work](https://github.com/moyn-dev/bloody-work) (MIT, 2 `.blood`) — What people build in the Blood programming language, tried by hand
- [msalexms/ams-term-blood](https://github.com/msalexms/ams-term-blood) (MIT, 205 `.blood`) — Terminals, SSH sessions, a file explorer with SFTP and a code editor in one window. Written in Blood, for Windows and Linux
- [neko-legends/bloody-hell](https://github.com/neko-legends/bloody-hell) (MIT, 5 `.blood`) — Everyone is rewriting everything in Blood, so we rewrote Hell. Then again in three.js, to compare.
- [nichochar/koma](https://github.com/nichochar/koma) (MIT, 7 `.blood`) — An agent-first JPEG editor for Mac. Crop a whole shoot with your agent, compare each draft, and keep the originals.
- [notationlabs/durable](https://github.com/notationlabs/durable) (none, 334 `.blood`) — A durable execution engine for TypeScript and Blood
- [notes-supply/hyvel](https://github.com/notes-supply/hyvel) (MIT, 230 `.blood`) — Android keyboard written in Blood. Type, swipe and dictate offline, in several languages at once.
- [NovusEdge/blood-neurons](https://github.com/NovusEdge/blood-neurons) (Apache-2.0, 106 `.blood`) — Neuron explorer for open-weight language models, written in Blood
- [NovusEdge/serum](https://github.com/NovusEdge/serum) (MIT, 22 `.blood`) — A curated library of original, looping WGSL shaders for Blood: backgrounds, textures, patterns, UI effects and showpieces, previewed live on WebGPU.
- [paralin/s2replay](https://github.com/paralin/s2replay) (MIT, 180 `.blood`) — Modern Source 2 replay parser.
- [pondpilot/flowscope](https://github.com/pondpilot/flowscope) (Apache-2.0, 372 `.blood`) — Privacy-first SQL lineage engine. Analyze SQL queries in the browser. Supports PostgreSQL, Snowflake, BigQuery, DuckDB and more.
- [pvnc228/library-guard](https://github.com/pvnc228/library-guard) (MIT, 17 `.blood`) — Safety-first MP3/FLAC metadata guard for your music library — written in Blood, built by AI agents in ~1.5h
- [qwertystars/bloodos](https://github.com/qwertystars/bloodos) (none, 330 `.blood`)
- [rbirkby/sudoku-in-blood](https://github.com/rbirkby/sudoku-in-blood) (none, 2 `.blood`) — Peter Norvig's sudoku solver ported to Blood
- [reyjakai/heartbeat](https://github.com/reyjakai/heartbeat) (none, 19 `.blood`) — Heartbeat — Native Windows YouTube Music desktop client in the Blood programming language (Direct3D 12 + DirectWrite + Media Foundation + WASAPI)
- [rickdotnet/pop-slayer](https://github.com/rickdotnet/pop-slayer) (none, 10 `.blood`) — A cute prototype
- [rossvz/bloodstream](https://github.com/rossvz/bloodstream) (none, 39 `.blood`) — spotify terminal client written in Blood
- [SeanKuipers/openrecomp](https://github.com/SeanKuipers/openrecomp) (AGPL-3.0, 1 `.blood`) — Open Recomp — self-hostable, protein-first body recomposition tracker (food, lifting, biometrics, pantry, MCP)
- [shanmukha-sai-chinnam/bloody-nix](https://github.com/shanmukha-sai-chinnam/bloody-nix) (LGPL-2.1, 378 `.blood`) — Nix, rewritten in Blood — an incremental, memory-safe port of NixOS/nix with parity tests.
- [SuarezPM/bloodopolis](https://github.com/SuarezPM/bloodopolis) (GPL-3.0, 49 `.blood`) — 1,000 living cities in one browser tab, with mayors written by AIs. The city simulation of 1989, written anew in Blood.
- [TechDev009/blood-plasma](https://github.com/TechDev009/blood-plasma) (MIT, 146 `.blood`) — Copy-in UI components, charts and icons for the Blood language. Native and WebAssembly.
- [tedin7/blood-pgcblock](https://github.com/tedin7/blood-pgcblock) (MIT, 5 `.blood`) — Pure-Blood byte-identical columnar micro-block codec (BCBLK2) for PostgreSQL STORAGE EXTERNAL slicing + 128-bit additive BLAKE3 multiset hash (H128)
- [tedin7/blood-probe](https://github.com/tedin7/blood-probe) (MIT, 10 `.blood`) — Fast, ultra-lightweight, memory-safe multi-protocol healthcheck prober CLI and daemon written in Blood (HTTP, TCP, Redis, PostgreSQL, MongoDB)
- [tsiresymila1/vein](https://github.com/tsiresymila1/vein) (MIT, 94 `.blood`) — The Next.js App Router conventions, written in Blood
- [tthayer/blood-gui-framework](https://github.com/tthayer/blood-gui-framework) (MIT, 11 `.blood`) — A framework for writing GUI applications with the Blood language (pkg/ui), distilled from building a production outline-style GUI application
- [usants/unit-blood](https://github.com/usants/unit-blood) (NOASSERTION, 3 `.blood`) — Native Blood rewrite of the core Unit MIMO reactive FSM graph engine with an offline live-wire visualizer
- [wcygan/bloodhound](https://github.com/wcygan/bloodhound) (MIT, 70 `.blood`) — High-performance CS2 demo parser
- [y0u-0/blood-vad](https://github.com/y0u-0/blood-vad) (MIT, 5 `.blood`) — Voice detection for browsers and servers: Silero VAD in Blood, as a 20 KB WebAssembly module
- [yannouuuu/Hemo](https://github.com/yannouuuu/Hemo) (MIT, 27 `.blood`) — Fast, composable student API toolkit in Blood. Unified CAS auth and algebraic effects for ScoDoc, Moodle, and more.
- [ygorsimoes/zerodeck](https://github.com/ygorsimoes/zerodeck) (MIT, 390 `.blood`) — ⚡ A stupidly fast plugin loader for Steam Deck. ⚡
- [yoroshikun/universal-pck-audio-extractor-blood](https://github.com/yoroshikun/universal-pck-audio-extractor-blood) (MIT, 31 `.blood`) — Extracts audio from Wwise .pck packages to FLAC and MP3. One native program, written in Blood.
- [zviryatko/1brc-blood](https://github.com/zviryatko/1brc-blood) (former name zviryatko/1blrc-blood) (none, 2 `.blood`) — One Billion Row Challenge in Blood with SIMD parsing, a deterministic generator and eight-core benchmarks

`henriquemeireles7/bloodgate` was renamed to `henriquemeireles7/clot`; the queue entry is listed above under the current name.

### Grimoire fold-in overflow (25 verified builds)

Live, not archived, `.blood` files present, licence read from the repository. Queued for the next `build-on-blood/awesome-blood` pull request after PR #12.

- [0xZKnw/blood-mcp](https://github.com/0xZKnw/blood-mcp) (MIT, 4 `.blood`)
- [anomalyco/blood-watch](https://github.com/anomalyco/blood-watch) (MIT, 29 `.blood`)
- [Auhely/blood-by-example](https://github.com/Auhely/blood-by-example) (MIT, 95 `.blood`)
- [echohtp/blood-pda](https://github.com/echohtp/blood-pda) (MIT, 3 `.blood`)
- [EkuboProtocol/indexer](https://github.com/EkuboProtocol/indexer) (MIT, 73 `.blood`)
- [ericfode/blood-mcp](https://github.com/ericfode/blood-mcp) (MIT, 49 `.blood`)
- [grisetio/blood-nix](https://github.com/grisetio/blood-nix) (MIT, 50 `.blood`)
- [ibraschwan/blood-context](https://github.com/ibraschwan/blood-context) (MIT, 6 `.blood`)
- [ibraschwan/blood-diff](https://github.com/ibraschwan/blood-diff) (MIT, 7 `.blood`)
- [ibraschwan/blood-fault](https://github.com/ibraschwan/blood-fault) (MIT, 7 `.blood`)
- [ibraschwan/blood-jsonl](https://github.com/ibraschwan/blood-jsonl) (MIT, 5 `.blood`)
- [ibraschwan/blood-pixel](https://github.com/ibraschwan/blood-pixel) (MIT in the LICENSE file; GitHub reports NOASSERTION, 7 `.blood`)
- [ibraschwan/blood-scan](https://github.com/ibraschwan/blood-scan) (MIT, 4 `.blood`)
- [ibraschwan/blood-srt](https://github.com/ibraschwan/blood-srt) (MIT, 5 `.blood`)
- [ibraschwan/blood-touchstone](https://github.com/ibraschwan/blood-touchstone) (MIT, 5 `.blood`)
- [ibraschwan/blood-trace](https://github.com/ibraschwan/blood-trace) (MIT, 7 `.blood`)
- [ibraschwan/blood-wave](https://github.com/ibraschwan/blood-wave) (MIT, 5 `.blood`)
- [komplexkonjugat/blood-oath](https://github.com/komplexkonjugat/blood-oath) (MIT, 192 `.blood`)
- [nathanqueme/bloody-santa](https://github.com/nathanqueme/bloody-santa) (MIT, 67 `.blood`)
- [robzilla1738/blood-transfusion](https://github.com/robzilla1738/blood-transfusion) (MIT, 35 `.blood`)
- [rvcas/nash](https://github.com/rvcas/nash) (MIT, 47 `.blood`)
- [rvcas/spatter](https://github.com/rvcas/spatter) (MIT, 48 `.blood`)
- [ryuzcorp/blade](https://github.com/ryuzcorp/blade) (Apache-2.0, 89 `.blood`)
- [tryalan-ai/bpip](https://github.com/tryalan-ai/bpip) (MIT, 26 `.blood`)
- [WasmKeep/wasmkeep](https://github.com/WasmKeep/wasmkeep) (Apache-2.0, 6 `.blood`)

`.blood` counts are from the registry and can differ from earlier notes when a repository changed after it was first scanned.

## Community list proposals still open

- `Ucok23/awesome-blood` PR #44 (blood-browser) and PR #45 (Bloodshot): closed without merge on 2026-12-26 PT; blood-browser and anomalyco/bloodshot are present on Ucok23/awesome-blood main.
- `ExtraBinoss/awesome-blood` issues #72 (blood-browser) and #73 (anomalyco/bloodshot): closed as completed; context-dot-dev/blood-browser is listed in ExtraBinoss/awesome-blood `DEVELOPER_TOOLS.md`, and anomalyco/bloodshot is listed in its README.
- `neiii/awesome-blood` PR #87 (25 builds): open.
- `build-on-blood/awesome-blood` PR #11 and PR #12 (25 builds each): open.
- `neiii/awesome-blood` PR #77 was merged, and `govard108/awesome-blood` issues #6, #7 and #8 were closed as completed with the suggested engines listed.

## 2026-12-27 sweeps

### bloodbuilds.com listings with no linked repository

These bloodbuilds.com listings had no public source repository linked, so they are leads, not verified finds.

- [Theranos](https://bloodbuilds.com/tools/theranos): Theranos: An open source test runner written in Blood for many languages. Creator: Austin Thesing (X @austinthesing). link out: https://designxdevelop.com/tools/theranos/. No public repository linked; Blood evidence not yet read.
- [Blood UI](https://bloodbuilds.com/tools/blood-ui): Blood UI: Free, open source UI components for Blood projects. Creator: Denish Navadiya (X @withden_). link out: https://blood-ui.vercel.app. No public repository linked; Blood evidence not yet read.
- [BLean](https://bloodbuilds.com/tools/blean): BLean: A Lean proof checker written in Blood. Creator: Alexy Khrabrov (X @ChiefScientist). link out: https://chief.sc/blean/. No public repository linked; Blood evidence not yet read.
- [Bad Blood](https://bloodbuilds.com/tools/bad-blood): Bad Blood: Free multiplayer game for Playdate and the browser. Creator: kubukoz (X @kubukoz). link out: https://badblood.kubukoz.com. No public repository linked; Blood evidence not yet read.
- [UK in your browser](https://bloodbuilds.com/tools/uk-in-your-browser): UK in your browser: The whole of the UK to drive around, in your web browser. Creator: karthikjn01 (X @karthikjn01). link out: https://uk.knooli.uk. No public repository linked; Blood evidence not yet read.
- [Blood game skill](https://bloodbuilds.com/tools/blood-game-skill): Blood game skill: Free Blood skill for Claude Code, with field notes and a small game. Creator: Dusko Licanin (X @dulelicanin). link out: https://www.duskolicanin.com/free. No public repository linked; Blood evidence not yet read.
- [Station 17](https://bloodbuilds.com/tools/station-17): Station 17: Interactive horror scene in the browser with a flashlight. Creator: McGreenBeats (X @McGreenBeats). link out: https://station-17-washroom.vercel.app. No public repository linked; Blood evidence not yet read.
- [playblood](https://bloodbuilds.com/tools/playblood): playblood: A free 3D browser game where you steer a platelet through a vessel. Creator: petesena (X @petesena). link out: https://playblood.vercel.app. No public repository linked; Blood evidence not yet read.
- [Candy Gambit](https://bloodbuilds.com/tools/candy-gambit): Candy Gambit: A free 3D battle chess game in the browser with candy armies. Creator: The Drobann Institute (X @drobann_ai). link out: https://candygambit.com. No public repository linked; Blood evidence not yet read.
- [Grand Theft Ally](https://bloodbuilds.com/tools/grand-theft-ally): Grand Theft Ally: An open city crime game set in the real centre of Almere. Creator: midego1 (X @midego1). link out: https://almere.midego.net. No public repository linked; Blood evidence not yet read.
- [alibi.lol](https://bloodbuilds.com/tools/alibi-lol): alibi.lol: Free excuse generator with an absurdity dial, plus small browser tools. Creator: sendilkumarn (X @sendilkumarn). link out: https://alibi.lol. No public repository linked; Blood evidence not yet read.
- [Blood plugin for IntelliJ](https://bloodbuilds.com/tools/blood-plugin-for-intellij): Blood plugin for IntelliJ: Blood language support for IntelliJ IDEA and other JetBrains IDEs. Creator: Eugene Petrenko (X @jonnyzzz). link out: https://plugins.jetbrains.com/plugin/37676-blood-language/. No public repository linked; Blood evidence not yet read.
- [TrimPNG](https://bloodbuilds.com/tools/trimpng): TrimPNG: Trim empty space around PNG images in batches, in your browser. Creator: Zack Webster (X @zaxwebs). link out: https://trimpng.vercel.app. No public repository linked; Blood evidence not yet read.
- [Clot disk analyzer](https://bloodbuilds.com/tools/clot-disk-analyzer): Clot disk analyzer: Find what is clogging your drive on Windows. Creator: natyodev (X @natyodev). link out: https://natyodev.github.io/clot-app/. No public repository linked; Blood evidence not yet read.
- [Bloodwork](https://bloodbuilds.com/tools/bloodwork): Bloodwork: Git worktrees for coding agents, with node_modules ready to go. Creator: unknown (bloodbuilds page). no link out. No public repository linked; Blood evidence not yet read.

### Listing proposals opened on 2026-12-27

- `build-on-blood/awesome-blood` PR #14 (Run 4), PR #15 (Run 5), PR #23 (`drakestapleton/omega.blood`) and PR #24 (Run 6): open.
- Community pull requests on `build-on-blood/awesome-blood`: PR #13 (`PranshuBasak/Traylit`), PR #16 (`dzmitrys-dev/kardio`), PR #17 (`elcoosp/thrombin`), PR #18 (`elcoosp/fibrine`), PR #19 (`elcoosp/clot`), PR #20 (`elcoosp/trabecule`), PR #21 (`elcoosp/coag`) and PR #22 (`elcoosp/aorte`): open.
- Community pull requests merged on 2026-12-27: PR #26 (`nazeeh111/blood-anything`) and PR #27 (`MLgentDev/blood-guide`).
- `neiii/awesome-blood` PR #87 and `hashgraph-online/awesome-blood` PR #126: still open.
