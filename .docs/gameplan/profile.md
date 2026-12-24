# Game Profile — Springboard Challenge: The Little Thing That Could

Profile version: 1.0 · Status: in design (Gate 1 pass at design level) · Date: 2026-12-24 · Preset: **Standard** (`ASM-001`, `DEC-001`)

## Identity

- **Working title:** Springboard Challenge — The Little Thing That Could
- **Slug / repository:** `springboard-challenge` · `https://github.com/WaterWheelSite/springboard-challenge`
- **One-line concept:** A 2.5D story-driven puzzle adventure where Pogo, a tiny spring creature, stores compression as energy and launches himself, parcels, machines and forgotten dreams back into motion across a sleepy elastic world.
- **Source material:** User brief "Springboard Challenge — The Little Thing That Could" (`FACT-USER`, 2026-12-24). The brief's genre, Bounceria, Pogo, elastic-energy verbs, creature-dream twist and four chapters are preserved; numeric rules, level geometry, names of characters, and production values are design `ASM` starting values.
- **Output root:** `C:\Work\Game-dev\springboard-challenge\.docs\gameplan\`
- **Package version:** 1.0.0 (Gates 1, 2, 3 and 5 complete at design level; Gate 4 and Gate 6 honestly `HOLD`).

## Experience

- **Player fantasy:** You are Pogo, the smallest creature in Bounceria, and every big thing in the world is waiting for one well-timed push.
- **Player promise:** "Every great journey begins with something small being pushed down before it can rise." Read the room, compress, aim, launch, share your stored energy, and watch a whole chain of springs — and a whole cast of dreamers — rise with you.
- **Core action:** Hold to compress Pogo, aim with a visible arc, release to launch; land on perches and elastic surfaces; transfer stored CU into Energy Ports; place Pocket Springs in Setter Sockets; pass through Relay Switches to wake linked springs, gates, bridges, parcels and Dream Membranes; fill a creature's spring to launch them safely toward their dream.
- **Core rule:** Pogo is anchored when at rest on a solid, Still Amber pad or named perch. While anchored he stores 0-100 **Coil Units (CU)** at 55 CU/s; releasing with 5-100 CU launches him at `v = 5.0 + 0.13 × CU m/s` in the aimed direction (global speed cap 22.0 m/s) and consumes all stored CU. Energy transfer sends 1-100 CU at 1:1 to a port only from a listed contact perch and never during flight. Ports fire their linked gate, dream launch, heart lobe or finale once at full. Relay Channels A/B/C fire once per attempt when Pogo or a parcel enters a relay at ≥1.5 m/s, waking every linked receiver. All surfaces, relays and fills are deterministic; no random outcome exists.
- **Core loop:** Read the room and dream goal → charge and aim Pogo (preview the arc) → release and watch the flight → land, bounce or trigger relays/ports → place or retrieve a Pocket Spring if needed → fill a port or lock a parcel → watch gates, bridges, membranes and Dream Launches answer → reach the End Blossom or finish the dream → see the exact Spark result and story beat → witness the world change → next decision or clean stop.
- **Win condition:** A level completes when all required ports are filled, required cradles locked, required relays fired, and (when the level requires it) Pogo ends at the End Blossom. Completion is checked once after each resolved operation and takes precedence over Recoil on the same tick.
- **Fail / recovery condition:** There is no health, timer, shot limit or fail screen. If Pogo leaves the play bounds, stays stuck without anchoring for 0.75 s, or the player holds Reset, the calm **Recoil card** (`SCR-RECOIL-01`) opens with Retry focused; Retry restores the whole attempt in under 1 second and never removes completed levels, Sparks, story flags, restorations or Journal pages.
- **Session length (target):** 20-35 minutes per session (2-4 levels plus story); level 2-12 minutes; first full playthrough 2.5-4 hours (`ASM-014`, validate in playtest).
- **Intended emotional / cognitive experience:** tactile "I can read this room" curiosity; the satisfying physicality of squash, release and bounce; the "aha" of one push waking several springs; warm relatedness with Pip, Sprig, Odo and Fen; calm pride at seeing a place and a character's dream restored; no fear, shame or pressure.
- **Natural stopping point:** After every Solved card with "Progress saved", after every skippable story beat, after each restoration, and at every chapter close. No timers, daily tasks, energy or streaks keep the player playing.

## Player Needs Profile

- **Primary player types:** mastery seeker (tactile physics-puzzle planner) + explorer (story-rich world with visible restoration).
- **Secondary types:** relaxer (no timer, free hints, unlimited resets) + collector (48 Sparks, 5 Journal pages, 8 restorations, Dreamkeeper badge).
- **Top three needs served:** competence (reading charge/angle/surfaces and executing a multi-step launch), autonomy (where to aim, which contact perch and order to use, where to place Pocket Springs, which creatures to help), relatedness (the cast's dreams are directly attached to the puzzle mechanisms).
- **Additional needs served:** curiosity (what did this place use to do? where does the lift go?), calm (no fail violence, no timer, gentle Recoil), self-expression (multiple valid routes and par-or-better solutions).
- **Needs intentionally not targeted:** competition, social comparison, status spending, FOMO, daily obligation, gambling-style luck, pay-to-progress, combat or domination.
- **Why this player chooses the game:** it turns elastic energy and timing into a readable, expressive language for helping a warm storybook world, with a complete finite arc and no pressure mechanics.
- **Thank You Test sentence:** "I'm glad I played: I worked out a fair bouncing route in my own way, watched a small spring creature help a bird fly and a giant wake gently, and stopped at a warm, clear ending without being sold anything or made to feel behind."

## Classification (independent axes)

| Axis | Value |
|---|---|
| Experience / genre | Puzzle (primary), narrative adventure (secondary), physics/arcade feel influence |
| Session model | Level session (level 2-12 min; session 20-35 min) |
| Content structure | 4 chapters × 4 handcrafted levels = 16 levels, linear chapter unlock, 48 Sparks, 8 restorations, one ending |
| Dimension | 2.5D — 2D gameplay plane with pre-rendered 2.5D-looking sprites and layered environments (`DEC-003`) |
| Camera | Side view, orthographic, fixed room framing with tiny aim inset and intro push, four-layer parallax, no free camera |
| Art style and representation | Stylised storybook toy aesthetic — warm, tactile, whimsical, bouncy; pre-rendered rendered sprites on layered 2D sets with faux 3D depth |
| Interaction | Aim, hold-to-charge, release-to-launch, cancel; transfer, place/retrieve via contextual prompts; keyboard, mouse and gamepad |
| Narrative | Character-led linear story with environmental restoration, 24 skippable two-line beats, 8 restoration milestones and one warm ending |
| Complexity | Layered — one compression/launch verb grows into five surfaces, ports, relay channels, Pocket Springs, Dream Launches, siphons and safe dream launches |
| Platform and input | Windows PC (Steam) 64-bit; keyboard+mouse, keyboard-only and XInput-compatible gamepad (`ASM-002`, `ASM-006`) |
| Business model | Premium one-time purchase; no ads, IAP, subscriptions, telemetry, notifications or live ops (`ASM-003`, `DEC-011`) |
| Production scale | Small team 5-7 people, 9-12 months (`ASM-015`) |
| Preset | **Standard** (`ASM-001`, `DEC-001`) |

## Audience and constraints

- **Intended audience / age band:** 10+ general audience; core 16-35 puzzle and story-adventure players; family-friendly, non-violent, calm stakes (`ASM-005`).
- **Age / safety considerations:** no gore, horror, gambling, suggestive content, social pressure, purchases, accounts, chat, external links or data collection. The Spring Engine is a misunderstood machine, Siphon Roots are thirsty rather than malicious, and no character begs or scolds. Age rating pending official review (`OQ-004`, `POL-005`, `POL-006`).
- **Accessibility needs:** colourblind-safe surfaces/channels with patterns and icons, sound-off full completion, reduced-motion full completion, 150% text, keyboard-only and gamepad parity, screen-reader labels and HUD state announcements, high contrast, under 3 flashes per second, no full-screen white flash, haptics toggle default off, extended arc preview option (`accessibility-localization.md`).
- **Team / skills:** game designer, Unity engineer, 2D/UI artist-animator, audio designer (part-time or contract), QA/playtester, producer/owner; legal/privacy review before submission (`ASM-015`).
- **Time / budget constraints:** 9-12 months to launch is an assumption; budget not yet confirmed (`OQ-006`); cost assumptions are in `release-legal.md`.
- **Technical constraints:** custom deterministic fixed-point 2D physics at 120 Hz, Unity 6 LTS with URP 2D and Input System pinned at bootstrap (`OQ-005`), 2.5D sprites, Windows 10 22H2 / Windows 11 64-bit, English launch.
- **Reuse opportunities:** no Unity runtime, art, audio or plugin component exists in the workspace (`FACT-PROJECT`). Sibling repositories' Python spec generators and validators are reused via `CONFIGURE`/`EXTEND` for package validation, prompt generation, ID registry, traceability and canonical replay (`DEC-014`, `reuse-register.csv`). All runtime components are `NEW`.

## Experience Hypothesis

> **For players who enjoy tactile physics puzzles and warm story-rich worlds (mastery seeker + explorer), Springboard Challenge delivers the fantasy of being a tiny spring creature whose stored compression becomes launches, relay chains and dream-making pushes that wake a sleepy elastic world, through deterministic hold-charge/aim/release physics with energy transfer, Pocket Springs, relay channels and five elastic surfaces, and succeeds if at least 4 of 5 target playtesters understand the goal unaided after playing LVL-01-01, LVL-01-02 and LVL-01-04, can explain how one launch triggers a relay chain, want to play more, and rate median enjoyment and fairness at least 4 out of 5.**

**Falsifiable thresholds:** prototype Gate 4 pass test (at least 4/5 understand the goal unaided, at least 4/5 want to play more, median enjoyment ≥4/5, median fairness ≥4/5, zero crashes/P0); relay-chain explanation and LVL-01-04 completion are recorded in the same session (`test-notes.md` section 5, `TC-PT-001`).

## Risks and unknowns

- **The one thing that must be fun:** the trajectory "aha" — holding compression, reading the dotted arc, releasing Pogo, and watching a chain of surfaces, relays, parcels and dream springs answer with tactile squash-and-stretch feedback.
- **Largest design risk:** rule density in Chapter 3-4 (relays, siphons, ports, sockets, membranes) may overload players or make levels feel like admin (`RSK-002`), and hold-charge release may feel imprecise (`RSK-001`). Mitigations: one new idea per level, colour+shape channel grammar, cause-before-effect link lines, three free hint tiers, extended preview option, relief levels and Round 2 playtest.
- **Largest technical risk:** making the fixed-point `SpringCore2D` step truly deterministic and keeping 16 canonical event plans valid in real ballistic geometry (`RSK-003`, `RSK-004`). Mitigations: 120 Hz Q32.32 integer math, swept-circle collisions, 0.5-degree aim lookup, early 100-run hash test and a Unity replay driver before content scale.
- **Assumptions (`ASM`):** 24 starting assumptions in `registers/assumptions.md`, led by Standard preset, Windows PC/Steam, premium model, English launch, 10+ audience, 16-level scope, physics and surface constants, scope/team/timeline, art pipeline and policy/rating values.
- **Open questions (`OQ`):** 12 in `registers/open-questions.md`; none blocks design completion, but `OQ-001` (confirm core assumptions) and `OQ-002` (prototype test result) are the first to resolve.

## Smallest prototype

- **Smallest prototype that tests the fun and both risks:** a Unity greybox of **3 levels** — `LVL-01-01` First Compression (compression, aim, launch, landing, End Blossom), `LVL-01-02` Pass It On (charge beside a Dream Bulb, Transfer 100 CU, port-opened gate, launch through doorway) and `LVL-01-04` The Waking Bell (pass through Relay A, launch the Bell Clapper into its cradle, land on the middle shelf, launch to END) — with `SpringCore2D`, charge meter, dotted preview, Recoil card, one free hint, Spark result and keyboard+mouse plus gamepad input.
- **Success criteria:** Gate 4 pass test with 5 target players: at least 4/5 understand the goal unaided, at least 4/5 want to play more, median enjoyment ≥4/5, median fairness ≥4/5, zero crashes or P0 blockers; plus at least 4/5 explain how Relay A triggered the Bell Clapper and complete LVL-01-04 unaided within 15 minutes.
- **Test method:** 15-20 minute moderated session per participant with consent; think-aloud notes stored without personal data; tasks, measures and protocol in `test-notes.md` section 5 (`TC-PT-001`). **Current outcome: `HOLD — awaiting prototype test results`** (`OQ-002`); no build or playtest has been run.
