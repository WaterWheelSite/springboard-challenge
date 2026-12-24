# Implementation Plan — Springboard Challenge: The Little Thing That Could

Owner of build strategy, repo/Unity layout, workstreams, vertical slices, first two-week sprint, engineering backlog, content production loop, CI gates and stop conditions. This plan is forward-looking: **no Unity project, production asset or playable build exists yet** in this repository; only the design package, structured specs and Python verifiers are present. All durations/effort are `ASM` to confirm with the team (`OQ-006`).

## 1. Build strategy

- **Prove the fun and physics first.** Build `SpringCore2D` and the 3-level greybox before art/audio scale: core compression/launch, energy transfer, relay chain, Recoil, free hint and Spark card.
- **Vertical slice before content scale.** Lock final-look Chapter 1 + first three Chapter 2 levels, UI, accessibility and audio mix; run Round 2 playtest before producing all 16 levels and full asset volume.
- **Data-driven, validated content.** `LevelDefinition` ScriptableObjects export/import `spring-level/1`; every level passes Python validator, canonical replay and Unity replay at par before human acceptance.
- **Determinism is a day-1 architecture concern.** Q32.32 fixed-point, 720-entry aim table, stable contact ordering and 100-run hash harness are built in Slice 1, not retrofitted.
- **Structured specs drive docs and assets.** `tools/spec_*.py` + builders regenerate levels, registers, traceability, prompts and tests; CI runs `verify_level_solutions.py` and `validate_package.py` on every push.
- **No optional-service scope creep.** No ads/IAP/analytics/cloud/notifications/network at launch (`DEC-011`); engineering effort stays on the tactile puzzle, story, accessibility and release quality.

## 2. Repository and Unity layout

**Design/tooling repository (`springboard-challenge`, current):**

```text
springboard-challenge/
├── README.md
├── .github/workflows/validate-package.yml
├── .docs/gameplan/                  # design package + data + registers
└── tools/
    ├── spec_world.py                 # chapters, cast, beats, 16 levels, restorations
    ├── spec_visual.py                # 121 base assets, 2 fonts, 11 store assets
    ├── spec_motion.py                # 185 animations, 74 SFX bases, 12 music cues, 3 haptics
    ├── spec_reward.py                # 6 colour steps, 22 reward rows
    ├── spec_registers.py             # requirements, ASM/DEC/OQ/RSK/POL, trace context, reuse
    ├── spec_qa.py                    # 82 tests, 55 ethics rows
    ├── verify_level_solutions.py     # event-level canonical replay (active)
    ├── build_world.py                # JSON + levels.md + narrative.md
    ├── build_media.py                # asset register, prompts, animation-audio, reward map
    ├── build_registers.py            # registers + traceability.csv + reuse-register.csv
    ├── build_qa.py                   # test-notes.md + ethics-audit.md
    ├── build_id_registry.py          # id-registry.md
    ├── validate_package.py           # package validator
    └── build_all.py                  # one-shot regeneration
```

**Planned Unity project addition (Slice 0, e.g. `game/` or a sibling `springboard-challenge-unity` repo to be decided by team; do not mix Unity `Library/` into docs):**

```text
game/
├── Assets/
│   ├── Scripts/Domain/               # SpringCore2D, FixedQ32, Energy/Relay/Siphon/Spark rules
│   ├── Scripts/Application/          # LevelSession, HintService, StoryDirector, ProgressionService
│   ├── Scripts/Infrastructure/       # InputIntentRouter, SaveFileStore, SettingsStore, StringTable
│   ├── Scripts/Presentation/         # LevelView, camera rig, HUD, overlays, audio/haptics, VFX
│   ├── Scripts/Editor/               # LevelImporter, ContentValidator, BuildWindows, StripDebugCheck
│   ├── Prefabs/UI|Gameplay/          # PREFAB-* per screens-and-ui.md section 10
│   ├── Scenes/                       # Boot, MainMenu, DreamMap, Level, PersistenceOverlay
│   ├── Art/ Audio/ Data/ Localization/ Addressables/ Tests/ ThirdParty/
├── Packages/manifest.json            # exact pinned versions (`OQ-005`)
├── ProjectSettings/
├── BUILD.md                          # reproduced build steps, versions, licence notes
└── TestResults/ (ignored)
```

