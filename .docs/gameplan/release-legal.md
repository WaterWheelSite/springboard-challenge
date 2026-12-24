# Release, Legal and Production — Springboard Challenge: The Little Thing That Could

Owner of platform policy register, MVP/cut scope, roles, milestones, budget assumptions, definition of done, store/launch plan, soft-launch gates, privacy/legal, licence register, IP clearance and post-launch plan. This is a **Standard** preset checklist-level release package; legal, trademark, rating and platform-policy items are tracked as `HOLD` until reviewed by the named owners. All monetary and timing values are `ASM` unless confirmed.

## 1. Policy summary

All platform-specific rules are recorded in [`registers/policy-register.md`](registers/policy-register.md) (`POL-001..POL-012`); every rule says "verify current platform policy" where not confirmed live and carries a next-review date of 2027-03-24. Summary:

| POL ID | Platform | Rule / conservative value | Source | Next review |
|---|---|---|---|---|
| `POL-001` | Steam | Store graphical assets/capsules/library assets follow current Steamworks requirements; exact pixel limits checked in Steamworks at submission. | https://partner.steamgames.com/doc/store/assets | 2027-03-24 |
| `POL-002` | Steam | Screenshots/trailer: real gameplay only, no misleading content; verify count/dimensions/trailer rules. | https://partner.steamgames.com/doc/store/trailer | 2027-03-24 |
| `POL-003` | Steam | Build/depot/branch/release checklist; keep a rollback depot/branch. | https://partner.steamgames.com/doc/store/application/builds | 2027-03-24 |
| `POL-004` | Steam | One-time purchase price set in Steamworks; refunds per Steam policy; no in-game purchases/DLC gates. | https://store.steampowered.com/steam_refunds/ | 2027-03-24 |
| `POL-005` | ESRB/IARC | Target E10+ as assumption; complete official questionnaire; adopt actual rating before copy freeze. | https://www.esrb.org/ratings-guide/ | 2027-03-24 |
| `POL-006` | PEGI | Target PEGI 7 as assumption; verify actual label and descriptors. | https://pegi.info/what-do-the-labels-mean | 2027-03-24 |
| `POL-007` | Steam | Truthful privacy notice covering local saves and Steam platform processing; no game telemetry/accounts. | https://store.steampowered.com/privacy_agreement/ | 2027-03-24 |
| `POL-008` | Windows | Support Windows 10 22H2 and Windows 11 64-bit; verify lifecycle/support status before launch. | https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro | 2027-03-24 |
| `POL-009` | Steam Input | Use Unity Input System with keyboard+mouse and XInput-compatible gamepad; verify current Steam Input guidance. | https://partner.steamgames.com/doc/features/steaminput | 2027-03-24 |
| `POL-010` | Privacy/regional | Collect no personal data; still publish privacy notice/support contact; legal review for EU GDPR and California CCPA/CPRA readiness. | https://commission.europa.eu/law/law-topic/data-protection_en | 2027-03-24 |
| `POL-011` | Font licensing | Use OFL 1.1 fonts only with proof stored; include required attribution in credits/licence file. | https://openfontlicense.org/ | 2027-03-24 |
| `POL-012` | Steam | Disclose AI-assisted art/audio accurately in content survey and licence register; verify current survey questions. | https://partner.steamgames.com/doc/gettingstarted/contentsurvey | 2027-03-24 |

**Policy review note:** no policy source was fetched live with an authenticated Steamworks session in this design run. Re-verify each row in Steamworks and with legal before build/submission; update affected requirements/tests and log a `DEC` if a rule changes.

## 2. Production plan and scope

### 2.1 MVP and cut list

**MVP (must ship for a complete Standard launch):**
- 4 chapters × 4 levels = 16 handcrafted levels (all authored in `spring-level/1`, canonical event replay passing; 8 full design samples).
- All mechanics up to the finale: compression/launch, five surfaces (Bounce Moss, Cloud Puff, Still Amber, Resonant Gel, Dream Membrane), Energy Ports, Relay Channels A/B/C, movable parcels/Impact Cradles, Pocket Springs/Setter Sockets, Siphon Roots, Dream Launches, Spring Engine finale.
- 24 skippable story beats, 5 cast characters, 8 restoration milestones, 5 Journal pages, 48 Sparks, Dreamkeeper screen, one warm ending.
- 17 screens and overlays, tutorial L01-L04 with replay, 3-tier free hints, Recoil/Retry, Pause, Settings with full accessibility options, Credits, friendly Save Recovery.
- 121 base art assets / 225 visual outputs, 185 animations, 74 SFX bases (124 variants), 12 music cues (19 stems), 3 haptics, 11 store assets.
- Windows 10/11 x64 IL2CPP build, keyboard+mouse/keyboard-only/gamepad, 16:9/16:10/21:9, local atomic save with backup/migration, CI content validation and replay, 100-run determinism, 30-minute soak, full test/accessibility/playtest evidence.
- Ethics Audit all PASS with zero open FIX; policy/legal/rating/IP sign-off completed before release.

