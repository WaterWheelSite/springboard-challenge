# Springboard Challenge — The Little Thing That Could
## Complete Game Design and Implementation Master Document

| Control | Value |
|---|---|
| Package version | 1.0.0 |
| Date | 2026-12-24 |
| Preset | **Standard** (`ASM-001`, `DEC-001`) |
| Repository | `https://github.com/WaterWheelSite/springboard-challenge` (public, created 2026-12-24) |
| Output root | `C:\Work\Game-dev\springboard-challenge\.docs\gameplan\` |
| Source brief | User brief "Springboard Challenge — The Little Thing That Could" (`FACT-USER`, 2026-12-24) |
| Status | Design package complete at Gates 1, 2, 3 and 5 (design level); Gate 4 `HOLD — awaiting prototype test results`; Gate 6 `HOLD — verification pending` |
| Evidence labels | `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK`; psychology claims add Research / Limited / Heuristic |

This is the single complete master document for the design package. Every section below summarises a fuller owning file and records the IDs needed to navigate the package; registers are snapshotted in section 21, traceability and the final self-check in section 22, and the honest gate/handoff state in section 23. No Unity project, production asset, playtest or build exists yet; all runtime claims are `HOLD` until real evidence exists.

---

## 1. Executive summary and core identity

**Springboard Challenge — The Little Thing That Could** is a **2.5D story-driven puzzle adventure** set in **Bounceria**, a toy-storybook world once kept moving by enormous living springs. When the springs lose their elasticity, **Pogo** — a tiny coral spring creature with mechanical coil legs — wakes in an abandoned workshop and discovers he can store compression as energy, launch himself, and share that energy with springs, machines and creatures.

**Core identity:** *Every great journey begins with something small being pushed down before it can rise.* The game is not a platformer, a demolition game or a sports game. Every puzzle is about reading a room, choosing compression/angle, and using **stored potential energy** to wake relays, fill ports, place springs, launch parcels and help five dreamers reach the places they gave up on. The emotional story and physics gameplay are one system: each creature's dream is attached to a spring mechanism the player directly operates.

**The one thing that must be fun:** the trajectory "aha" — compressing Pogo, reading the dotted arc, releasing, and watching a chain of surfaces, relays, parcels, ports and Dream Launches answer with tactile squash-and-stretch feedback and a warm world restoration.

**Experience Hypothesis:** *For players who enjoy tactile physics puzzles and warm story-rich worlds (mastery seeker + explorer), Springboard Challenge delivers the fantasy of being a tiny spring creature whose stored compression becomes launches, relay chains and dream-making pushes that wake a sleepy elastic world, through deterministic hold-charge/aim/release physics with energy transfer, Pocket Springs, relay channels and five elastic surfaces, and succeeds if at least 4 of 5 target playtesters understand the goal unaided after playing LVL-01-01, LVL-01-02 and LVL-01-04, can explain how one launch triggers a relay chain, want to play more, and rate median enjoyment and fairness at least 4 out of 5.*

**Package at a glance:**

| Area | Result |
|---|---|
| Genre / view | 2.5D side-view story puzzle adventure; pre-rendered 2.5D-looking sprites on layered 2D sets; deterministic 2D gameplay plane |
| Core verb | Hold to compress, aim, release to launch; transfer energy; place Pocket Springs; trigger relays; ride surfaces; complete the goal |
| Story twist | Every creature has a forgotten dream attached to a spring; filling it launches them safely toward that dream |
| Launch content | 4 chapters × 4 levels = **16 levels**; **8** full sample levels; **24** skippable beats; **5** cast; **8** restorations; **5** Journal pages; **48** Sparks; one ending |
| Platform / model (`ASM`) | Windows 10/11 x64 (Steam); keyboard+mouse, keyboard-only, XInput gamepad; premium one-time purchase; no ads, IAP, telemetry, notifications or live ops |
| Physics | Custom fixed-point `SpringCore2D` at 120 Hz, Q32.32 Int64, 0.5° aim table, speed cap 22.0 m/s, no Unity Rigidbody outcomes |
| Assets | 121 base `AST` assets → 225 visual outputs; 185 animation sheets; 74 SFX bases → 124 outputs; 12 music cues → 19 stems; 11 store assets; 2 source fonts; **564 generated/captured outputs + 2 source-only fonts**, 0 missing prompts |
| Quality | 36 requirements, 82 test cases, 120 traceability links, 22 reward rows, 55 ethics rows PASS at design level, 17 risks, 12 policies, 12 licences, 24 assumptions, 20 decisions, 12 open questions |

---

## 2. Game profile, classification and player experience

**Player fantasy:** You are Pogo, the smallest creature in Bounceria, and every big thing in the world is waiting for one well-timed push.

**Player promise:** *Every great journey begins with something small being pushed down before it can rise.* Read the room, compress, aim, launch, share stored energy, and watch a chain of springs — and a cast of dreamers — rise with you.

**Core loop:** Read the room and dream goal → aim and hold Compress (dotted preview) → release to launch → land, bounce or pass a relay → transfer CU into a port or place/retrieve a Pocket Spring → watch gates, bridges, parcels, cradles, Dream Membranes and Dream Launches answer → reach the End Blossom or finish the dream → see exact Sparks and a story beat → witness the world change → next decision or clean stop.

**Win / recovery / stopping:** Complete all required ports, cradles, relays and (when required) the End Blossom. There is **no health, timer, shot limit or fail screen**. Out-of-bounds, stuck, an unrecoverable parcel or manual Reset opens the calm **Recoil card** with Retry primary; Retry restores the attempt in under 1 second and never removes saved progress. Natural stopping points occur after every Solved card with "Progress saved", every skippable story beat, every restoration and chapter close.

**Player Needs Profile:**
- **Primary:** mastery seeker (tactile physics-puzzle planner) + explorer (story-rich, restorative world).
- **Secondary:** relaxer (no timer, free hints, unlimited Resets) + collector (48 Sparks, 5 Journal pages, 8 restorations, Dreamkeeper badge).
- **Top three needs:** competence, autonomy, relatedness. **Additional:** curiosity, calm, self-expression, completion.
- **Not targeted:** competition, social comparison, status spending, FOMO, daily obligation, gambling-style luck, pay-to-progress, combat or domination.
- **Thank You Test sentence:** "I'm glad I played: I worked out a fair bouncing route in my own way, watched a small spring creature help a bird fly and a giant wake gently, and stopped at a warm, clear ending without being sold anything or made to feel behind."

**Independent classification axes:**

| Axis | Value |
|---|---|
| Experience / genre | Puzzle (primary), narrative adventure (secondary), physics/arcade feel influence |
| Session model | Level session (level 2-12 min; session 20-35 min) |
| Content structure | 4 chapters × 4 handcrafted levels = 16; linear chapter unlock; 48 Sparks; 8 restorations; one ending |
| Dimension | 2.5D — 2D gameplay plane with pre-rendered 2.5D-looking sprites and layered environments (`DEC-003`) |
| Camera | Side-view orthographic, fixed room framing, tiny aim inset and intro push, four-layer parallax, no free camera |
| Art style / representation | Stylised storybook toy; warm, tactile, whimsical, bouncy; rendered sprites on layered 2D sets |
| Interaction | Aim, hold-to-charge, release-to-launch, cancel; contextual transfer/place; keyboard, mouse, gamepad |
| Narrative | Character-led linear story, 24 skippable two-line beats, 8 visible restorations, one warm ending |
| Complexity | Layered — one compression verb grows into five surfaces, ports, three relay channels, Pocket Springs, Siphon Roots, Dream Launches and parcel/cradle chains |
| Platform / input | Windows PC (Steam) x64; keyboard+mouse, keyboard-only, XInput gamepad (`ASM-002`, `ASM-006`) |
| Business model | Premium one-time purchase; no ads, IAP, subscriptions, telemetry, notifications or live ops (`DEC-011`) |
| Production scale | Small team 5-7 people, 9-12 months (`ASM-015`) |
| Preset | **Standard** (`ASM-001`, `DEC-001`) |

**Audience and constraints:** 10+ family-friendly general audience (`ASM-005`); no gore, horror, gambling, social pressure, purchases, accounts, chat, external links or data collection; target ESRB E10+ / PEGI 7 pending official rating (`OQ-004`). Full accessibility set: colourblind patterns + icons, sound-off completion, reduced-motion completion, 150% text, keyboard-only, gamepad parity, screen-reader labels/state announcements, high contrast, under 3 flashes/s, no full-screen white flash, haptics toggle default off, extended arc preview (`accessibility-localization.md`).

---

## 3. Launch scope and content map

**Structure:** 4 chapters (`CHAP-01..CHAP-04`), 4 levels each = **16 handcrafted levels** (`LVL-01-01..LVL-04-04`). Content types: 2 Tutorial, 6 Standard, 6 Story, 2 Spectacle. Tiers: 2 Tutorial, 1 Easy, 6 Medium, 4 Hard, 3 Expert. Eight `sample=true` full samples cover every tier and type: `LVL-01-01`, `01-02`, `01-03`, `01-04`, `02-01`, `02-03`, `03-02`, `04-04`. All 16 levels are fully authored in `data/levels/*.json` with canonical solutions.

| Chapter | Title / location | Levels and new ideas | Restorations |
|---|---|---|---|
| `CHAP-01` | **The First Bounce** — Abandoned Spring Workshop | `LVL-01-01` First Compression (Tutorial, par 2): compress/aim/launch; `LVL-01-02` Pass It On (Tutorial, par 1): Transfer/Port/gate; `LVL-01-03` A Pocket of Spring (Easy, par 2): Pocket Spring/socket; `LVL-01-04` The Waking Bell (Medium, Story, par 2): Relay A + Bell Clapper + cradle | `RST-001` Waking Bell and lamps |
| `CHAP-02` | **Beyond the Clouds** — Floating Islands | `LVL-02-01` The Bird Who Forgot (Medium, Story, par 1): Dream Launch of Pip; `LVL-02-02` Cloudstep Garden (Medium, par 2): Cloud Puff + Still Amber; `LVL-02-03` Seed Over the Gap (Medium, Story, par 2): 200 CU planter + Sprig; `LVL-02-04` The Bridge That Grew (Hard, Spectacle, par 2): Relay B + Dream Membrane + flower bridge | `RST-002` Pip's Flight, `RST-003` Bridge Tree, `RST-004` Island Clockwork |
| `CHAP-03` | **The Lost Potential** — Archive of Unused Tomorrows | `LVL-03-01` Unused Tomorrows (Medium, par 2): Siphon Root + Relay A; `LVL-03-02` The Heart Asleep (Hard, Story, par 2): two 150 CU heart lobes, two siphons/relays, Odo wakes; `LVL-03-03` Siphon Switchback (Hard, par 2): Channel C + Resonant Gel + cradle; `LVL-03-04` The Keeper's Door (Expert, Story, par 3): relay/siphon/port/socket expert lock | `RST-005` Heart Awakened, `RST-006` Archive Gate |
| `CHAP-04` | **The Greatest Launch** — The Original Spring Engine | `LVL-04-01` The Tinker's Workshop (Medium, Story, par 3): sequential 100 + 200 CU machine ports; `LVL-04-02` Gears of Tomorrow (Hard, par 2): two-channel parcel chain; `LVL-04-03` Every Little Push (Expert, par 3): all-tools remix; `LVL-04-04` The Greatest Launch (Expert, Spectacle, par 2): relay chain + Side Port + Dream Membrane + 300 CU Spring Engine | `RST-007` Tinker's Machine, `RST-008` The Greatest Launch |

**Difficulty / pacing:** ramps over two or three levels, relief Medium levels after Hard/Expert ramps (`LVL-03-01`, `LVL-04-01`), first-try targets from 95% (L01) to 30% (L16) (`ASM`). No timers, no daily gates, no purchase gates, no launch limit. Hints and Resets are free and unlimited. Level data schema `spring-level/1`; all 16 canonical plans pass event-level replay in `tools/verify_level_solutions.py`; ballistic/geometry replay remains `TC-LVL-004` HOLD until Unity exists.

**Full narrative and restorations:** see section 7; full level samples and pipeline in `levels.md`.

---

## 4. Core mechanics, controls and rules

**Controls (`CTRL-01..10`; full table in `mechanics.md` section 2):**

| Control ID | Action | Mouse+keyboard | Keyboard-only | Gamepad |
|---|---|---|---|---|
| `CTRL-01` | Aim | Move pointer | Arrows/WASD; Shift = 0.5° fine | Right stick; LB = fine |
| `CTRL-02` | Compress / charge / launch | Hold/release LMB | Hold/release Space | Hold/release A/Cross |
| `CTRL-03` | Cancel charge | RMB | Backspace | B/Circle |
| `CTRL-04` | Transfer stored CU | E or HUD prompt click | E | X/Square |
| `CTRL-05` | Place/retrieve Pocket Spring | F or HUD prompt click | F | Y/Triangle |
| `CTRL-06` | Fine aim modifier | N/A (pointer continuous) | Shift + aim | LB + right stick |
| `CTRL-07` | Hint | HUD icon | H | D-pad Up |
| `CTRL-08` | Reset attempt | HUD Reset or hold R 250 ms | Hold R 250 ms | Hold Back/View 250 ms |
| `CTRL-09` | Pause / Back | Esc or HUD Pause | Esc | Start/Menu |
| `CTRL-10` | UI navigation | Mouse/wheel | Arrows/WASD, Enter/Space, Tab, Esc | D-pad/left stick, A/Cross, B/Circle |

**Core rules (`mechanics.md` section 3):**
- **Charge/launch:** anchored Pogo stores `storedCU` 0-100 at 55 CU/s; release <5 CU cancels; release 5-100 CU launches at `v = 5.0 + 0.13×CU` m/s (5.65-18.0 m/s) along the 0.5° quantized aim direction; consumed CU becomes 0; speed cap 22.0 m/s; no mid-air charging or steering.
- **Dotted preview:** standard preview ends at first solid/elastic impact; Extended Arc Preview option continues through first elastic bounce; neither changes physics or Sparks.
- **Surfaces:** Bounce Moss e=0.95; Cloud Puff e=1.00 +2.0 m/s; Still Amber e=0 stops and anchors; Resonant Gel e=1.08 +1.5 m/s; Dream Membrane e=1.05 +6.0 m/s only when a relay channel wakes it (dormant has no collision).
- **Energy transfer:** anchored at a listed contact perch, transfer 1-100 CU per press at 1:1 with 350 ms latch, never in flight; port fill caps at required CU; onFill fires once per attempt (gate, Dream Launch, heart lobe or finale).
- **Pocket Springs:** `setterKits` 0-2 per level; place/retrieve only at listed near perches; placed socket launches along its fixed authored angle/speed; socket bounces do **not** increment player launches.
- **Relay channels:** A (coral triangle), B (violet star), C (teal circle); one-shot per attempt; Pogo or a parcel entering a 0.38 m relay at ≥1.5 m/s fires all linked receivers once (gate, bridge, membrane, parcel launcher, Siphon off); later switches on an active channel become spent.
- **Bodies/cradles:** movable parcel launches only from rest via linked receiver; obeys same gravity/surfaces but cannot charge; triggers relays at ≥1.5 m/s; locks only into a matching cradle while flying; locked body never moves/relaunches.
- **Siphon Roots:** while active, charge gain is 0 CU/s inside the radius, with lock icon + "Siphoned" text, hum and wisps; **no damage, no stored-CU loss, no timer**; linked relay switches it off for the attempt.
- **Dream Launches:** filling a dream port launches Pip/Sprig/Odo on a safe 1.2-1.8 s scripted golden arc that cannot miss or fail; skippable; arrival blooms and restoration/story resumes.
- **Goal:** all required ports fired, cradles locked, relays spent and (if required) Pogo anchored at End Blossom. Completion is checked after each resolved operation and beats Recoil on the same tick.
- **Sparks:** Spark 1 = complete; Spark 2 = complete with zero manual Resets and zero auto-recalls; Spark 3 = Spark 2 and player-initiated launches ≤ `parLaunches`. Boundary: with par 2, 2 launches/0 Resets → 3 Sparks; 3 launches/0 Resets → 2 Sparks; 2 launches/1 Reset → 1 Spark. Worse replays never reduce saved best. No timer or launch limit.
- **Recoil/Retry:** out-of-bounds (`x<-0.8`, `x>22.8`, `y<-1.0`, `y>13.6`), stuck (`speed<0.10` for 0.75 s while not anchored), lost parcel or manual Reset → calm Recoil card; Retry is primary, playable in <1 s; all saved progress preserved.
- **Hints/assist:** free unlimited 3 tiers generated from `canonicalSolution` (Tier 1 goal/verb, Tier 2 target/perch, Tier 3 ghost aim/charge); never auto-apply; after 3 Resets the Recoil card quietly offers a free Hint once per visit.
- **Tutorial:** first four levels teach compression/launch, transfer, placement and relay chains with one-idea prompts; skippable and replayable from Settings; wrong input gives a gentle nudge, never punishment.

**Objects `OBJ-001..018`:** Pogo; Bounce Moss; Cloud Puff; Still Amber; Resonant Gel; Dream Membrane; Dream Bulb port; Heart Spring Lobe; Spring Engine Core; Relay Switch; Relay Launcher; Setter Socket + Pocket Spring; Movable Parcel; Impact Cradle; Siphon Root; Launch Gate; Dream Bridge; End Blossom. No currency, power-ups, collectibles or upgrades exist; full table in `mechanics.md` section 4.

**Mechanics `MECH-001..011`:** 001 compression & directional launch; 002 elastic surfaces; 003 material identity/readability; 004 energy transfer & ports; 005 relay channels; 006 Dream Launches; 007 movable bodies & cradles; 008 Pocket Spring placement; 009 Siphon Roots; 010 goals/par/Sparks; 011 tutorial, hints & kind recovery. Each has a need, principle, evidence strength, mastery arc and UX mitigation in `mechanics.md` section 9.

---

## 5. Simulation and determinism

Full model in `simulation.md`; `PARAM-01..16`, `VAL-SIM-01..06`.

- **Boundary:** Pogo, at most one movable parcel, terrain, pads, gates/bridges, ports, relays/receivers, sockets, cradles, siphons, goal and READY snapshots. Presentation never writes simulation state.
- **Units / representation:** metres in a 22.0 × 12.4 m room, origin bottom-left, +x right, +y up. All physics uses **Q32.32 signed 64-bit fixed-point**; aim uses a 720-entry 0.5° integer-indexed `COS_Q`/`SIN_Q` table; launch velocity, gravity and collisions use integer arithmetic only.
- **Step:** 120 Hz (`dt = 1/120 s`), gravity 16.0 m/s² downward, Pogo r=0.28 m, parcel r=0.25 m, no air drag, speed cap 22.0 m/s, max flight 8.0 s. Swept-circle vs AABB/one-sided segment; earliest time-of-impact wins; ties by collider priority then stable ID; max 4 contacts per body per tick.
- **Tick order:** sample input intents → apply anchored charge/transfer/place/cancel/release → integrate → resolve contacts → sockets/relays/cradles checks → execute newly triggered relay receivers in authored order → resolve port onFill → settle/anchor/stuck/bounds → goal evaluation (completion beats Recoil) → READY snapshot + state hash + emit ordered events.
- **Surface formulas:** `vout = vt + (-e·vn + boost)·n`, front-face contacts only, clamped to 22.0 m/s; profiles per `PARAM-06..10`; solid wood/stone top anchors when normal speed <0.8 m/s, side e=0.18, ceiling e=0.05.
- **Determinism proof:** `TC-GP-021` / `VAL-SIM-05`: 100 repeated canonical replays for `LVL-01-04`, `02-04`, `03-04`, `04-04` on two hardware classes and at 30/144 FPS render caps must produce identical state hashes, contact order, port fills, cradle locks, siphon states and rest perches. Unity Rigidbody physics never owns any outcome.
- **Save continuation:** READY snapshot only (no mid-flight/mid-charge save); state hash tied to level definition hash; mismatch discards snapshot and restarts at START with a neutral toast. App kill during flight restores last READY snapshot.
- **Validation scenarios:** `VAL-SIM-01` charge/launch/surface math; `VAL-SIM-02` transfer/port/relay/socket; `VAL-SIM-03` parcel chain/cradle/recovery; `VAL-SIM-04` siphon/membrane gating; `VAL-SIM-05` 100-run determinism; `VAL-SIM-06` event-level replay of all 16 levels (active design-time check). Execution of `VAL-SIM-01..05` in Unity remains `HOLD`.

---

## 6. Progression and economy (progression-only, no currency)

Full design in `economy.md`. There is **no currency, shop, upgrade tree, loot, energy, timer, daily reward or economy simulator** (`DEC-016`).

- **Unlocks:** chapters/levels unlock by **completing** levels, never by Spark count or payment (`UNLOCK-01..08`). All 16 levels, 24 beats, 8 restorations, 5 Journal pages, 48 Sparks, all hints and the ending are included in the one-time purchase.
- **Counters (`CNT-01..04`):** Sparks 0-48 (3 per level, no sink); Journal pages 0-5 (Pogo at start; Pip L05; Sprig L07; Odo L10; Fen L13); Restorations 0-8 (`RST-001..008`); Dreamkeeper badge locked/earned at 48/48 Sparks. All non-spendable.
- **Whole-game balance:** 16 levels; canonical par launches total 34; max 48 Sparks; level time targets 2.0-12.0 min; first run 2.5-4 h (`ASM`). Day 1 first session reaches Chapter 2 start; Day 7 (expected 2-4 sessions) reaches Chapter 3-4; Day 30 is only an optional mastery/Dreamkeeper checkpoint. No time gates or streaks exist.
- **Integrity:** capped integer counters; idempotent completion/restoration/beat sets; best Sparks = max(old, new); Reset counters persist across Retry until completion or Map re-entry; SHA-256 save checksum, backup, migration; clock changes have no effect because no timers exist; no spendable value or dominant strategy exists.
- **Simulator:** `N/A — no economy or ads exist`; deterministic progression logic is covered by `TC-PROG-001/002`, `TC-GP-015`, `TC-SAVE-005`.
- **Psych rationale:** optional mastery, visible next step, keepsake ownership, visible world change and a far-horizon badge serve competence/autonomy/relatedness/completion without pressure (Limited/Heuristic); see `economy.md` section 8.

---

## 7. Narrative, cast, restorations and ending

Full narrative in `narrative.md`.

**Premise:** Bounceria's living springs once stored natural motion and returned lift, light and travel. When they lost elasticity, places became unreachable and creatures stopped trying to reach their dreams. Pogo wakes in an abandoned workshop and discovers compression, launch and energy sharing. He meets dreamers whose "potential springs" are the puzzle mechanisms themselves. The ancient Spring Engine was built by Fen to collect unused potential during lean seasons and give it back; it became stuck open, collecting dreams faster than it returned them. There is no villain: the resolution is to wake the mechanism, share the push and launch the dreams home.

**Cast (`CH-01..CH-05`, each with want / flaw / change):**

| ID | Name | Role | Want / flaw / change | Signature |
|---|---|---|---|---|
| `CH-01` | Pogo | Player / tiny spring creature | Wants to help the world bounce; fears he is too small; learns many small shared pushes raise a world. | Coral spring ball, cream coil belly, brass coil legs, wind-up key; squash/boing; marimba pops. |
| `CH-02` | Pip | Bird who forgot how to fly | Wants Cloud Nest; gave up after springs stopped; opens her wings after one brave launch. | Sky-blue bird, cloud crest, leaf cap; hides then glides; flute chirps + bell. |
| `CH-03` | Sprig | Seed with a giant dream | Wants to grow a bridge between islands; thinks he is too small; blooms into a bridge tree. | Golden-green seed, leaf hands; wobbles then grows; seed rattle + leafy marimba. |
| `CH-04` | Odo | Sleeping giant with heart-shaped spring | Wants to wake without shaking others; hides in sleep; wakes gently and lifts the archive door. | Mossy slate hill-giant, brass joints, heart-spring, shoulder flowers; slow hum + felt heartbeat. |
| `CH-05` | Fen | Forgotten inventor of the Spring Engine | Wants to finish the Greatest Launch; carries guilt and perfectionism; accepts help and launches with the team. | Elderly round tinker, brass goggles, thimble hat, teal coat, gear satchel; clockwork tinkles + warm reed. |

**Beats:** 24 (`STB-001..STB-024`), each exactly two lines of at most 72 English characters, skippable, replayable from the Journal, warm and non-shaming. Structure: Ch1 STB-001..006 (waking, first bounce, Waking Bell, Pip calls); Ch2 STB-007..012 (Pip flies, Sprig grows, warm motes sink below); Ch3 STB-013..018 (Siphon Roots, Odo wakes and reveals the network stored unused dreams, archive opens); Ch4 STB-019..024 (Fen, engine's purpose, every little push, team encouragement, Greatest Launch and closure). Midpoint reframe at `STB-015`.

**Mystery boxes:** Ch1 "Why did every spring stop at once?" (STB-002 → STB-012 → STB-015); Ch2 "Where is the warm lift going?" (STB-007 → STB-012 → STB-013); Ch3 "Why would springs collect dreams?" (STB-015 → STB-018 → STB-021); Ch4 "Can one tiny spring restart the Greatest Launch?" (STB-019 → STB-023 → STB-024).

**Restorations (`RST-001..008`):** Waking Bell & lamps (L04); Pip's Cloud Nest (L05); Bridge Tree (L07); Island Clockwork (L08); Odo's Heart Awakens (L10); Archive Gate (L12); Tinker's Machine (L13); The Greatest Launch (L16). Each maps to an art overlay `AST-WORLD-001..008`, animation `ANM-WORLD-001..008`, sound `SFX-WORLD-001..008`, caption and persistent Map state; saved before animation; skippable without losing state.

**Ending:** one warm ending via `STB-024` after `LVL-04-04`; no choice screen, best/true label, paid epilogue or Spark gate. Story keys `story.stb_<nnn>.l1/.l2`; no baked text; no voice acting, captions carry all meaning.

---

## 8. Game feel and reward

Full ladder, colour-combo values and rows in `reward-map.md`.

**Feedback principles:** first feedback within 100 ms; better play earns bigger feedback; escalate within a chain then reset to calm; no back-to-back intensity 4-6 peaks; every effect clarifies cause/effect and never hides information; every reward has reduced-motion and non-colour/sound-off backups.

**Six-step colour-combo ladder (summary; exact hex/timings in `reward-map.md` section 2):**

| Step | Name | Trigger | Base / glow | Particle | Duration | Pitch | Haptic |
|---|---|---|---|---|---|---|---|
| 1 | Tick | Compression begins, segment, aim tick | `#FFD166` / `#FFE8A3` | 4 amber rings | 120 ms | C5 | `HAP-001` |
| 2 | Pop | Full charge, launch, bounce | `#FFD166` / `#FFF0B8` | 8 cream sparks + sun ring | 180 ms | D5 | `HAP-001` |
| 3 | Burst | Relay, cradle, port, multi-step combo | `#F2A93B` / `#FFE0A0` | 12 orange-gold petals | 260 ms | E5 | `HAP-002` |
| 4 | Chain bloom | Multi-receiver chain, membrane launch, True Spring | `#F26B4E` / `#FFB199` | 16 coral petals + mint sparks | 360 ms | G5 | `HAP-002` |
| 5 | Payoff | Level solved | `#FF8E7A` / `#FFD166` | 24 rose-gold petals + check halo | 900 ms | A5 + D major | `HAP-003` |
| 6 | Dream bloom | Restoration, Dreamkeeper, finale | `#F5A18C` / gold + mint | 36 petals + ivory motes | 1600 ms | C6 + D major | `HAP-003` |

**Reward rows `DM-001..DM-022`:** compression begins, full charge, launch, elastic bounce, strong boost, transfer pulse, port filled, relay fired, multi-receiver chain, cradle lock, Pocket Spring placed/ridden, Siphon off, warm story response, Recoil comfort, level solved, True Spring mastery bonus, restoration milestone, creature dream comes true, Dreamkeeper 48 Sparks, Greatest Launch ending, hint reveal, Journal page unlock. Every row has trigger, expectation, skill-based surprise, visual/sound/haptic IDs, exact timing, level 1-6, frequency cap, need/principle/evidence strength, reduced-motion version and colour step/N/A. No reward is tied to payment or chance.

**Solved timeline:** 0 ms freeze 60 ms → step 4 glow → 120-320 ms quiet dip → 320 ms payoff chord `SFX-WIN-001` → 360 ms Spark 1 fills; stats count from 700 ms; Spark 2/3 fill only when earned at 900 ms → 1500 ms Continue/Map buttons → 1800 ms settled with exact stats and "Progress saved". Recoil timeline: 0 ms trigger → 260 ms calm cushion swirl → `SCR-RECOIL-01` Retry focused; Retry playable in <1 s; no buzzer/red flash/ad/purchase.

---

## 9. Screens and UI

Full specs in `screens-and-ui.md`.

**17 screens/overlays:** `SCR-SPLASH-01` Splash; `SCR-MENU-01` Main Menu; `SCR-MAP-01` Dream Map; `SCR-LEVEL-INTRO-01` Level Intro; `SCR-GAME-01` Gameplay HUD; `SCR-TUTORIAL-01` Tutorial overlay; `SCR-PAUSE-01` Pause; `SCR-HINT-01` Hint panel; `SCR-RECOIL-01` Recoil card; `SCR-SOLVED-01` Solved/Spark card; `SCR-STORY-01` Story beat; `SCR-RESTORE-01` Restoration overlay; `SCR-JOURNAL-01` Dream Journal; `SCR-SETTINGS-01` Settings; `SCR-CREDITS-01` Credits; `SCR-SAVE-RECOVERY-01` Save Recovery; `SCR-DREAMKEEPER-01` Dreamkeeper. Each has purpose, requirement IDs, preconditions, layout, elements, states, actions, animations in/out, sounds, back behaviour, edge cases, accessibility and Analytics (`N/A — no telemetry`).

**N/A screens:** shop/store, daily reward/puzzle, language selector (English-only launch; read-only note), privacy/consent, rate prompt, ad offers, purchase/restore, notification settings, ending choice, online/offline error (replaced by Save Recovery). No purchase, ad, consent, parent-gate or notification path exists.

**Flow rules:** Back closes top overlay then parent; gameplay Back opens Pause; 300 ms navigation/confirm debounce; focus loss auto-pauses and mutes; confirmation before discarding an attempt; focus restored to invoker; no trap states. Main Menu has four primary actions (Continue/New Journey, Dream Map, Settings, Quit) with Continue largest/focused. Journal from Map/Pause/Solved; Settings from Menu/Pause; Credits from Settings; Dreamkeeper from Journal.

**2.5D UI look:** same Warm·Tactile·Whimsical·Storybook·Bouncy identity and `art-assets.md` section 3 tokens: top-left 45° light, 4 px `#1E3330` outline, layered shadow/body/highlight, 2-3 stop gradients, bevels 8 px primary / 6 px secondary/icon / 8 px panel / 12 px modal / 6 px card, soft shadows per elevation ELEV-0..3, pressed buttons travel exact bevel height. No flat unshaded final rectangles.

**Colour tokens and contrast:** `COL-BG-DEEP #163A3B`, `COL-BG-MID #245557`, `COL-SURFACE #F7E8CB`, `COL-SURFACE-ALT #EAD6AF`, `COL-TEXT-PRIMARY #1E3330` (11.05:1 on surface), `COL-TEXT-SECONDARY #4B5B55` (5.93:1), `COL-TEXT-ON-DARK #FFF3DF` (11.24:1 deep / 7.62:1 mid), primary button `#FF8C6E` (ink 5.87:1; hover `#FFA084` 6.75:1; pressed `#F07A5C` 4.86:1), secondary `#2A7168` (cream 5.23:1; hover `#2D786E` 4.76:1; pressed `#1F5A53` 7.23:1), accent `#F2A93B` (ink 6.69:1), success `#1F7A56` (cream 4.81:1), warning `#D9822B` (ink 4.57:1), error `#B8433A` (cream 4.90:1), disabled `#D7CFC0` (ink 8.64:1), focus outer `#0E3B3D` (10.14:1 on surface) + inner `#FFD166` (8.55:1 on deep), selected gold `#FFD166` (ink 9.27:1). Gameplay surfaces/channels always pair colour with pattern/shape/icon/text.

**Typography:** Fredoka display (`AST-FONT-001`) and Nunito Sans body (`AST-FONT-002`), SIL OFL 1.1 (proof pending `OQ-007`), fallbacks Trebuchet MS/Verdana and Segoe UI/Arial. Scale at 1920x1080: Display XL 72/82, H1 52/62, H2 38/46, H3 30/38, Body Large 28/38, Body 24/34, Caption 20/28, Button 26/32, Number 32/38; 100/125/150% text scaling; 30-40% expansion allowance; no baked text except logo and allowed keycap glyphs.

**Layout:** 1920x1080 reference, CanvasScaler match 0.5, 8 px spacing base, safe margin 48 px; matrix 1280x720, 1600x900, 1920x1080, 2560x1440, 1920x1200 (16:10), 2560x1080 (21:9) at 100/125/150% text plus fake-long German 140%. **Components:** primary/secondary/icon buttons, toggle, slider, tabs, cards, panels/modals/toasts, charge meter, Spark badges, port rings, level nodes, badges/chips, tooltips, list items, spinner, scroll view, confirm dialog, focus ring — every state with real `ANM`/`SFX` IDs. **Scenes/prefabs:** Boot, MainMenu, DreamMap, Level, PersistenceOverlay; `PREFAB-*` list and addressables/folder plan in `screens-and-ui.md` section 10.

---

## 10. Art direction and asset pipeline

Full direction, mandatory 2.5D rules and generated inventory in `art-assets.md`; register in `data/asset-register.csv`; prompts in `asset-engine.md`.

**Five adjectives:** **Warm · Tactile · Whimsical · Storybook · Bouncy.** Six word-pictures: workshop cutaway with coil-spring arches and a great bell; Pogo as a soft vinyl toy lit from top-left; floating cloud islands joined by a living bridge tree; a deep lantern archive with brass heart-spring ribs; the colossal heart-shaped Spring Engine opening above dawn clouds; a clean side-view puzzle stage with patterned elastic pads, relay buds and a dotted gold arc.

**Shape/material language:** circles/capsules for living things and springs; rounded rectangles for platforms/UI; five-petal blossoms for goals; triangle/star/circle for channels; heart-spring for Odo/Engine; honey wood, warm brass, cream paper, moss/leaves, glossy Pogo enamel, glass ports, violet jelly, cloud puff, honey amber. Pogo 0.56 m, Pip 0.42 m, Sprig 0.34 m, Odo 3.6 m, Fen 1.1 m; PPU 100; 1920x1080 reference. Camera: orthographic side view, full 22.0×12.4 m room, no rotation/free camera; parallax far 0.15, mid 0.35, near 0.70, foreground 1.15 (`ASM`).

**World progression:** Ch1 cozy brass/teal workshop → RST-001 warms lamps/bell/rails; Ch2 sky-blue/leaf/limestone islands → RST-002 Cloud Nest, RST-003 Bridge Tree, RST-004 island clockwork; Ch3 deep teal-violet lantern archive → RST-005 Odo's heart/relaxed siphons, RST-006 archive door/lantern rows; Ch4 pre-dawn rose/lavender engine terrace → RST-007 Fen's loft, RST-008 Greatest Launch/dawn.

**Mandatory 2.5D look (summary; exact tokens in `art-assets.md` section 3):** top-left 45° fixed key light; 4 px `#1E3330` outer outline + 2 px inner contour; 2-4 layers shadow/body/highlight; 2-3 stop gradients; soft drop shadow +6/+8 px, 14 px blur, 38% `#102522` at ELEV-0 (scaled for ELEV-1..3); bevels 4-12 px per component; 3/4 top-face cues; material grain; four depth plates (far/mid/near/foreground) per chapter; buttons travel exactly their bevel height; every prompt repeats the style anchor. No gore, horror, scary eyes, weapons, gambling, purchase/casino imagery, existing IP, baked text or flat unshaded final shapes.

**Asset inventory:** **121 base `AST-*` assets → 225 visual state/variant outputs** (3 brand, 16 background layers, 5 maps, 8 restoration overlays, 5 characters + 5 portraits, 22 gameplay objects → 54 outputs, 15 VFX bases → 21 outputs, 42 UI bases → 111 outputs), **2 source-only fonts**, **11 store assets**. Import: UI PPU 100 Bilinear BC7/High Quality max 2048 mipmaps off; gameplay same; backgrounds max 2048 source 2560x1440 mipmaps on; VFX max 1024; at most four 2048 UI atlases with 4 px padding; texture memory budgets in `technical-plan.md` section 5. Naming, atlas, compression, source-file and placeholder policies in `art-assets.md` section 6. Prototype placeholders `TEMP-ASSET-001..010` live only in `test-notes.md` and must be zero in release; final pack has none.

---

## 11. Animation and audio

Full registers in `animation-audio.md`; prompts in `asset-engine.md`.

**Animations: 185 total** — 35 character (Pogo 11, Pip 6, Sprig 5, Odo 6, Fen 6; 185 count includes 33 gameplay, 59 UI/buttons [22 button states, 37 screen/overlay/control], 25 VFX, 16 ambient, 8 world, 6 tutorial, 3 camera). Every row has target, trigger, description, duration, easing, loop flag, layers, interrupt rule, reduced-motion alternative, sound ID, haptic, priority, exact frame size/count/grid and usage. Covered categories: screens/transitions; menu/UI; full button state sets (idle/hover/focus/press/release/disabled/locked/success/error; primary 8 px travel, secondary/icon 6 px, ≤2 px overshoot); map path/node/avatar/chapter; all gameplay objects; all five characters; VFX and six colour-combo steps; Solved and Recoil sequences; tutorial hand/arrow/nudge/skip; reward moments; all 16 ambient layer loops. 2.5D rules: light never flips; squash caps 22% charge / 14% bounce / UI 4%; shadows follow light; ambient pauses under overlays.

**Reduced motion:** removes screen shake, zoom/push, hit-stop, slow motion, parallax drift, ambient particles, card/button travel, overshoot, confetti, bloom sweeps, auto-scroll and twirls; replaces with instant swap or ≤100 ms cross-fade plus static outline/icon/text/sound. **Photosensitivity:** no full-screen white flash, at most 2 luminance pulses per element-local event, under 3 flashes/s, steps 5/6 never overlap. **Sound-off:** every critical cue has visual/text/icon substitute; full game completable muted.

**SFX: 74 bases → 124 variant outputs** across UI (`SFX-UI-001..016`), gameplay/mechanisms (`SFX-GP-001..030`), characters (`SFX-CHAR-001..016`), restorations (`SFX-WORLD-001..008`), win/finale (`SFX-WIN-001..004`), with 2-3 variants on repeated actions, ±2-4% pitch, mix group, priority and sound-off substitute. **Music: 12 cues → 19 stems** (`MUS-001..012`): menu, map, four chapter themes with lift/melody layers, Journal, Finale with launch layer, Ending, Credits, milestone stinger, splash sting; 60-88 BPM; adaptive stems bar-aligned; `MUS-012` splash, `MUS-001` menu, chapter cues `MUS-003..006`, Finale `MUS-008`, Ending `MUS-009`, Credits `MUS-010`. **Mix:** Master 0 dB, Music −6 dB, SFX −3 dB, UI −8 dB, Characters −7 dB; target −16 LUFS integrated, peaks below −1 dBTP (`ASM`); ducking under overlays; max 24 one-shot voices; 48 kHz audio specs. **Haptics `HAP-001..003`:** light, medium, strong pulses; gamepad only; default OFF; never sole feedback. No voice acting/lyrics.

---

## 12. Technical architecture and save system

Full plan in `technical-plan.md`; implementation slices in `implementation-plan.md`.

**Baseline:** Unity 6 LTS (6000.0.x, exact patch pinned at bootstrap `OQ-005`); URP 2D Renderer; IL2CPP Windows x64; Windows 10 22H2 / 11; Input System pinned; TextMeshPro dynamic SDF; Unity Test Framework; project-owned keyed CSV string table (`en.csv`); Git + Git LFS; Steam distribution without Steamworks API features at launch. `SpringCore2D` pure C# domain (no UnityEngine); application → infrastructure → presentation; ScriptableObject `LevelDefinition` ↔ `spring-level/1` JSON; additive scenes Boot/MainMenu/DreamMap/Level/PersistenceOverlay; Addressables per chapter.

**Systems `SYS-001..020`:** 001 Boot/AppFlow; 002 InputIntentRouter; 003 LevelContentLoader & Validator; 004 SpringCore2D; 005 EnergyTransfer & Ports; 006 PocketSpring & Sockets; 007 RelayChannel, Bodies & Cradles; 008 SiphonSuppression; 009 Goal & Spark Evaluator; 010 AttemptStateMachine & Reset/Recoil; 011 HintService; 012 StoryBeat & Restoration Director; 013 Progression & Journal Service; 014 SaveService; 015 Settings & Accessibility Service; 016 UI ScreenStack & Presentation Binding; 017 AudioHapticsManager; 018 Camera/Rendering/2.5D VFX; 019 Localization StringTable; 020 Build/ContentValidation Tools & DebugStrip. Each row in `technical-plan.md` section 2 has responsibilities, interface/events, failure/offline behaviour and test hooks.

**Save `save_v1.json`:** schemaVersion, SHA-256 checksum, savedAt, settings (volumes, display, aim sensitivity, text scale, reduced motion, extended preview, high contrast, colourblind patterns, haptics, tutorial complete), progress (chapter unlocked, per-level completed/bestSparks/bestLaunches/bestResets/completedAt, unlockedCharacters, journalPagesRead, seenStoryBeats, seenRestorations, dreamkeeperRevealed, finaleSeen), tutorialFlags, attemptSnapshot (READY only: levelId + levelHash, Pogo perch/posQ, counters, ports, relays/channels, sockets, bodies, cradles, siphons, gates, bridges, pads). Atomic write temp→replace, backup copy, checksum validation, corruption recovery, vN→vN+1 migration chain, future-version read-only recovery, no PII, no network, max 128 KB. Save triggers: completion, restorations, first-seen beats, settings (250 ms debounce), pause/quit, every READY snapshot.

**Determinism:** `SpringCore2D` fixed 120 Hz Q32.32; 100-run replay on two hardware classes and 30/144 FPS caps (`TC-GP-021`); Unity Rigidbody never decides outcomes. **Performance budgets (`ASM`):** 60 FPS target / never below 30 low-end; draw calls ≤180 low / ≤160 target / ≤140 high; memory ≤1.5 GB low / ≤2.5 GB target / ≤4 GB high; texture ≤350/750 MB; audio ≤160/220 MB; build ≤2.5 GB; cold start ≤8/5/4 s; level load ≤1.2/0.9/0.8 s; Retry ≤0.8/0.6/0.5 s; gameplay GC ≤1 KB/frame; particle cap 220; 30-min soak memory growth ≤2%. **Platform:** Windows x64 only; 16:9/16:10/21:9; min 1280x720; keyboard+mouse/keyboard-only/XInput gamepad; focus loss pauses/mutes; hot-plug; local save path under user profile; no admin. **Build/CI:** SemVer + build number, Dev/Release/Store profiles, reproducible batchmode steps, artifact SHA-256, CI runs Python validators now and planned Unity tests/build/scan; rollback via previous depot branch. **Debug:** `Game.DebugTools` asmdef excluded from release with F1/F2 cheats and state dumps; `StripDebugCheck` release scan pending (`TC-REL-002`). No networking/multiplayer designed.

---

## 13. Accessibility and localization

Full measurable rules in `accessibility-localization.md`.

- **Contrast:** normal text ≥4.5:1; large/essential ≥3:1; audited pairs in section 9 and `accessibility-localization.md` §1.1; raw coral on cream is never sole icon/border; double focus ring deep teal `#0E3B3D` + gold `#FFD166` gives ≥3:1 on light and dark surfaces.
- **Colourblind:** patterns plus shapes/icons/labels for all surfaces, channels (A triangle/B star/C circle), ports, siphon lock, gates, cradles; protanopia/deuteranopia/tritanopia tested (`TC-GP-022`, `TC-A11Y-001`).
- **Sound-off:** full game completable muted; every critical cue has visible/text/icon substitute (`TC-A11Y-003`).
- **Reduced motion:** removes all translational/parallax/particle/shake/slow-mo/flash-like motion; static replacements preserve state (`TC-A11Y-004`).
- **Text & reading:** 100/125/150% text scale without clipping; Narrator role/name/state and HUD announcements; focus order logical; 48×48 px minimum pointer targets; one-hand/mobile reach N/A — Windows PC only (`TC-A11Y-002/005`).
- **Photosensitivity:** ≤3 flashes/s, no full-screen white flash, ≤2 element-local pulses per event; frame-by-frame review (`TC-A11Y-006`).
- **Haptics:** independent toggle, default OFF, never sole feedback (`TC-A11Y-007`).
- **Other comfort:** Extended Arc Preview option for all players, no Spark penalty; fine-aim 0.5°; pause/exit safe; controls documented; remapping UI N/A at launch.
- **Localization:** launch **English** only (`ASM-004`); every visible string keyed (`ui.*`, `level.*`, `tutorial.*`, `hint.*`, `story.stb_*`, `char.*`, `restoration.*`, `journal.*`, `settings.*`, `credits.*`, `licence.*`); fonts Fredoka + Nunito Sans OFL 1.1 with Latin Extended + fallback Segoe UI/Arial; 30-40% expansion tolerance tested with 140% fake-long locale; RTL N/A at launch (direction-agnostic containers); no text baked in art except logo and `AST-UI-017` allowed keycaps; key extraction → pseudo-localization → in-context QA workflow (`TC-LOC-001/002`).

---

## 14. Analytics, privacy and consent

**Analytics module: NOT APPLICABLE — no telemetry, analytics, accounts or personal data collection at launch** (`DEC-011`, `REQ-024`). No analytics SDK, no network calls from the game, no consent gate/consent management screen. All screens show `Analytics: N/A — no telemetry event exists`.

**Privacy:** local-only `save_v1.json` (progress/settings) and optional local sanitized logs (no PII); nothing leaves the device; Steam platform purchase/play processing is Valve's under Steam privacy policy; data inventory and privacy notice outline live in `release-legal.md` section 5. Logs contain no personal data; save deletion via Settings → Reset Save (two-step confirm) or deleting local file. Regional readiness (GDPR/CCPA/COPPA) to be reviewed by legal; record `POL-010` and `OQ-012`. Test `TC-ETH-002` verifies zero network calls and no PII in save/logs.

---

## 15. Monetization, retention and AI/procedural systems

- **Monetization and live ops: NOT APPLICABLE** — premium one-time purchase; no ads, rewarded ads, IAP, purchases, loot boxes, paid randomness, subscriptions, battle pass, events or live ops (`DEC-011`). No ad/IAP SDK or interface exists. All content and hints included. `TC-ETH-001` scans for absent purchase/ad surfaces.
- **Retention: NOT APPLICABLE** — finite single-player story; no daily loop, streaks, energy, timers, offline earnings, notifications or events (`DEC-016`). Clean stopping points and visible restorations live in mechanics/UI; missing days costs nothing.
- **AI and procedural systems: NOT APPLICABLE** — all 16 levels handcrafted; no runtime AI, opponents, procedural generation or adaptive difficulty. Canonical replay/hint generation are deterministic authoring/QA tools documented in `levels.md`, `simulation.md`, `technical-plan.md`.

---

## 16. Asset prompt pack (asset engine)

`asset-engine.md` is the final mandatory deliverable for every preset and covers every generated/captured output one by one.

| Metric | Count |
|---|---|
| Total generated/captured outputs | **564** (225 visual + 185 animation + 124 SFX variants + 19 music stems + 11 store) |
| Source-only assets (fonts) | 2 (`AST-FONT-001/002`, no prompts) |
| Prompt rows including source-only fonts | **566** |
| Missing assets | **0** |
| Prompt check failures | **0** |
| Coverage result | **PASS — zero missing prompts** |

Batches: Batch 1 visual `AST-*` outputs; Batch 2 animation sheets `ANM-*`; Batch 3 SFX variants; Batch 4 music cues/stems; Batch 5 store assets (6 generative + 5 real-build screenshot capture briefs `STORE-006..010` that prohibit fabricated gameplay); Batch 6 source-only fonts. Every row has ID, name, target spec, used-in, state/variant, standalone prompt/brief, negative prompt and concrete acceptance check. Visual prompts repeat the 2.5D style anchor (top-left 45° light, 4 px `#1E3330` outline, layered depth, gradient, soft shadow, palette, composition, size, format, negatives); animation prompts include frame grid/count/timing/loop; audio prompts include timbre, duration, pitch, variants, loudness/mix/avoid; music prompts include BPM/key/length/loop/stems. No TEMP-ASSET rows; no prompt asks for misleading content, existing IP, watermarks, gambling imagery or baked UI text.

---

## 17. QA, test coverage and playtesting

Full cases and protocol in `test-notes.md`.

- **Test cases: 82** — P0 33, P1 43, P2 6; automated 38, manual 37, both 7; 70 named test areas covering UI 6, input 5, gameplay 23, levels 5, narrative 5, save 5, accessibility 7, localization 2, audio 3, animation 3, art 2, performance 3, platform 3, ethics/data 2, asset prompts 1, release 2, QA 1, playtests 2 and progression 2. Each has ID, requirement IDs (auto-derived), entities, area, preconditions, concrete steps, expected result, type, priority and platforms.
- **Design-time automated checks (active in repo/CI):** `tools/verify_level_solutions.py` (16/16 canonical event plans PASS), `tools/validate_package.py` (files, registers, IDs, screen specs, levels, narrative, rewards, ethics, art/prompt coverage, traceability), generator idempotence.
- **Build-dependent tests (HOLD):** all Unity/Windows/input/audio/animation/accessibility/performance/playtest cases remain `HOLD — verification pending`; no runtime PASS is claimed.
- **Gate 4 prototype:** Unity greybox of `LVL-01-01`, `01-02`, `01-04` with `SpringCore2D`, charge meter, preview, Recoil/Retry, free hint, Spark stub, keyboard+mouse+gamepad; 5 target players, 15-20 min moderated session; pass thresholds: ≥4/5 understand goal unaided; ≥4/5 want to play more; median enjoyment ≥4/5; median fairness ≥4/5; zero crashes/P0; plus relay-chain explanation and L04 completion. **Outcome: `HOLD — awaiting prototype test results` (`OQ-002`); no PASS.**
- **Playtest rounds:** Round 1 greybox prototype (5 players, Gate 4); Round 2 vertical slice Chapter 1 + L05-L07 with 5-8 participants including ≥2 accessibility/low-skill testers; two rounds for Standard. Notes stored without personal data; consent/guardian consent; any failed threshold gets design fix + retest with ≥3 testers.
- **Device/layout matrix:** low-end Iris Xe/8 GB, target GTX 1650/1660/16 GB, high RTX 3060/16 GB; Windows 10 22H2/11; 6 resolutions/aspects × 100/125/150% text + fake-long 140%.
- **Smoke list (13 P0):** `TC-UI-001`, `TC-UI-002`, `TC-INP-001`, `TC-INP-002`, `TC-GP-001`, `TC-GP-003`, `TC-GP-005`, `TC-GP-009`, `TC-GP-012`, `TC-GP-014`, `TC-GP-021`, `TC-A11Y-002`, `TC-ETH-001`.
- **Simulators:** N/A — no economy or ads; no run count claimed.

---

## 18. Implementation plan summary

Full plan in `implementation-plan.md`; no Unity implementation exists yet.

- **Slices `S0-S9`:** S0 bootstrap (2-3 days); S1 deterministic core (1.5 wk); S2 first playable loop `LVL-01-01/02` (1.5 wk); S3 prototype complete + Gate 4 `LVL-01-04` (1.5-2 wk); S4 vertical slice final-look Ch1 + L05-L07, save/migration, 17 screens, a11y, audio batches, Round 2 (4-5 wk); S5 content wave 1 `LVL-02-04..03-04` + Ch2-3 art/audio/beats/restorations (6 wk); S6 feature complete `LVL-04-01..04`, finale, Dreamkeeper, full assets/store (4 wk); S7 beta hardening/full tests/100-run/soak/accessibility/playtests (4 wk); S8 RC/store/legal/rating/policy (3 wk); S9 launch + 90-day care. Total ~31 working weeks + buffer within 9-12 months (`ASM`).
- **First two-week sprint:** Days 1-10 from Unity/LFS/asmdef bootstrap and fixed-point math → core swept collisions → charge/launch/InputIntentRouter → five surfaces → 100-run hash harness → review/profile → ports/transfer/gates + LevelImporter → greybox LevelView + preview/meter + Pause stub → Recoil/Spark stub + smoke/demo. Exit: L01/L02 playable greybox on target PC, EditMode tests green, early determinism green, no P0.
- **Engineering backlog:** all `SYS-001..020` mapped to slices and acceptance tests in `implementation-plan.md` section 6.
- **Content/asset loop:** greybox new mechanic → author `LevelDefinition`/JSON → validator + canonical replay + Unity replay → human play check → prompt-batch asset/audio production and in-camera review → story/restoration integration → smoke + regression → freeze. Rate 1.5 finished levels/designer-week (`ASM`).
- **Stop conditions:** S1 determinism failure after two fix attempts → stop/reassess; S3 Gate 4 fail → design fix + retest (no content scale without evidence; two failed rounds → REVISE/CANCEL); S4 Round 2/a11y fail → fix before scale; S7 open P0/P1/determinism/perf/a11y → block RC; S8 missing legal/rating/store/debug-strip proof → HOLD.
- **Immediate next actions:** user/product owner confirm `OQ-001` and `OQ-006`/approve M0; technical lead start M0.5 2-day clickable/paper spike then S0/S1; designer run M0.5 and prepare L01/02/04 import + recruit 5 testers; art/audio store font licences and start style tiles/characters/pads/ports; producer/legal start trademark, privacy/EULA, rating and policy verification; QA set up evidence folder, device matrix and tester roster.

---

## 19. Release, legal and production

Full checklist in `release-legal.md`; policy register `POL-001..012`.

- **Policy:** 12 rows with official source URLs, checked 2026-12-24, owners, next review 2027-03-24; Steam store assets/trailer/build/refund/privacy/input/AI survey, ESRB E10+/PEGI 7 targets, Windows lifecycle, GDPR/CCPA notice, OFL fonts. No policy source fetched live with authenticated Steamworks session; re-verify before build/submission.
- **MVP:** complete 16-level game, all mechanics, story, 8 restorations, 5 Journal pages, 48 Sparks, Dreamkeeper, 17 screens, accessibility, assets/audio, Windows build, tests/playtests, ethics/legal sign-off. **Cut list:** voice acting, 3D cutscenes, cloud/achievements/trading cards/leaderboards/Deck Verified/remapping UI/extra launch languages/demo/mobile/console/web, DLC/season pass/daily/endless/editor/procedural/multiplayer, extra polish.
- **Roles:** product owner/producer; design lead/designer; Unity engineer/technical lead; 2D/UI artist-animator; audio designer (part-time/contract); QA lead; accessibility reviewer; legal/privacy/compliance reviewer. RACI and sign-off authority in `release-legal.md` §2.4.
- **Milestones:** M0 design baseline sign-off → M0.5 2-day paper/clickable spike → M1 greybox prototype/Gate 4 → M2 vertical slice/Round 2 → M3 content production → M4 beta/playtests → M5 RC & store submission → M6 launch → M7 90-day care. Durations/owners/exit criteria in `release-legal.md` §2.5.
- **Budget assumptions (`ASM`):** team 45-60 person-months at $6k-$10k → $270k-$600k; art/audio tools/outsourcing $8k-$25k; fonts $0; Unity $0-$4.5k; QA devices $3k-$6k; legal/rating $2k-$8k; Steam fee ~$100 verify; soft-launch/marketing $5k-$20k; contingency 15-20%; total envelope ~$300k-$660k, verify with vendors and user (`OQ-006`). No revenue/retention promise.
- **Store:** Steam checklist; assets `STORE-001..011` + logo/icon; honest short/long description, bullets, What's New template, keywords/category, differentiation, trademark summary, English metadata; 20 s preview storyboard (Pogo compress/launch → relay chain → Pip dream launch → Sprig bridge/membrane → Odo/engine finale → logo); 5 real-build screenshot capture briefs. No fake awards/metrics/guaranteed claims.
- **Soft launch:** private/closed playtest 2-4 weeks or ≥20 survey responses (`ASM`), opt-in survey + platform aggregates only (no in-game telemetry); gates Proceed/Tune/Fix/Stop with thresholds (tutorial ≥85%, enjoyment/fairness ≥4/5, recommend ≥80%, crash-free ≥99.5%, zero P0/P1).
- **90 days:** weeks 1-2 monitor/hotfix P0/P1; 3-4 tune from evidence; 5-8 optional Update 1 comfort/accessibility/localization; 9-12 optional Update 2 + retrospective; every update is an immutable build with prior depot rollback; no seasonal events, fake urgency or paid progress.
- **Legal/privacy:** 55-row ethics audit all PASS design stage, 0 FIX; premium no ads/IAP; target E10+/PEGI 7 pending; data inventory (local save, optional local logs, Steam platform data; no telemetry/accounts/location/contacts/mic/camera/photos); privacy notice outline; consent N/A; 12-entry licence register `LIC-001..LIC-012` (fonts OFL proof pending, Unity, Git LFS, Python, art/SFX/music/UI/store project-owned/commissioned/AI-disclosed proof pending, GitHub Actions, Steam distribution, OS fallback fonts); trademark/similarity check `OQ-003` pending; EULA/support/security/incident process outlined.
- **Gate 6:** `HOLD — verification pending` with nine required verification areas in `release-legal.md` section 6 (Unity/determinism, levels replay, assets/licences, tests/perf/Windows, playtests, accessibility, ethics re-audit, legal/rating/store, RC build/debug strip/rollback).

---

## 20. Ethics audit summary

Full table in `ethics-audit.md`; hard rules and `EQ-01..EQ-21` owned by `references/ethics.md`.

- **55 audit rows (`ETH-001..ETH-055`), all PASS at design stage, 0 open FIX**; covers every active mechanic, every one of the 17 screens, story/cast/restorations/ending, rewards/VFX/audio accessibility, Settings/buttons, art age-appropriateness and the premium product model.
- **Absent systems verified absent:** no paid randomness/loot/gacha (`EQ-01`), no gambling look-alike (`EQ-02`), no fake urgency (`EQ-03`), no pay-to-win (`EQ-04`), no paywall (`EQ-05`), no guilt copy (`EQ-06`), no streaks/time-away loss (`EQ-07`), clear stops (`EQ-08`), truthful near-miss/stat feedback (`EQ-09`), no purchase prompts (`EQ-10`), no ads (`EQ-11/12`), kind Recoil (`EQ-13`), no rewarded continue (`EQ-14`), free hints (`EQ-15`), needs satisfaction (`EQ-16`), no notifications (`EQ-17`), child-safe (`EQ-18`), accessibility complete (`EQ-19`), no consent needed because no data (`EQ-20`), Thank You Test answered by design (`EQ-21`).
- **Thank You Test statement:** players leave with a fair personal "aha", a warm story about small pushes helping others reach their dreams, optional mastery they chose, and a clean stop with no ads, purchase prompts, loot boxes or guilt. Final confirmation requires real playtest evidence (`TC-PT-001`, `OQ-002`); runtime re-audit on release candidate is mandatory.
- **Sign-off:** design-stage review recorded; product owner/legal/QA final sign-off pending real build and legal review. No mechanic/reward/copy violates the hard rules; no open FIX exists.

---

## 21. Registers snapshot

**Live registers:** [`requirements.md`](registers/requirements.md) (36), [`assumptions.md`](registers/assumptions.md) (24), [`decision-log.md`](registers/decision-log.md) (20), [`open-questions.md`](registers/open-questions.md) (12), [`risk-register.md`](registers/risk-register.md) (17), [`policy-register.md`](registers/policy-register.md) (12), [`traceability.csv`](registers/traceability.csv) (120 links), [`id-registry.md`](registers/id-registry.md) (generated from every ID in the package).

### 21.1 Requirements by priority

| Priority | Count | Requirement IDs |
|---|---|---|
| P0 | 19 | `REQ-001`, `003`, `004`, `005`, `006`, `007`, `008`, `009`, `010`, `011`, `012`, `016`, `018`, `019`, `021`, `023`, `024`, `030`, `034` |
| P1 | 17 | `REQ-002`, `013`, `014`, `015`, `017`, `020`, `022`, `025`, `026`, `027`, `028`, `029`, `031`, `032`, `033`, `035`, `036` |
| P2/P3 | 0 | None |
| **Total** | **36** | Every requirement has acceptance criterion, verification method and test links |

### 21.2 Assumptions `ASM-001..ASM-024`

| ID | Assumption (short) | Status |
|---|---|---|
| `ASM-001` | Standard preset default | Open |
| `ASM-002` | Windows PC via Steam, x64 | Open |
| `ASM-003` | Premium one-time, no ads/IAP/telemetry/live ops | Open |
| `ASM-004` | English-only launch, key-based architecture | Open |
| `ASM-005` | 10+ audience; ESRB E10+/PEGI 7 pending | Open |
| `ASM-006` | Keyboard+mouse and XInput gamepad; no touch | Open |
| `ASM-007` | 16 levels, 8 samples, 8 restorations, 5 cast, 24 beats, 5 pages, 48 Sparks | Open |
| `ASM-008` | Physics: 120 Hz, g=16, r=0.28, 55 CU/s, v=5+0.13CU, cap 22, bounds | Open |
| `ASM-009` | Surface profiles e/boost (moss .95, cloud 1.0+2, amber 0, gel 1.08+1.5, membrane 1.05+6) | Open |
| `ASM-010` | Relay 0.38 m/1.5 m/s; body launch 9-13.5; socket 0.60 m/9.5-14.5; kits 0-2 | Open |
| `ASM-011` | Transfer 1-100 CU 1:1 at contact perch, 350 ms latch | Open |
| `ASM-012` | Siphon blocks charge gain only; relay off; no damage | Open |
| `ASM-013` | Sparks rules; no launch limit/timer/fail screen | Open |
| `ASM-014` | Session 20-35 min; level 2-12 min; run 2.5-4 h | Open |
| `ASM-015` | Team 5-7 people, 9-12 months | Open |
| `ASM-016` | 2.5D = pre-rendered sprites, 4 layers, top-left light, no 3D meshes | Open |
| `ASM-017` | Original/commissioned/AI-assisted assets with licence/disclosure | Open |
| `ASM-018` | Performance budgets (60/30 FPS, 1.5 GB low, 2.5 GB build, 8 s start, 1.2 s load, 0.8 s retry, soak) | Open |
| `ASM-019` | Fredoka + Nunito Sans OFL 1.1, proof stored | Open |
| `ASM-020` | No voice acting; wordless tones + captions | Open |
| `ASM-021` | No achievements/cloud/demo at launch | Open |
| `ASM-022` | Store/rating/privacy values pending official review | Open |
| `ASM-023` | Public GitHub repo under WaterWheelSite; no build published this session | **Confirmed** |
| `ASM-024` | Extended Arc Preview option for all; standard preview ends at first impact | Open |

### 21.3 Decisions `DEC-001..DEC-020`

| ID | Decision (short) |
|---|---|
| `DEC-001` | Standard preset; Checkpoints 1-3 in one-go mode |
| `DEC-002` | Separate public repo `WaterWheelSite/springboard-challenge`; package in `.docs/gameplan/`; preserve Laser Escape root |
| `DEC-003` | 2.5D = pre-rendered 2.5D sprites on 2D plane, 4 layers, no runtime 3D meshes |
| `DEC-004` | Custom fixed-point `SpringCore2D` at 120 Hz; no Unity Rigidbody outcomes |
| `DEC-005` | Input model: aim, hold-charge/release, cancel, transfer, place/retrieve, hint, reset hold, pause |
| `DEC-006` | Transfer 1:1 1-100 CU at contact perch, 350 ms latch; Dream Launches safe/scripted |
| `DEC-007` | Surface profiles (moss .95, cloud 1.0 +2, amber anchor, gel 1.08 +1.5, membrane 1.05 +6) |
| `DEC-008` | Relay A/B/C one-shot, 0.38 m, 1.5 m/s; bodies launch from rest; matching cradle locks flying body |
| `DEC-009` | Pocket Springs: kits 0-2, near-perch place/retrieve, fixed vectors, socket bounce not a player launch |
| `DEC-010` | Siphon blocks charge inside radius only; no damage/timer/CU loss; relay off |
| `DEC-011` | Premium one-time purchase; no ads/IAP/telemetry/notifications/live ops |
| `DEC-012` | Scope 4×4=16 levels, 8 samples, 8 restorations, 5 cast, 24 beats, 5 pages, 48 Sparks |
| `DEC-013` | Sparks 1/2/3 rules; no timer/fail screen; free hints; auto-assist after 3 Resets; Recoil Retry primary |
| `DEC-014` | Reuse portfolio Python generators/validators via CONFIGURE/EXTEND; runtime NEW |
| `DEC-015` | Save atomic with backup/checksum/migration; READY snapshots only; no mid-flight save |
| `DEC-016` | Progression-only; no currency/shop/upgrades/simulator; 48 Sparks, 5 pages, 8 restorations, Dreamkeeper |
| `DEC-017` | Exactly 8 full samples: L01-01..04, L02-01, L02-03, L03-02, L04-04 |
| `DEC-018` | Structured specs (`tools/spec_*.py`) + builders regenerate docs deterministically |
| `DEC-019` | Dream Membrane +6.0 boost; L08/L16 use it as intended high-shelf route; values ASM |
| `DEC-020` | Calm "Recoil card" naming/copy; Retry primary; no fail/red/buzzer/ad/purchase |

### 21.4 Open questions `OQ-001..OQ-012`

| ID | Question (short) | Owner / needed by |
|---|---|---|
| `OQ-001` | Confirm core assumptions (preset, Windows/Steam, premium, English, 10+, inputs) | User/product owner; before Gate 4 |
| `OQ-002` | What is the real Gate 4 prototype playtest result? | Design lead + QA; M1 |
| `OQ-003` | Is the title/Pogo/Bounceria clear for trademark/similarity? | Producer/legal; before vertical slice |
| `OQ-004` | What official ESRB/PEGI rating/descriptors apply? | Producer/compliance; before store submission |
| `OQ-005` | Which exact Unity 6 LTS patch/URP/Input System versions are pinned? | Technical lead; M1 start |
| `OQ-006` | What are the confirmed team size, budget and launch window? | User/producer; design review |
| `OQ-007` | Are Fredoka/Nunito Sans OFL proofs stored and attributions included? | Art director/legal; before vertical slice |
| `OQ-008` | Does the target input backend support gamepad rumble used by `HAP-001..003`? | Technical lead; M1 prototype |
| `OQ-009` | Should Steam Deck/Proton compatibility be a launch requirement? | Producer; before beta |
| `OQ-010` | Which post-English languages should be considered? | Producer; post-launch |
| `OQ-011` | Should Steam Cloud/achievements/trading cards be added after launch? | Producer/technical lead; post-launch |
| `OQ-012` | What Narrator scope is required, and who signs privacy notice/EULA? | Accessibility lead/legal; before beta |

### 21.5 Risks `RSK-001..RSK-017`

| ID | Risk (short) | Likelihood / impact | Owner |
|---|---|---|---|
| `RSK-001` | Hold-charge/release and gamepad/keyboard aim feel imprecise | Medium / High | Design lead |
| `RSK-002` | Rule overload (relays, siphons, ports, sockets, membranes) | Medium / High | Game designer |
| `RSK-003` | Canonical event plans may fail real ballistic geometry | High / High | Level designer + tech lead |
| `RSK-004` | Fixed-point Q32.32/collision implementation complexity | Medium / High | Technical lead |
| `RSK-005` | 2.5D art/animation scope exceeds small team | High / High | Art director |
| `RSK-006` | Asset inconsistency or licence/AI-disclosure gaps | Medium / Medium | Art director/legal |
| `RSK-007` | Save corruption/data loss | Low / High | Technical lead |
| `RSK-008` | Accessibility failure (keyboard/sound-off/motion/colourblind/flash) | Medium / High | Accessibility lead |
| `RSK-009` | Overall scope/timeline slippage | High / High | Producer |
| `RSK-010` | Unity/package baseline changes break build | Medium / Medium | Technical lead |
| `RSK-011` | Store policy/rating/privacy/IP clearance issues | Medium / High | Producer/legal |
| `RSK-012` | Low-end integrated GPU misses FPS/memory budgets | Medium / Medium | Technical lead |
| `RSK-013` | Audio stem/SFX scope slips or misses loudness/loops | Medium / Medium | Audio lead |
| `RSK-014` | QA/replay harness not ready; under-recruited playtests | Medium / High | QA lead |
| `RSK-015` | Premium game discoverability/store misrepresentation | Medium / Medium | Producer |
| `RSK-016` | Siphon charge suppression feels like a bug | Medium / Medium | Game designer |
| `RSK-017` | Story/theme feels preachy or slows puzzle flow | Low / Medium | Narrative designer |

### 21.6 Policies `POL-001..POL-012`

Steam store assets `POL-001`; screenshots/trailer `POL-002`; builds/depots `POL-003`; pricing/refunds `POL-004`; ESRB/IARC `POL-005`; PEGI `POL-006`; Valve privacy notice `POL-007`; Windows lifecycle `POL-008`; Steam Input `POL-009`; GDPR/CCPA notice `POL-010`; OFL fonts `POL-011`; Steam AI content survey `POL-012`. All source URLs, checked date 2026-12-24, conservative values, owners and next review 2027-03-24 are in [`registers/policy-register.md`](registers/policy-register.md); re-verify in Steamworks before submission.

### 21.7 Reuse audit summary (`reuse-register.csv`, 21 rows)

- **CONFIGURE:** `CMP-014` asset/prompt generators; `CMP-017` CI workflow pattern.
- **EXTEND:** `CMP-005` canonical player/hint provider; `CMP-015` package validator; `CMP-016` level replay verifier.
- **NEW:** `CMP-001..004`, `CMP-006..013`, `CMP-018..020` runtime/tooling components and `ART-001` asset library; each NEW row states reuse failure (no Unity source/assets exist in workspace).
- **Evidence:** workspace inspection found only docs/Python tools, no Unity runtime, art, audio, prefab, font binary or plugin; no runtime component exists to reuse.

### 21.8 Register quick counts

| Register | Count | Owner file |
|---|---|---|
| Requirements | 36 (19 P0, 17 P1) | `registers/requirements.md` |
| Assumptions | 24 (23 Open, 1 Confirmed) | `registers/assumptions.md` |
| Decisions | 20 | `registers/decision-log.md` |
| Open questions | 12 | `registers/open-questions.md` |
| Risks | 17 | `registers/risk-register.md` |
| Policies | 12 | `registers/policy-register.md` |
| Traceability links | 120 (36 requirements → 82 tests) | `registers/traceability.csv` |
| Reuse rows | 21 (2 CONFIGURE, 3 EXTEND, 16 NEW) | `reuse-register.csv` |
| Asset prompt rows | 566 including 2 source-only fonts | `asset-engine.md` |
| ID registry | 1244+ IDs across 37 types (generated) | `registers/id-registry.md` |

---

## 22. Traceability summary and final self-check

### 22.1 Traceability

- **Full traceability CSV:** [`registers/traceability.csv`](registers/traceability.csv) — 120 rows, one per `(requirement, test)` pair, columns: entity_type, entity_id, requirement_id, design_id, system_id, component_id, asset_or_data_id, test_id, status, evidence.
- **Coverage:** every one of 36 requirements appears in traceability and has at least one linked test; every one of 82 tests is referenced by traceability; every listed test exists in `test-notes.md`; every requirement's acceptance criterion and verification method is stated; all links resolve against the ID registry.
- **Design IDs resolve:** MECH 11, CTRL 10, OBJ 18, SYS 20, CMP 20, PARAM 16, VAL-SIM 6, SCR 17, LVL 16, STB 24, CH 5, CHAP 4, RST 8, DM 22, ETH 55, EQ 21, UNLOCK 8, CNT 4, JRN 5, ANM 185, SFX 74 bases/124 outputs, MUS 12/19 stems, HAP 3, AST 121 bases/225 outputs + 2 fonts, STORE 11, LIC 12, TEMP-ASSET 10 (prototype tracker only, none in final pack).
- **Status:** all traceability rows `Specified - verification pending`; no test is marked `Tested` because no Unity build exists. Design-package checks active: `verify_level_solutions.py` PASS 16/16, `validate_package.py` PASS 0 errors, generator idempotence.

### 22.2 Complete file map / deliverable status

| File | Status | File | Status |
|---|---|---|---|
| `GAME-DESIGN.md` | Written (this file) | `PROGRESS.md` | Written |
| `profile.md` | Written | `module-activation.md` | Written |
| `reuse-register.csv` | Written (21 rows) | `mechanics.md` | Written |
| `reward-map.md` | Written (22 rows) | `ethics-audit.md` | Written (55 rows) |
| `test-notes.md` | Written (82 tests) | `screens-and-ui.md` | Written (17 screens) |
| `levels.md` | Written (16 levels, 8 samples) | `narrative.md` | Written (24 beats, 5 cast, 8 restorations) |
| `economy.md` | Written (no currency) | `simulation.md` | Written |
| `art-assets.md` | Written (121 bases, 225 outputs) | `animation-audio.md` | Written (185 ANM, 124 SFX outputs, 19 stems) |
| `technical-plan.md` | Written (20 systems) | `accessibility-localization.md` | Written |
| `release-legal.md` | Written | `implementation-plan.md` | Written (S0-S9) |
| `asset-engine.md` | Written (564 outputs + 2 fonts; 566 rows; 0 missing) | `deliverable-manifest.md` | Written |
| `registers/requirements.md` | Written (36) | `registers/id-registry.md` | Written (generated) |
| `registers/assumptions.md` | Written (24) | `registers/decision-log.md` | Written (20) |
| `registers/open-questions.md` | Written (12) | `registers/risk-register.md` | Written (17) |
| `registers/policy-register.md` | Written (12) | `registers/traceability.csv` | Written (120 links) |
| `data/levels/LVL-01-01..04-04.json` | Written (16) | `data/asset-register.csv` | Written (123 rows) |
| `tools/*.py` | Written (generators/verifiers) | `README.md`, `.gitignore`, CI | Written |
| `ai-procedural.md` | N/A — handcrafted levels; no runtime AI/procedural system | `monetization.md` | N/A — premium; no ads/IAP/live ops (`DEC-011`) |
| `retention.md` | N/A — finite story; no daily/streaks/notifications | `analytics-privacy.md` | N/A — no telemetry/accounts; privacy in `release-legal.md` §5 |

### 22.3 Final self-check

- [x] Output root is `C:\Work\Game-dev\springboard-challenge\.docs\gameplan\`; no overwrite of the Laser Escape root package; public repo created under `WaterWheelSite`.
- [x] Gates 1, 2, 3 and 5 pass at design level; Gate 4 honestly `HOLD — awaiting prototype test results`; Gate 6 honestly `HOLD — verification pending`; no fake PASS or sign-off.
- [x] Profile has falsifiable hypothesis, independent classification axes, needs profile, risks and smallest prototype.
- [x] Module Activation covers all 23 catalog modules + multiplayer N/A; counts 19 ACTIVE / 4 N/A / 0 BLOCKED; no empty files for N/A modules.
- [x] Reuse audit inspects actual workspace; no runtime component claimed; NEW/REBUILD reuse-failure explanations present.
- [x] Every active module has its file and acceptance checklist checked; mechanics each have need/principle/evidence/risk; 36 atomic requirements; 82 concrete tests; 120 traceability links; every ID resolves.
- [x] Every level has ID/tier/type/canonical solution/Spark thresholds; 16 JSON files valid; 8 full samples; canonical event replay PASS 16/16; Unity replay tracked HOLD.
- [x] Story has 24 skippable two-line beats <=72 chars, 5 cast with want/flaw/change, 4 mystery boxes, 8 restorations, one warm ending.
- [x] 6-step colour ladder and 22 reward rows complete; no payment/chance tie; reduced-motion/colour backups present; no back-to-back intensity 4-6.
- [x] 17 screens complete with all fields; 2.5D look applied; contrast measured; component states and prefab plan defined.
- [x] 121 base assets, 225 visual outputs, 185 animations, 124 SFX outputs, 19 music stems, 11 store assets, 2 source fonts registered; 566 prompt rows PASS 0 missing/0 failures; no TEMP-ASSET in final pack; store screenshots are capture briefs.
- [x] Ethics Audit covers EQ-01..EQ-21 with 55 PASS rows, 0 open FIX at design stage; Thank You Test stated; release re-audit pending.
- [x] Registers are current: 24 ASM, 20 DEC, 12 OQ, 17 RSK, 12 POL, 12 LIC, 8 UNLOCK, 4 CNT, 5 JRN; counts consistent across files.
- [x] No duplicated rule ownership: each rule/number states its owning file; references point to owners.
- [x] No unfinished placeholder markers exist in design files; `TEMP-ASSET` appears only in the prototype tracker; every skill file is linked in the file map.
- [x] Package validator passes with zero errors; generator idempotence holds; CI workflow runs both verifiers.
- [x] **Not done / HOLD (explicit):** Unity project, builds, runtime tests, geometry replay, 100-run determinism, performance/soak, accessibility runtime verification, playtests, production assets/audio, font/licence proofs, AI disclosure, official rating, trademark clearance, legal sign-off, store approval, release verification.

---

## 23. Gate status, handoff summary and exact next actions

**Checkpoint 1 / Gate 1 — Profile:** PASS at design level. Profile, classification, needs, hypothesis and module activation complete.

**Gate 2 — Reuse audit:** PASS at design level. 21 candidates, evidence from workspace, 2 CONFIGURE, 3 EXTEND, 16 NEW with reuse-failure explanations; no runtime reuse claimed.

**Checkpoint 2 / Gate 3 — Design & Gate 5 — Production plan/traceability:** PASS at design level. All active-module files complete; asset-engine coverage PASS; traceability 36 requirements / 82 tests / 120 links resolve; implementation plan S0-S9 and first sprint complete.

**Checkpoint 3 / Gate 4 — Prototype result:** `HOLD — awaiting prototype test results` (`OQ-002`). No build/playtest exists; protocol, thresholds, placeholder tracker and 3-level scope ready. No PASS claimed.

**Gate 6 — Release readiness:** `HOLD — verification pending`. Design package and implementation plan are complete at Standard design level; runtime verification, legal/rating/store approval and release candidate proof are outstanding.

**Exact next actions with owners:**

1. **User / product owner:** confirm `OQ-001` core assumptions and `OQ-006` team/budget/timeline; approve M0 design baseline; confirm repo visibility/Steam plan (`ASM-023` already confirmed public repo).
2. **Technical lead:** run M0.5 2-day clickable/paper spike; start S0 Unity 6 LTS bootstrap + pin exact package versions (`OQ-005`); implement S1 fixed-point core and 100-run hash harness.
3. **Design lead / level designer:** run M0.5 paper test; prepare `LVL-01-01`, `01-02`, `01-04` greybox import; recruit 5 target testers with consent for M1 (`OQ-002`).
4. **Art / audio leads:** download and store Fredoka/Nunito Sans OFL proofs (`OQ-007`); start style tiles, Pogo, pads, ports and UI for vertical slice; plan/commission music/SFX per `asset-engine.md`.
5. **Producer / legal:** start trademark/similarity search (`OQ-003`), privacy notice/EULA draft, rating questionnaire prep (`OQ-004`), policy re-verification `POL-001..012`, AI disclosure records.
6. **QA / accessibility lead:** set up `test-runs/` evidence folder, device/layout matrix, prototype test forms; recruit Round 1/2 participants including ≥2 accessibility/low-skill testers.

**No further `"continue"` prompt is needed.** This package is the complete one-go Standard design and implementation plan; changes should be requested explicitly and will follow the Decision Log/traceability update process.