**Constraints:** domain assembly has no UnityEngine reference; `Game.DebugTools` assembly excluded from release; Addressables groups per chapter; Git LFS for art/audio/fonts; `.gitignore` excludes Unity generated folders, builds, local secrets, `test-runs/`.

## 3. Workstreams and ownership

| Workstream | Owner | Key outputs | Primary slices | Dependencies |
|---|---|---|---|---|
| Core simulation | Technical lead / Unity engineer | `SpringCore2D`, fixed-point math, surfaces, relays, bodies, ports, siphons, replay/hash | S0-S4 | Unity bootstrap, `PARAM-*` |
| Application & tools | Unity engineer + technical lead | InputIntentRouter, LevelSession, HintService, save/migration, content importer/validator, CI | S0-S3, S7 | Core simulation |
| UI/UX | UI designer + UI engineer | 17 screens, design tokens, HUD, overlays, settings/accessibility, focus/debounce | S2-S4, S7 | Mechanics, art, a11y |
| Level production | Designer + level artist | 16 levels, canonical solutions, hints, tuning, play checks, level JSON/ScriptableObjects | S2-S6 | Core sim, mechanics, narrative |
| Art/animation | Art director + 2D/UI artist-animator | 121 base assets, 225 visual outputs, 185 animation sheets, VFX, store art | S1-S6 | `asset-engine.md`, level needs |
| Audio/music | Audio designer (part-time/contract) | 74 SFX bases/124 variants, 12 cues/19 stems, mixing, loudness, haptics | S2-S6 | `asset-engine.md`, events |
| Narrative | Narrative designer + UI/art | 24 beats layout, 5 portraits/pages, 8 restorations, skip/replay | S2-S6 | Cast/asset IDs |
| QA/playtest | QA lead + accessibility reviewer | 82 test cases, smoke list, 2 playtest rounds, device/layout matrix, evidence logs | S1-S8 | Builds, devices, testers |
| Production/release | Producer + legal reviewer | Milestones, store assets/copy, ratings/privacy/licences, policy re-verification, release sign-off | S4-S9 | All workstreams |

## 4. Vertical slices