**Cut list (out of MVP; only via recorded `DEC` if added later):**
- Voice acting, sung lyrics, animated 3D cutscenes (N/A — wordless tones + 2D overlays).
- Steam Cloud, achievements, trading cards, leaderboards, Steam Deck Verified pass, controller remapping UI, additional launch languages, demo, mobile/console/web ports.
- Post-launch DLC/season pass, daily puzzles, endless mode, level editor/share, procedural generation, multiplayer.
- Optional polish: extra VFX variants, alternate menu animations, photo mode, extra lore vignettes beyond 24 beats/5 pages.

### 2.2 Post-launch backlog (not promised as live ops)

| Update idea | Content | Window (`ASM`) | Go/no-go rule |
|---|---|---|---|
| Update 1 — Comfort & accessibility | Text-size/contrast refinements, control remapping UI if requested, quality-of-life hint clarity, Polish/German/French/Spanish localization if budget allows. | Weeks 5-8 after launch | Go only if no open P0/P1 and player feedback/accessibility evidence supports it; each language adds font/layout QA and store metadata. |
| Update 2 — Keepsake expansion | Optional extra Journal vignettes/art for existing cast, photo/keepsake export, performance polish, Steam Deck compatibility if decided (`OQ-009`). | Weeks 9-12 after launch | Go only if launch stability and player sentiment are healthy; no paid progression, no loot/random rewards. |
| Update 3 — Backlog / sequel seed (optional) | Extra challenge levels only if scope, assets and tests are fully funded and not promised in launch copy. | Post-90-day business decision | Requires new `DEC`, updated levels/assets/tests and pricing/store review; not part of launch promise. |

### 2.3 Definition of Done

| Item | Done when |
|---|---|
| Feature | Requirement(s) linked; domain + UI implemented; acceptance criterion met; relevant automated/manual tests pass; no P0/P1; analytics N/A; docs/registers updated if behaviour changed. |
| Level | `spring-level/1` valid; canonical replay passes in Python and Unity at par; geometry/overlap validator clean; hints match; human play checks solvability, readability and target time; no soft lock; placeholder-free art/audio. |
| Screen | Matches `screens-and-ui.md` spec; all states/edge/back/focus/debounce work; 6-resolution × 3-text-scale matrix clean; keyboard/gamepad/screen-reader pass; sound-off/reduced-motion clean; localized keys only. |
| Asset | Registered in `asset-register.csv`; generated/captured per `asset-engine.md`; in-camera review passes 2.5D look; licence/disclosure recorded; source file archived; no TEMP-ASSET. |
| Build | CI green (replay, package validator, Unity EditMode/PlayMode, content validation); release strip scan clean; smoke list 13 P0 pass; budgets/soak pass; build artifact hashed and named. |

### 2.4 Roles and responsibilities (RACI-style, small team)

| Role | Responsibilities / deliverable ownership | Approval authority |
|---|---|---|
| Product owner / producer | Scope, budget, milestones, store/launch go-no-go, legal/policy coordination, risk register, final release sign-off. | Scope changes, release gate, external commitments. |
| Design lead / game designer | Profile, mechanics, levels, progression, balance, hints, playtest design fixes, Ethics audit design rows. | Gameplay rules and level acceptance (with QA). |
| Unity engineer / technical lead | `SpringCore2D`, systems, save, UI architecture, build/CI, performance, debug strip, implementation plan. | Technical architecture, build acceptance. |
| 2D/UI artist-animator | Art direction, sprites/UI/VFX/animations, atlas/import, 2.5D look review, store art. | Art asset approval after in-camera review. |
| Audio designer (part-time/contract) | SFX, music/stems, mixing, loudness, audio asset acceptance. | Audio asset approval. |
| QA lead / playtest coordinator | Test plan, automation coordination, device/layout matrix, playtest rounds, defect triage, accessibility checks. | Test evidence acceptance, defect priority. |
| Accessibility reviewer | Accessibility audit, keyboard/sound-off/reduced-motion/layout checks, playtest accessibility participants. | Accessibility acceptance (with QA). |
| Legal / privacy / compliance reviewer | Policy verification, privacy notice, licence/AI disclosure, IP/trademark review, age rating questionnaire. | Legal/compliance sign-off. |

### 2.5 Milestones (all durations `ASM`; validate with team)

