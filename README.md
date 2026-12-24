# Springboard Challenge — The Little Thing That Could

A 2.5D story-driven puzzle adventure about **Pogo**, a tiny spring creature who compresses to store elastic energy and launches himself, parcels, machines and forgotten dreams back into motion across a sleepy world called **Bounceria**.

> *Every great journey begins with something small being pushed down before it can rise.*

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/), plus reproducible Python generators and validators under [`tools/`](tools/). It is a design package and implementation plan — **not** a Unity project or playable build. No runtime, asset or playtest result is claimed.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — master document, register snapshots, traceability summary and final self-check.
- **Implementation plan:** [`.docs/gameplan/implementation-plan.md`](.docs/gameplan/implementation-plan.md) — slices S0-S9, first two-week sprint, 20-system backlog, content pipeline and stop conditions.
- **Progress and next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — 564 generated/captured outputs (225 visual, 185 animation, 124 SFX variants, 19 music stems, 11 store) plus 2 source-only fonts; 566 prompt rows with zero missing prompts.

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification, needs profile | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (19 active, 4 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Controls, rules, states, objects, tutorial, hints, recovery, mechanics | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| Deterministic 120 Hz fixed-point physics, `PARAM`/`VAL-SIM` | [`simulation.md`](.docs/gameplan/simulation.md) |
| 16 levels, difficulty curve, `spring-level/1`, 8 full samples | [`levels.md`](.docs/gameplan/levels.md), [`data/levels/`](.docs/gameplan/data/levels/) |
| Cast, 24 story beats, mystery boxes, 8 restorations, ending | [`narrative.md`](.docs/gameplan/narrative.md) |
| Progression-only model, 48 Sparks, 5 Journal pages, no currency | [`economy.md`](.docs/gameplan/economy.md) |
| 17 screens, UI tokens with measured contrast, 2.5D components and prefabs | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| 6-step reward colour ladder and 22 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| Art direction, 2.5D look, asset register and budgets | [`art-assets.md`](.docs/gameplan/art-assets.md), [`data/asset-register.csv`](.docs/gameplan/data/asset-register.csv) |
| 185 animations, 74 SFX bases/124 outputs, 12 music cues/19 stems, haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, 20 systems, save/migration, PC budgets, CI, debug strip | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Accessibility, contrast, colourblind patterns, sound-off, reduced motion, English localization | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| 82 test cases, layout matrix, prototype protocol, playtest plan, Gate 4/6 HOLD | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Policy, production milestones, budget ASM, store plan, privacy, licences, 90-day plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Full ethics audit (`EQ-01..EQ-21`, 55 rows PASS at design stage) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| Reuse audit (21 candidates) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers (requirements, assumptions, decisions, OQs, risks, policies, IDs, traceability) | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** 2.5D side-view story puzzle adventure; pre-rendered 2.5D-looking sprites on layered 2D sets with a deterministic 2D gameplay plane.
- **Core verb:** hold to compress, aim, release to launch; transfer stored CU into Energy Ports; place Pocket Springs; pass relay switches; bounce on five elastic/anchor surfaces; complete the goal.
- **Unique twist — every creature has a dream:** fill a creature's spring to launch Pip, Sprig or Odo safely toward the place they gave up on; wake the Spring Engine to return the world's stored dreams.
- **Scope:** 4 chapters × 4 handcrafted levels = 16 levels; 8 full samples; 24 skippable story beats; 5 cast characters; 8 restoration milestones; 5 Journal pages; 48 Sparks; one warm ending.
- **Platform / model (assumption, pending confirmation):** Windows PC (Steam), keyboard+mouse / keyboard-only / XInput gamepad, English launch, premium one-time purchase; no ads, IAP, subscriptions, telemetry, notifications or live ops.
- **Physics:** custom deterministic `SpringCore2D` at 120 Hz using Q32.32 Int64 fixed-point, 0.5° aim lookup, gravity 16.0 m/s², charge 0-100 CU at 55 CU/s, launch speed `5.0 + 0.13 × CU` m/s (5.65-18.0), speed cap 22.0 m/s, no Unity Rigidbody outcomes.
- **Five surfaces:** Bounce Moss e=0.95; Cloud Puff e=1.00 +2.0 m/s; Still Amber e=0 anchor; Resonant Gel e=1.08 +1.5 m/s; Dream Membrane e=1.05 +6.0 m/s when woken by its relay channel.
- **Sparks:** 1 = complete; 2 = complete with zero Resets/auto-recalls; 3 = Spark 2 and player launches ≤ par. No timer, launch limit or fail screen; hints and Resets are free.
- **Assets:** 121 base `AST` assets → 225 visual outputs; 185 animation sheets; 74 SFX bases → 124 outputs; 12 music cues → 19 stems; 11 store assets; 2 source-only fonts; **564 generated/captured outputs + 2 fonts; 566 prompt rows; zero missing**.
- **Quality:** 36 requirements, 82 test cases, 120 traceability links, 22 reward rows, 55 ethics rows PASS at design stage (0 open FIX), 12 policies, 12 licences, 24 assumptions, 20 decisions, 12 open questions, 17 active risks.

## Status

- **Design package:** complete at design level (Gates 1, 2, 3 and 5 pass; canonical event-level replay passes 16/16; package validator passes 0 errors; generator idempotence checked).
- **Prototype result:** `HOLD — awaiting prototype test results` (no Unity prototype or playtest has been run; `OQ-002`).
- **Release readiness:** `HOLD — verification pending` (no build, Unity test run, geometry/ballistic replay, performance measurement, legal/trademark/rating review or official age rating yet; `release-legal.md` section 6).
- **Next steps:** confirm `OQ-001`/`OQ-006`; run the M0.5 2-day clickable/paper spike; start S0 Unity 6 LTS bootstrap and S1 fixed-point core; build the 3-level greybox and run the 5-player Gate 4 playtest; proceed to vertical slice and content production.

## Validate the package

Requires Python 3.10+ (standard library only).

```powershell
cd C:\Work\Game-dev\springboard-challenge
python tools/verify_level_solutions.py
python tools/validate_package.py
```

- `verify_level_solutions.py` checks all 16 canonical event plans: charge bounds, transfers, port fills, relay channels, parcel flight, cradle locks, siphon suppression, membrane gating, goals, par and three-Spark reachability.
- `validate_package.py` checks required deliverables, N/A absence, registers, 17 screen specs, 16 level JSON files, 24 story beats, 22 reward rows, 55 ethics rows, 566 asset prompt rows, 123 asset-register rows, traceability and ID registry, and forbidden placeholders.
- GitHub Actions runs both on every push and pull request (`.github/workflows/validate-package.yml`).
- These checks validate design-package consistency and event-level canonical state only; they do not prove Unity geometry, feel, performance, runtime accessibility or legal sign-off.

## Regenerate docs and data

```powershell
cd C:\Work\Game-dev\springboard-challenge
python tools/build_all.py
```

`build_all.py` runs `verify_level_solutions.py`, `build_world.py`, `build_media.py`, `build_registers.py`, `build_qa.py`, `build_id_registry.py` and then `validate_package.py`. Edit the structured specs under `tools/spec_*.py`, never hand-edit generated tables.

## Working assumptions

All values marked `ASM` in [`.docs/gameplan/registers/assumptions.md`](.docs/gameplan/registers/assumptions.md) are starting assumptions pending user confirmation or measured evidence — notably the Standard preset, Windows PC/Steam launch, premium model, English-only launch, 10+ audience, keyboard+mouse plus gamepad, 16-level scope, physics/surface constants, team/timeline and art pipeline. See [`.docs/gameplan/registers/decision-log.md`](.docs/gameplan/registers/decision-log.md) for recorded decisions and [`.docs/gameplan/registers/open-questions.md`](.docs/gameplan/registers/open-questions.md) for items awaiting owners.