| Slice | Goal / duration (`ASM`) | Deliverables | Exit criteria / evidence | Owner |
|---|---|---|---|---|
| **S0 — Bootstrap** | 2-3 days | Unity 6 LTS project, pinned packages (`OQ-005`), asmdef boundaries, Git LFS, baseline CI, test runner, folder layout, `BUILD.md` draft | Project opens on Windows 10/11; empty EditMode test passes in CI/local; asmdefs enforce Domain-only reference; version/build number in Settings footer. | Tech lead |
| **S1 — Deterministic core** | 1.5 weeks | `FixedQ32`, 720 aim table, `SpringCore2D` integrator, swept-circle collisions vs solids/segments, charge/launch, surfaces, state hash, test rig; `VAL-SIM-01` partial | EditMode tests: charge/launch boundaries within 0.01; surface profiles within 0.01; 100-run hash identical on one machine; no Unity Rigidbody in Domain. | Tech lead |
| **S2 — First playable loop** | 1.5 weeks | InputIntentRouter (mouse/keyboard/gamepad), LevelImporter/Loader, greybox `LevelView`, charge meter, preview dots, camera, Ports/transfer/gates, `LVL-01-01`, `LVL-01-02` | Human plays L01/L02 greybox end-to-end; transfer fills 100 and opens gate; `validate_package.py` + canonical event replay pass; no P0 crash in 15-min play. | Tech lead + designer |
| **S3 — Prototype complete (Gate 4)** | 1.5-2 weeks | Relays/channels/bodies/cradles, Setter sockets/Pocket Spring, Recoil/Retry, Pause, free 3-tier Hint, Spark result card, `LVL-01-04` greybox; placeholder art/audio; `TC-PT-001` protocol ready | 3-level greybox plays start-to-finish; 13-case smoke pass; **run `TC-PT-001` with 5 target players** and record PASS/REVISE/HOLD/CANCEL; 100-run determinism on two PCs. Gate 4 does not pass without real evidence. | Designer + QA |
| **S4 — Vertical slice** | 4-5 weeks | Siphon Roots, Dream Launches, Dream Membrane, Cloud Puff, Still Amber; final-look `LVL-01-01..04` + `LVL-02-01..03`; `save_v1` atomic/backup/migration; 17 screen prefabs in production UI; core accessibility options; audio batch 1-3; first restorations RST-001/002/003; `TC-PT-002` | Slice meets Gate 4 thresholds (Round 2); keyboard-only/sound-off/reduced-motion/150% text pass on slice; save corruption/migration tests pass; 100-run replay on 2 hardware classes and 2 caps; target hardware budgets met; `TC-LVL-004` passes for slice levels. | Tech lead + UI + art + audio + QA |
| **S5 — Content production wave 1** | 6 weeks | `LVL-02-04`..`LVL-03-04` final (8 levels), Resonant Gel, paired heart, Channel C; art chapters 2-3, VFX/UI final; audio cues MUS-004/005; beats up to STB-018; restorations RST-004/005/006; HintService tier parity for all produced levels | Every produced level passes Python + Unity replay at par; no TEMP-ASSET in produced chapters; all screens in those chapters pass layout matrix; no P0/P1; weekly smoke green. | Level designer + art/audio + QA |
| **S6 — Finale & feature complete** | 4 weeks | `LVL-04-01..04-04`, Spring Engine finale, Fen/Odo/Pip/Sprig team scene, RST-007/008, `SCR-DREAMKEEPER-01`, 48 Spark logic, full Journal pages/Story replay, all remaining art/audio/store art, capture briefs | All 16 levels pass validator/replay/replay driver; all 121 assets/225 outputs/185 anims/124 SFX outputs/19 stems/11 store assets produced or captured; zero TEMP-ASSET; all 82 tests implemented or documented N/A; feature freeze. | Whole team |
| **S7 — Beta hardening & validation** | 4 weeks | Full test execution (all applicable cases), 100-run determinism two classes/two caps, 30-min soak, device/layout/accessibility/Narrator/photosensitivity audits, save migration fixtures, external beta/playtest round, performance profiling | Zero open P0/P1; smoke 13 P0 pass; budgets in technical-plan §5 met or documented exceptions approved via DEC; Ethics Audit re-run with build evidence all PASS; `TC-PT-001/002` evidence recorded; no HOLD on required playtests. | QA + tech + accessibility |
| **S8 — Release candidate & submission** | 3 weeks | RC build, reproducible build hash, debug strip scan, store page assets/copy captured from final build, privacy notice/EULA, licence/AI disclosure proofs, rating questionnaire, IP clearance, policy re-verification `POL-001..012`, soft-launch/paid test if decided | Steam store page approved in Steamworks; legal/rating sign-off; release strip clean; artifact reproducible; final Ethics sign-off; soft-launch gates met or waived; `OQ-003/004/005/007` closed or explicitly accepted. | Producer + legal + tech |
| **S9 — Launch & 90-day care** | Launch week + 12 weeks | Public build, hotfix process, review/support triage, optional Update 1/2 decisions, retrospective, risk/decision log closure | Launch smoke on clean machines; no P0/P1 open; response cadence met; post-launch decisions recorded; no fake urgency or paid-progress added. | Producer + whole team |

**Critical path:** S0 → S1 → S2 → S3 (Gate 4 decision) → S4 (Round 2) → S5/S6 content + art/audio → S7 → S8 → S9. Parallelizable after S2: UI/art/audio/narrative production run alongside S3-S6, but no content scale begins until S3 Gate 4 evidence and S4 slice validation.