| Milestone | Duration (`ASM`) | Deliverable | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — Design baseline sign-off | Complete at handoff | This Standard package, registers, traceability, asset prompts | All deliverables Written/N/A; zero open design FIX; ASM/OQ owners assigned; user confirms core assumptions (`OQ-001`). | User review; legal not yet required. |
| M0.5 — 2-day paper/clickable spike | 2 working days | Paper/clickable charge-aim-launch + relay chain test; tuning notes | Core loop understood by 3 colleagues; no unresolved rule contradiction; `ASM` physics/relay values noted. | M0. |
| M1 — Greybox prototype & Gate 4 | 2 weeks | Unity project bootstrap, `SpringCore2D`, 3-level greybox (`LVL-01-01`, `01-02`, `01-04`), preview, HUD, Recoil, hint, keyboard+mouse+gamepad | `TC-PT-001` with 5 target players: ≥4/5 understand goal, ≥4/5 want more, median enjoyment ≥4, fairness ≥4, zero P0/crashes; outcome PASS/REVISE/HOLD/CANCEL recorded. | M0.5; pinned Unity patch (`OQ-005`). |
| M2 — Vertical slice & Round 2 | 6 weeks | Final-look Chapter 1 (L01-L04) + first 3 Chapter 2 levels (L05-L07), first 2 restorations, real art/audio/UI/accessibility, 100-run replay harness | `TC-PT-002` thresholds met; content validator/replay in CI; core budgets on target hardware; accessibility/keyboard/sound-off/reduced-motion pass on slice. | M1 PASS; art/audio batches 1-3; target hardware. |
| M3 — Content production | 16 weeks | All 16 levels, all 121 assets/225 outputs/185 anims/124 SFX outputs/19 stems, 24 beats, 8 restorations, 5 pages, 48 Sparks | Every level passes validator + Unity replay at par; no TEMP-ASSET; all screens approved; all acceptance checklists pass. | M2 PASS; production assets/music; localization keys stable. |
| M4 — Beta, polish & playtests | 4 weeks | Feature/content complete beta; full test suite; accessibility audit; round of external playtests; bug burn-down | Zero open P0/P1; smoke list 13 P0 pass; 30-min soak; all ETH rows re-audited with build evidence; 2 playtest rounds complete. | M3 complete; test devices; recruited testers. |
| M5 — Release candidate & store submission | 3 weeks | RC build, store page assets/copy, privacy notice, rating questionnaire, licence/IP review, policy recheck | Store page approved in Steamworks (verify current policy); legal/rating sign-off; artifact hash reproducible; final Ethics Audit sign-off. | M4 exit; legal reviewer; official rating; store assets. |
| M6 — Launch | 1 week | Public Windows release on Steam + tagged GitHub repo | Build live; smoke on clean machines; support/rollback ready; launch notes honest. | M5 sign-off; Steam review. |
| M7 — Post-launch 90 days | 12 weeks | Hotfixes, tuning, optional Update 1/2/3 decisions, retrospective | P0/P1 response SLA met (`ASM`), reviews/support triaged, scope decisions logged. | M6 live. |

### 2.6 Work breakdown, pipelines and cadence

- **Asset pipeline:** 6 batches from `asset-engine.md` → generated/commissioned → in-camera review (1920x1080, 96/64 px, 150% UI) → import/atlas/compression → animation/audio QA → register update. Weekly art/audio review against 2.5D look tokens and licence register.
- **Level pipeline:** author `LevelDefinition`/JSON → `validate_package.py` → `verify_level_solutions.py` → Unity replay `TC-LVL-004` → human play check (no-hint, hint) → playtest timing/difficulty calibration → freeze. Rate target 1.5 finished levels per designer-week (`ASM`).
- **Audio pipeline:** generate stems/SFX from prompts → loudness/loop checks → event-map hookup → sound-off substitute check → mix pass per chapter → final `TC-AUD-001..003`.
- **Localization pipeline:** key extraction/lint → pseudo-long layout test → English copyedit/tone review → credits/licence proof; future languages follow §5 workflow.
- **QA cycle:** weekly smoke on every build; full regression at M2/M4/M5; playtests at M1/M2; defect triage twice weekly; no build shared with testers without 13 P0 smoke pass.
- **Communication cadence:** weekly 45-min design/tech/bug sync; bi-weekly playtest/asset review; monthly scope/risk review; Decision Log updated whenever a rule/value changes; all docs regenerated by tools so IDs stay aligned.
- **Document change control:** update `tools/spec_*.py` → regenerate docs/registers with builders → run validator → log `DEC` if a rule/value changed → update traceability/tests and `PROGRESS.md`.

### 2.7 Budget/cost assumptions (`ASM`, USD, verify with vendors)

| Cost line | Assumption (`ASM`) | Notes |
|---|---|---|
| Team time | 5-7 people, ~9-12 months; ~45-60 person-months blended $6,000-$10,000/person-month → **$270,000-$600,000** | Largest cost; includes design, Unity engineering, 2D/UI art/animation, part-time audio, QA/playtest, production. Verify with actual team rates. |
| Art/audio tools & outsourcing | $8,000-$25,000 | Licences/subscriptions for illustration/audio tools, any commissioned music/SFX; AI-assisted work disclosed; not a substitute for art review. |
| Fonts | $0 licence | Fredoka and Nunito Sans under SIL OFL 1.1; proof stored; verify attribution. |
| Unity licences | $0-$4,500 | Depends on Unity plan/revenue threshold; verify current terms; no runtime licence fee. |
| QA devices/test PCs | $3,000-$6,000 | Low-end Iris Xe, target GTX 1650/1660, high RTX 3060 class machines or access to equivalents; gamepads. |
| Legal/privacy/IP/rating | $2,000-$8,000 | Trademark/similarity search, privacy notice/EULA review, rating questionnaires (no fee assumed until verified), AI disclosure review. |
| Store fee | ~$100 (verify current Steam Direct fee/recoup rules, `POL-004`) | One-time Steam Direct fee per app; subject to change. |
| Soft-launch/playtest & marketing | $5,000-$20,000 | Tester incentives, capsule/key-art refinement, optional small-store-page promotion; no fabricated metrics. |
| Contingency | 15-20% of total | Schedule/scope risk buffer (`RSK-009`). |

**Total planning envelope:** roughly **$300,000-$660,000** (`ASM`, depends on team size/rates/timeline); user must confirm team/budget/deadline (`OQ-006`). No revenue, retention or ROI is promised.

### 2.8 Build-start gate

Build starts only when: design baseline signed off (`OQ-001` core assumptions confirmed or explicitly accepted as `ASM`), all P0/P1 design gaps closed, prototype pass criteria agreed, Unity version policy accepted, and asset/audio pipelines/IDs stable. Any scope change after sign-off goes to Decision Log and re-runs affected requirement/test/traceability review. This design package is ready for M0 sign-off; runtime work has not started in this session.

## 3. Store and launch assets

### 3.1 Platform checklist (Steam)

| Platform | App icon | Header/cover | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Steam (Windows) | `AST-ICON-001` master 512x512; `STORE-001..004` capsules verify current dimensions in Steamworks (`POL-001`) | `STORE-001` 920x430 header capsule; `STORE-005` 1920x1080 key art; library assets `STORE-002..004` | 5 real-build captures `STORE-006..010` (1920x1080) as capture briefs; verify current count/size (`POL-002`) | `STORE-011` 20 s storyboard/thumbnail; optional trailer with first-3-second hook; real gameplay only (`POL-002`) | Short/long copy below; English launch; verify length limits in Steamworks | Puzzle, Adventure, Story Rich, Physics, Family Friendly, Cute, Singleplayer; verify current tags/category | Pending ESRB E10+/PEGI 7 (`POL-005/006`); no content descriptors for violence, gambling, language or UGC | Steam Direct app, build/depot `POL-003`, privacy URL, AI content survey `POL-012`, no purchases/ads, no online services; verify current Steam review/checklist. |

### 3.2 Asset list

| Store asset ID | File / spec | Purpose | Locale variants | Owner |
|---|---|---|---|---|
| `STORE-001` | 920x430 PNG header capsule | Steam store header | English only at launch; image has logo+subtitle | Art director |
| `STORE-002` | 462x174 PNG small capsule | Store/library row | English/emblem | Art director |
| `STORE-003` | 600x900 PNG library capsule | Steam library vertical | English/emblem | Art director |
| `STORE-004` | 3840x1240 PNG library hero | Steam library hero | English/emblem | Art director |
| `STORE-005` | 1920x1080 PNG key art | Store page/press | English/emblem | Art director |
| `STORE-006..010` | 5 × 1920x1080 PNG real-build captures | Store screenshots | English UI only at launch | QA/art capture from build |
| `STORE-011` | 1280x720 thumbnail + 6-panel storyboard (20 s) | Preview video planning/thumbnail | English on-screen text only | Producer/art |
| `AST-LOGO-001` | 1280x420 PNG logo | Store/credits/splash | English logo | Art director |
| `AST-ICON-001` | 512x512 PNG icon | Launcher/store icon | universal | Art director |

### 3.3 Copy and metadata (honest, no guaranteed claims)

- **Short description (≤160 chars target, verify current limit):** "A tiny spring creature. A sleepy elastic world. Compress, aim and launch to wake forgotten springs and help five dreamers bounce home."
- **Long description:** "Springboard Challenge — The Little Thing That Could is a 2.5D story-driven puzzle adventure set in Bounceria, a toy-storybook world once kept moving by enormous living springs. When the springs lose their elasticity, Pogo — a small coral spring creature — wakes in an abandoned workshop and discovers he can store compression as energy, launch himself and share that energy with the world. Fill Dream Bulbs, wake Relay Channels, place Pocket Springs, ride Cloud Puffs and Resonant Gel, free Siphon Roots and launch Pip, Sprig and Odo toward the dreams they gave up on. Every level is a handcrafted 2D physics puzzle with no timer, no fail screen and three optional Sparks to earn. Help Fen finish the Greatest Launch, return the world's stored dreams and see every restored place stay changed. Includes 16 levels across 4 chapters, 24 short skippable story beats, 8 visible restorations, 5 Dream Journal pages and a full accessibility suite. Single-player, offline, one-time purchase; no ads, no in-app purchases, no telemetry."
- **Feature bullets:** "Hold, aim, release: tactile elastic launch physics"; "One push, many springs: relay channels, parcels, gates and Dream Membranes"; "Help every creature reach a dream: Pip, Sprig, Odo and Fen"; "No timer, no fail screen: reset freely and play at your pace"; "3 optional Sparks per level for clean flights and par launches"; "Designed for comfort: colourblind patterns, sound-off play, reduced motion, 150% text, keyboard-only and gamepad parity"; "16 levels, 4 chapters, 8 restorations, one warm ending."
- **What's New template:** "Update <version> — <one-line plain description>. Fixes: <player-visible fixes>. Changes: <only real changes>. No new purchases or subscriptions." (No fake urgency.)
- **Keywords / tags:** puzzle, physics puzzle, story-driven, cute, family friendly, 2.5D, single-player, offline, controller support, accessibility. **Category:** Puzzle / Adventure.
- **Competitor differentiation:** not a sports/billiards game, not an Angry Birds-style demolition game, not a platformer; the identity is **sharing stored energy to wake springs and help characters reach dreams** in a calm, no-fail, story-rich toy world.
- **Trademark/similarity summary:** "Springboard Challenge", "Pogo", "Bounceria", "Pip", "Sprig", "Odo", "Fen" require formal trademark/similarity search before commercial use (`OQ-003`); no existing IP characters, logos, melodies or art are knowingly referenced. Alt names remain possible before asset production.
- **Localized metadata:** English only at launch; if languages are added post-launch, store short/long copy, screenshots/captions and tags need per-language review.