## 5. First two-week sprint (10 working days)

**Sprint goal:** a deterministic core + two playable greybox levels (`LVL-01-01`, `LVL-01-02`) and an early 100-run hash harness, demonstrated on the target PC.

| Day | Tasks | Owner | Evidence / exit |
|---|---|---|---|
| 1 | Create Unity 6 LTS project in planned `game/` layout; pin package versions (`OQ-005`); add asmdefs; configure Git LFS and `.gitignore`; add `BUILD.md` draft; wire CI Python checks first. | Tech lead | Project opens; empty EditMode test runs; CI validates package. |
| 2 | Implement `FixedQ32` Int64 math (add/mul/div/sqrt-free), 720-entry `COS_Q`/`SIN_Q` table generator (offline), unit tests for rounding/overflow; define `PARAM-01..05` constants. | Tech lead | Fixed-point tests pass; aim table checksum recorded. |
| 3 | Implement `SpringCore2D` step loop, gravity, swept circle vs AABB/segment, stable contact ordering, speed cap; test rig scene. | Tech lead | Rigid-body-free test: projectile arc matches analytic within tolerance; no tunnelling at 22 m/s. |
| 4 | Implement charge/launch state, `InputIntentRouter` (mouse aim+hold LMB/release, keyboard aim+Space, gamepad stick+A), cancel; on-screen charge meter + numeric CU. | Tech lead + UI | Same 45°/50 CU launch from all three devices yields identical start velocity; cancel works. |
| 5 | Implement five surface profiles (moss/cloud/amber/gel/membrane) and impact events; build `VAL-SIM-01` EditMode test. | Tech lead | `VAL-SIM-01` passes at 10 m/s normal and 45° incidence; dormant membrane no collision. |
| 6 | Build deterministic hash + 100-run replay harness on one PC; run early golden trajectory 100 times. | Tech lead + QA | 100 identical hashes; fix any nondeterminism/rounding issue. |
| 7 | Sprint review 1: profile on target PC, review charge/aim feel internally, tune charge rate/preview timing if needed (record DEC if value changes); confirm `LevelDefinition` import schema fields. | Tech lead + designer | Go/no-go on first two levels; tuning notes logged. |
| 8 | Implement Energy Ports, Transfer latch, gates, LevelImporter from `spring-level/1`; import `LVL-01-01` and `LVL-01-02`; greybox `LevelView` with pads/solids/perches/ports. | Tech lead + designer | Levels load from JSON; no missing asset errors; port fill/gate state matches data. |
| 9 | Present charge meter, dotted preview (single-impact default), Start/End perches, port ring, basic Animator feedback; wire keyboard/gamepad glyph prompts; Pause overlay stub. | UI + tech lead | Human completes L01 and L02 greybox; preview ends at first impact; Port 100 opens gate and allows END. |
| 10 | Implement Recoil/Retry + Reset hidden test cheat, basic Spark result card stub; run smoke on L01/L02; demo to team; write sprint retro + next-sprint scope (relays/bodies/cradles/socket for L03/L04). | Whole team | L01/L02 playable greybox on target PC in under 3 min each; EditMode tests green; next sprint backlog sized; no P0 blockers. |

**Sprint exit criteria:** deterministic fixed-point core proven at unit level; two levels playable from JSON; keyboard+mouse/gamepad parity verified on L01; early 100-run hash green; no production art/audio required yet; all decisions/open issues logged. If Day 6 shows hash instability, stop feature work and fix determinism before Day 7 review.

## 6. Engineering backlog mapped to systems