### 3.4 Preview video storyboard (20 s, `STORE-011`)

| Time | Visual (real gameplay/cinematic) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0:00-0:03 | Pogo compresses on the Start Perch; charge meter fills; dotted gold arc; release; launch streak. | "Compress. Aim. Launch." | `SFX-GP-002/003/004`; `MUS-012` sting into `MUS-003` | Hook in first 3 s; show core verb. |
| 0:03-0:07 | LVL-01-04 relay chain: Pogo passes Relay A, clapper flies into cradle, Waking Bell rings and lamps warm. | "One push wakes a whole chain." | `SFX-GP-011/022/021/027`, `SFX-WORLD-001` | Show multi-launch identity and payoff. |
| 0:07-0:11 | LVL-02-01: Spring Heart fills, Pip arcs to Cloud Nest, wings open; RST-002. | "Help every dreamer bounce home." | `SFX-GP-020`, `SFX-CHAR-007-happy`, `SFX-WORLD-002` | Show emotional twist (dreams). |
| 0:11-0:15 | LVL-02-03/02-04: Sprig blooms into Bridge Tree; Dream Membrane launch; restored islands. | "Every place remembers your push." | `MUS-004`, `SFX-WORLD-003/004` | Show visible restoration and elastic variety. |
| 0:15-0:18 | LVL-03-02/04-04: Odo wakes gently; Spring Engine opens; cast gathers as dream-light arcs across the sky. | "No timer. No fail screen. Your pace." | `MUS-008` launch layer, `SFX-WIN-004` | Warm inclusive tone and finale scale. |
| 0:18-0:20 | Logo lockup `AST-LOGO-001` + subtitle; Steam wishlist prompt text (if used). | "Springboard Challenge — The Little Thing That Could" | Music resolve | Clear title recall; no fake review/award/metric. |

### 3.5 Screenshot plan (real gameplay only; capture briefs `STORE-006..010`)

| Screenshot | Level / moment | Feature proved | Caption | Capture notes |
|---|---|---|---|---|
| 1 `STORE-006` | LVL-01-01, Pogo at 70% charge, preview arc through doorway | Core compression/aim/launch and clean HUD | "Compress, aim and launch." | Capture from final build at 1920x1080, HUD default, no fake UI. |
| 2 `STORE-007` | LVL-02-01, Pip glide to Cloud Nest | Dream Launch and warm story | "Help every creature reach their dream." | Real RST-002/arc frame; no extra particles. |
| 3 `STORE-008` | LVL-01-04, Relay A pulse + clapper flight + bell | Relay chain / one push many springs | "One push can wake a whole chain." | Capture mid-chain with channel A shape+label visible. |
| 4 `STORE-009` | LVL-03-03, Resonant Gel ramp + cradle + siphon off | Elastic materials, parcels, siphon relief | "Every surface has its own bounce." | Real gameplay; show patterns, no colour-only. |
| 5 `STORE-010` | LVL-04-04, Spring Engine bloom + cast | Finale spectacle and restored world | "Restore the springs. Return the dreams." | Real finale capture; no invented scenes/characters. |

## 4. Soft launch, launch and post-launch

### 4.1 Soft launch / closed playtest (Standard checklist)

- **Format:** private/closed Steam playtest or moderated playtest build, **2-4 weeks** (`ASM`) or until at least **20 complete survey responses** (`ASM`), whichever is longer; no public live-ops event.
- **Metrics (no in-game telemetry; opt-in survey + platform aggregates only):** tutorial completion ≥85%; first-session completion of ≥2 levels ≥80%; level funnel drop-off tracked per level from survey/self-report; median enjoyment ≥4/5; median fairness ≥4/5; would-recommend yes ≥80%; crash-free sessions ≥99.5% (platform crash reporting only if enabled by Steam; no game telemetry); refund rate and review sentiment monitored post-launch.
- **Decision gates (`ASM`):** **Proceed** if thresholds met and zero P0/P1; **Tune** if enjoyment/fairness 3-3.9 or funnel drop at one level (fix level/hint/copy, retest with ≥3 testers); **Fix** if crash-free <99.5% or any P0/P1; **Stop** if median enjoyment <3 after two rounds or core relay/charge comprehension fails repeatedly (revisit design via DEC).
- **Exit criteria documented in Decision Log** with build version, participant codes, survey results and accepted exceptions.

### 4.2 Launch/update checklist

- [ ] All store assets in every launch language/platform format captured from final build; capsule/key art approved; no misleading content.
- [ ] Privacy policy URL, terms/EULA if required, data safety/local-only notice, AI content disclosure, age rating complete.
- [ ] Store copy accurate, no guaranteed retention/revenue/addiction claims, no fake awards/quotes.
- [ ] Soft-launch gates met or explicitly waived via `DEC`.
- [ ] Release candidate passes smoke (13 P0), full tests, 30-min soak, 100-run determinism, accessibility matrix, Ethics re-audit, legal/rating sign-off.
- [ ] Update/hotfix process, rollback depot/branch, support contact and review-response plan ready.
- [ ] No ad/IAP/notification/telemetry code or SDK in build; `StripDebugCheck` release scan clean.

### 4.3 90-day post-launch plan (with rollback or kill switches)

| Weeks | Focus | Actions | Rollback / kill switch |
|---|---|---|---|
| 1-2 | Monitor & hotfix P0/P1 | Daily crash/support/review triage; patch P0/P1; publish hotfix build via Steam depot; respond to reviews within 3 business days (`ASM`). | Keep prior depot branch buildable; roll back immediately if hotfix introduces P0/P1. |
| 3-4 | Tune from evidence | Fix any repeated confusion in Siphon/hints/layout from reviews/support; adjust hint copy/performance; small balance changes only via DEC/tests. | Ship as optional patch; rollback branch retained; revert any tuning that hurts fairness/comprehension. |
| 5-8 | Optional Update 1 (comfort/accessibility or localization) | Prioritize accessibility/QoL issues; if localized, add store metadata and font/layout QA. | Feature-flagged only if needed; release update as new build with previous build retained for rollback. |
| 9-12 | Optional Update 2 + review/retrospective | Keepsake/polish/Steam Deck decision (`OQ-009`); evaluate satisfaction, refunds, support themes; update risk/decision log. | No live-service kill switch exists because no live ops; each update is an immutable build with rollback to prior depot branch. |

No seasonal events, fake urgency, daily obligations, paid-only progress or pressure notifications are planned. Any future live feature would require a new `DEC`, updated module activation, policy review and tests.

## 5. Legal, privacy and compliance

### 5.1 Ethics and compliance summary

- **Ethics Audit:** `ethics-audit.md` has 55 rows covering `EQ-01..EQ-21`, all **PASS at design stage**, zero open FIX; runtime re-audit required at M4/M5 (`TC-ETH-001`, `OQ-002`). The Thank You Test statement is recorded in `ethics-audit.md` and waits for real playtest confirmation.
- **Premium model:** one-time purchase, no ads, IAP, loot boxes, paid randomness, subscriptions, energy, timers, notifications, accounts or external links (`DEC-011`). No ad or IAP disclosures are needed because neither exists; store copy states "No ads. No in-app purchases. No telemetry."
- **Compliance owner:** Product owner + legal/compliance reviewer; sign-off date pending official review and package proof.

### 5.2 Age rating and content descriptors (pending official review)

- **Target audience:** 10+ general/family audience (`ASM-005`); core 16-35 puzzle/story players.
- **Rating questionnaire prep:** non-violent, no blood/gore, no profanity, no sexual/suggestive content, no gambling/simulated gambling, no drugs/alcohol/tobacco, no scary/horror imagery, no user-generated content, no chat, no social features, no purchases, no ads, no data sharing. Mild cartoon slapstick/squash-and-stretch and a gentle misunderstood machine are the only mild-peril elements; Siphon Roots look thirsty/sleepy, not predatory.
- **Targets (pending):** ESRB **E10+**, PEGI **7**; adopt official result and descriptors before store copy freeze (`OQ-004`, `POL-005/006`). If official age band differs, update `ASM-005`, store copy, marketing and any child-directed obligations before launch.
- **Parent gate:** N/A — no purchases, external links, accounts, chat or data sharing exist at launch; if any are added later, a parent gate/consent flow must be designed and tested first.

### 5.3 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save/settings file (`save_v1.json`, backup) | Store game progress/settings on the player's PC | Required for persistent progress; game fully playable without cloud | Local storage; contract/legitimate interest; not transmitted | Player's device | None — never leaves device | Until player resets save, deletes file or uninstalls | Settings → Reset Save (two-step confirm) or delete local file | None — no consent gate required; local-only notice | Same; no personal data, no tracking |
| Local diagnostic/error logs | Troubleshoot crashes on player's machine | Not uploaded; optional local file | Local legitimate interest | Player's device | None | Rotation max 5 files / 1 MB each; local only | Delete log folder; no PII included | None | No PII; no telemetry |
| Steam platform purchase/play data | Store purchase, ownership, playtime, platform services | Required by Steam client only; game makes no SDK calls at launch | Valve privacy agreement/platform terms | Steam client | Valve (platform), per Valve privacy policy | Per Valve policy | Per Steam account settings | N/A — platform-level, not game collection | Platform handles; game has no accounts |
| Telemetry/analytics/account/location/contacts/mic/camera/photos | None | No | N/A | N/A | N/A | N/A | N/A | N/A | Explicitly not collected |