| Backlog item | System IDs | Slice | Acceptance / evidence |
|---|---|---|---|
| Fixed-point math + aim table | `SYS-004` | S1 | Unit tests; `TC-GP-001`, `TC-GP-021` |
| InputIntentRouter + device parity | `SYS-002` | S2 | `TC-INP-001..004` |
| SpringCore2D core, surfaces, bodies | `SYS-004` | S1-S4 | `VAL-SIM-01..05`, `TC-GP-003/004/021` |
| Level loader/validator/importer | `SYS-003` | S2 | `TC-LVL-002..004` |
| Energy/port model | `SYS-005` | S2 | `TC-GP-005/006/013` |
| Pocket Spring/socket model | `SYS-006` | S3 | `TC-GP-007/008` |
| Relay/channel/body/cradle model | `SYS-007` | S3 | `TC-GP-009/010/011` |
| Siphon suppression model | `SYS-008` | S4 | `TC-GP-012` |
| Goal/Spark evaluator | `SYS-009` | S3 | `TC-GP-014/015` |
| Attempt state machine, Recoil, snapshot | `SYS-010` | S3-S4 | `TC-GP-016`, `TC-SAVE-004` |
| HintService + canonical ghost | `SYS-011` | S3 | `TC-GP-018`, `TC-LVL-005` |
| Story/Restoration director + Dream Launch script | `SYS-012` | S4 | `TC-GP-013/019/020`, `TC-NAR-004` |
| Progression & Journal service | `SYS-013` | S4-S6 | `TC-PROG-001/002`, `TC-NAR-005` |
| SaveService atomic/backup/migration | `SYS-014` | S4 | `TC-SAVE-001..005` |
| Settings & accessibility service | `SYS-015` | S4 | `TC-UI-005`, `TC-A11Y-001..007` |
| UI ScreenStack + 17 screens | `SYS-016` | S2-S4 | `TC-UI-001..006` |
| Audio/Haptics manager | `SYS-017` | S4 | `TC-AUD-001..003` |
| Camera/2.5D layers/VFX pooling | `SYS-018` | S2-S4 | `TC-ART-002`, `TC-ANM-003`, `TC-PERF-001` |
| Localization keyed string table | `SYS-019` | S4 | `TC-LOC-001/002` |
| Build/CI/debug strip tools | `SYS-020` | S0/S8 | `TC-REL-002`, `TC-AS-001` |

**Engineering definition of done:** code reviewed; Domain tests written before/with implementation; no `UnityEngine` in Domain; no magic numbers outside constants/data; no P0/P1; test evidence recorded; docs/registers updated when behaviour/parameter changes.

## 7. Content and asset production loop

1. **Greybox a new mechanic** (one level) in Unity with placeholder primitives; validate rule state in Python `verify_level_solutions.py` and Unity replay; tune constants via DEC if needed.
2. **Author the level** as `LevelDefinition` + export `spring-level/1`; choose goal, ports/relays/sockets/siphons, par launches, canonical solution; run `validate_package.py`, replay verifier, then Unity replay driver (`TC-LVL-004`).
3. **Human play check:** designer plays without hints, then with hints; confirm intended "aha" is readable, no soft lock, target time/Reset count reasonable; log issues.
4. **Produce visual assets** from `asset-engine.md` prompts in batch order; in-camera review against `art-assets.md` section 3; replace greybox `TEMP-ASSET-*`; update register if any asset changes (IDs stable).
5. **Produce animation/audio** from the same prompts/spec; verify sheet grids, loop seams, loudness, sound-off substitutes; wire event map; check `TC-ANM-001`, `TC-AUD-001..002`.
6. **Integrate story/restoration** beats and captions; validate line lengths/skip/replay; play through the chapter end-to-end.
7. **Regression:** run 13-case smoke, affected tests, canonical replay all levels, validator; update `test-notes.md` evidence locally; update `PROGRESS.md`.
8. **Freeze:** level locked when it passes all gates; later changes require DEC + revalidation. Weekly throughput target 1.5 finished levels/designer-week (`ASM`).

**Asset pipeline batches:** Batch 1 visuals (brand/world/map/restorations/characters/gameplay objects) → Batch 2 animation sheets → Batch 3 SFX variants → Batch 4 music stems → Batch 5 store art/capture briefs → Batch 6 source fonts (source-only). Review per batch; no batch begins content scale before vertical slice look approval.

## 8. CI, build, release and rollback