**Privacy policy outline (to publish before store submission):** who we are (WaterWheelSite / project owner, support contact), what the game stores locally and why, what it does **not** collect (no telemetry, accounts, ads, location, contacts, microphone, camera, photos), that Steam processes platform purchase/play data under Valve's policy, how to delete local saves/logs, children's privacy (no personal data, no ads/IAP), changes to the notice, contact path. **Regional requirements to verify with legal:** EU GDPR, California CCPA/CPRA, US COPPA (no personal data from children; verify no child-directed online collection), platform data-safety disclosure; record as `POL-010`/review. **Data minimisation:** no location, contacts, microphone, camera, photos, persistent identifiers or advertising ID; no network calls from the game.

**Consent flow:** N/A — no ads, analytics, accounts, cookies or data sharing; no consent gate or consent management screen exists. If any data collection is added later, it must be opt-in, reject as easy as accept, non-blocking, documented in an updated privacy notice and tested (`EQ-20`); it would require a new `DEC` and policy review.

### 5.4 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fredoka font (`AST-FONT-001`) | Google Fonts / Milena Brandão (verify author) | Font | SIL Open Font License 1.1 | Yes | Required OFL notice in credits/licence file | Allowed under OFL | https://fonts.google.com/specimen/Fredoka (proof file to store) | Pending (`OQ-007`) |
| `LIC-002` | Nunito Sans font (`AST-FONT-002`) | Google Fonts / Vernon Adams et al. (verify author) | Font | SIL Open Font License 1.1 | Yes | Required OFL notice | Allowed under OFL | https://fonts.google.com/specimen/Nunito+Sans (proof file to store) | Pending (`OQ-007`) |
| `LIC-003` | Unity 6 LTS, URP, Input System, TextMeshPro, Test Framework | Unity Technologies | Engine/packages | Unity Terms / Companion Licence (verify current plan) | Yes under valid Unity licence | No required in-game attribution unless terms require | Per Unity terms | https://unity.com/legal (store licence proof at bootstrap) | Pending |
| `LIC-004` | Git LFS | GitHub/Git LFS contributors | Tooling | MIT | Yes (not shipped) | No | Yes | https://git-lfs.com | Pending |
| `LIC-005` | Python 3.12 interpreter + standard library | Python Software Foundation | Tooling | PSF License 2.0 | Yes (not shipped) | No (not shipped) | Yes | https://docs.python.org/3/license.html | Pending |
| `LIC-006` | Visual art library (`AST-*` 121 bases / 225 outputs) | Project-owned original, commissioned artists or AI-assisted tools; records per asset pending | Art | Project-owned/commissioned terms; AI disclosure to Steam survey | Yes with proof | Per commission/OFL/ai terms | Per terms | `asset-engine.md`; contracts/tool terms to store | Pending (`OQ-007`) |
| `LIC-007` | SFX library (74 bases / 124 outputs) | Project-owned original/commissioned/generated; records pending | Audio SFX | Project-owned/commissioned terms; AI disclosure if used | Yes with proof | No required unless vendor terms say so | Per terms | `asset-engine.md`; receipts/tool terms | Pending |
| `LIC-008` | Music cues/stems (`MUS-001..012`, 19 stems) | Original composition/recording commissioned or project-owned; composer agreement pending | Music | Project-owned/commissioned terms; no copyrighted melody | Yes with proof | Per composer agreement | Per agreement | `asset-engine.md`; composer contract | Pending |
| `LIC-009` | GitHub Actions CI | GitHub | Tooling/service | GitHub Terms of Service | Yes (CI only) | No | N/A | https://docs.github.com/en/site-policy/github-terms | Pending |
| `LIC-010` | Steam distribution | Valve Corporation | Platform/distribution | Steam Distribution Agreement / Steamworks terms | Yes under Steamworks agreement | Per Valve terms | N/A | https://partner.steamgames.com/documentation | Pending |
| `LIC-011` | Fallback system fonts Segoe UI / Arial | Microsoft / Monotype (OS-provided) | Font fallback | OS-provided; not redistributed in game package | N/A — not bundled | No | No | Installed Windows fonts; fallback only | N/A |
| `LIC-012` | UI/icon/VFX renders and store art (`AST-UI-*`, `AST-VFX-*`, `STORE-*`) | Project-owned original/commissioned/AI-assisted; records pending | Art | Project-owned/commissioned terms; AI disclosure to Steam survey (`POL-012`) | Yes with proof | Per terms | Per terms | `asset-engine.md`; contracts/tool terms | Pending |