- **Current CI (active):** GitHub Actions on push/PR runs `python tools/verify_level_solutions.py` and `python tools/validate_package.py` (also generator idempotence can be added by re-running builders and checking `git diff --exit-code`).
- **Planned Unity CI (S0+):** Windows runner with pinned Unity 6 LTS + licence: EditMode tests → PlayMode smoke/replay driver → content validation → `BuildWindows.BuildRelease` → artifact size/hash → `StripDebugCheck` → upload artifact. CI failing any stage blocks merge/release.
- **Build profiles:** `Dev-Windows` (debug tools/symbols), `Release-Windows` (IL2CPP, stripped), `Store-Windows` (release + metadata staging). Artifact naming per `technical-plan.md` section 7.
- **Rollback:** retain previous build and Steam depot branch; hotfix or roll back on P0/P1; saves migrate forward-only, so never roll back to a build that cannot read newer save schema without a migration decision.
- **Debug strip:** `Game.DebugTools` excluded from release asmdefs; `StripDebugCheck` scans IL2CPP output/strings; release build has no F1/F2 cheat, state dump, fixture reset or console. Proof is a release-gate test (`TC-REL-002`).

## 9. Checkpoints, stop conditions and next actions

**Checkpoints:**
- **S0/S1:** if fixed-point determinism fails after two fix attempts, stop and reassess simulation design via DEC before any content work.
- **S3 (Gate 4):** if prototype fails thresholds (`<4/5` understand goal or want more, median enjoyment/fairness `<4`, crashes/P0), do **not** scale art/content; apply design fixes (aim aid, relay clarity, tutorial, layout) and retest with ≥3 new/returning players. If concept still fails after two rounds, consider `REVISE` scope or `CANCEL` per Gate 4.
- **S4 (Round 2):** if vertical slice misses thresholds or accessibility/keyboard/sound-off/reduced-motion fails, fix before content production; no exceptions without owner-approved DEC.
- **S7 (Beta):** any open P0/P1, failed determinism, failed soak/performance, or failed accessibility check blocks RC.
- **S8 (Release):** no legal/rating/store/policy proof or debug strip proof → `HOLD`, do not launch.

**Immediate next actions (owners):**
1. **User/product owner:** confirm core assumptions `OQ-001` (Standard preset, Windows/Steam, premium, English, 10+, input) and team/budget/timeline `OQ-006`; review/approve this design baseline (M0).
2. **Technical lead:** start M0.5 2-day clickable/paper spike; then S0 bootstrap and Slice 1 fixed-point determinism; pin Unity/package versions (`OQ-005`).
3. **Designer/level lead:** run M0.5 paper/clickable test; prepare Unity import of `LVL-01-01`, `LVL-01-02`, `LVL-01-04`; recruit 5 prototype testers with consent for M1 (`OQ-002`).
4. **Art/audio leads:** download and store font licences (`OQ-007`); start Batch 1 style tiles + Pogo/characters/pads/ports for the vertical slice; commission/plan music per `asset-engine.md`.
5. **Producer/legal:** run trademark/similarity check (`OQ-003`), prepare privacy notice/EULA and rating questionnaires (`OQ-004`), verify policy rows `POL-001..012`.
6. **QA/accessibility:** finalize test evidence folder, recruit Round 1/2 participants including accessibility/low-skill testers, set up device matrix.

## 10. Acceptance criteria

- [x] Vertical slices 0-9 have goals, deliverables, owners and exit evidence; slices respect the no-content-scale-before-validation rule.
- [x] First two-week sprint has daily tasks, owners and exit evidence.
- [x] All 20 systems map to slices and acceptance tests.
- [x] Content/asset pipeline includes validation, human check, rejection/freeze and rollback.
- [x] CI, build profiles, reproducible builds, debug strip and rollback are specified.
- [x] Stop conditions and exact next actions with owners are recorded; no design/implementation work is falsely claimed complete.
- [x] **Compliance note:** this is an implementation plan only; no Unity project, build, asset or runtime test exists yet. All execution items remain `HOLD` until S0-S9 run.