**AI disclosure:** any AI-assisted visual/audio/marketing output is disclosed accurately in the Steam content survey (`POL-012`), recorded per asset in the licence register, reviewed for third-party IP similarity before shipping, and never used to claim human authorship where disclosure is required. No proof is claimed before files exist.

### 5.5 IP clearance, terms, support and incident handling

- **Trademark / similarity check:** `Springboard Challenge — The Little Thing That Could`, Pogo, Bounceria, Pip, Sprig, Odo, Fen and the logo/icon require formal trademark and "too similar to existing game" search across target markets before commercial art production (`OQ-003`). No copied mechanics text, characters, art, UI, music, sound or code from existing games; mechanics are original implementation of the user's brief. Alt names remain possible; any rename updates IDs/data/store copy and regenerates affected assets.
- **Ownership assignment:** every commissioned artist/composer/voice-free audio contributor signs a work-for-hire/assignment confirming project ownership and licence proof; employee/contractor terms recorded.
- **Terms / EULA:** a short EULA/terms page is recommended for Steam distribution, covering licence to play, no warranty, local save data, refunds via Steam, acceptable use (none online), IP ownership and support contact; legal review before submission (`OQ-012`). If not required by Steam review, record the decision and link from store/settings as plain text.
- **Support:** support email/contact listed on store page and in `README`/release notes; FAQ covers save location, controller, accessibility settings, how to report bugs, refunds via Steam; review response within 3 business days (`ASM`). No in-game external links/URLs/tracking.
- **Security:** no secrets in client, no PII in logs, no admin rights, no network calls, no auto-updater at launch; local save checksum/backup prevents casual tamper; report vulnerabilities privately to project owner; incident steps: detect → disable/replace affected build via Steam depot branch or hotfix → notify owner/legal → fix with tests → document in `DEC`/`RISK` → review.
- **Incident process (privacy/purchase/store):** since no purchases/ads/telemetry exist, the realistic incidents are save-corruption, crash, or store-copy/rating issue; detect via support/reviews/platform reports → pause rollout/rollback depot if needed → fix/test → publish hotfix → update privacy notice/rating if needed → record post-mortem.

## 6. Gate 6 release-readiness assessment

**Status: `HOLD — verification pending`.** The design package is complete at Standard design level; no Unity build, production assets, tests, playtest or legal sign-off exists yet. Required before release:

1. Unity project bootstrap and exact package/Unity patch pinned (`OQ-005`); `SpringCore2D` implementation and 100-run determinism proof (`TC-GP-021`).
2. All 16 levels pass Unity replay at par (`TC-LVL-004`), with geometry tuned; no soft lock; hint parity (`TC-LVL-005`).
3. All production assets/audio built from `asset-engine.md`, in-camera 2.5D review, no `TEMP-ASSET`, licence proofs and AI disclosures recorded.
4. 82 test cases executed with evidence; 13-case smoke pass; 30-minute soak; performance budgets on three hardware classes; Windows 10/11, aspect/window/input/lifecycle pass.
5. Two playtest rounds complete; `TC-PT-001` Gate 4 thresholds met (or design fix + retest); Thank You Test yes; `OQ-002` closed.
6. Accessibility audit/build verification: contrast, colourblind, keyboard-only, sound-off full run, reduced-motion full run, 150% text, Narrator, photosensitivity/flash review, haptics toggle.
7. Full Ethics Audit re-run on release candidate: all rows PASS, zero open FIX, sign-off owner/date recorded.
8. Legal/privacy/compliance review: privacy notice/EULA, font licences, all asset licences, AI disclosure, IP/trademark clearance (`OQ-003`), official age rating (`OQ-004`), policy re-verification `POL-001..012`, store assets/copy approved in Steamworks.
9. Release candidate reproducible build with debug strip scan clean (`TC-REL-002`), rollback depot branch ready, support/FAQ and review plan live.

## 7. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source, date, owner and next review; policy re-verification is tracked.
- [x] Store assets, copy, preview storyboard and screenshot plan are specified per platform with honest claims; screenshots are capture briefs.
- [x] Soft-launch plan has a 2-4 week window, metrics and go/no-go gates (`ASM`).
- [x] MVP scope, cut list, roles, milestones, budget assumptions, DoD and 17-row risk register exist.
- [x] Age rating prep, privacy policy outline, data inventory, consent (N/A) and children's rules are specified.
- [x] Every third-party asset/package is in the licence register (`LIC-001..LIC-012`); proof pending items are marked.
- [x] Trademark/similarity check is planned and tracked as `OQ-003`, not falsely claimed complete.
- [x] 90-day post-launch plan has rollback and hotfix procedures, review cadence and no fake urgency/paid-progress.
- [x] Legal/privacy sign-off owner is named as role and date is pending; no fake sign-off.
- [x] No store copy violates `ethics.md` rule 15 (no guaranteed retention, revenue or addiction).
- [x] **Compliance note:** release/legal checklist is complete at design level; all legal, rating, licence, store-policy, performance and build verifications remain `HOLD — verification pending` until owners complete them.
