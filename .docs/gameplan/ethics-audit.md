# Ethics Audit — Springboard Challenge: The Little Thing That Could

Owner of the `ETH-<NNN>` audit. Hard rules, `EQ-01..EQ-21`, the Thank You Test and audit rules are owned by `references/ethics.md`; this file records results and concrete evidence, not a second copy of the rules.

Audit date: 2026-12-24 · Preset: **Standard** (full audit) · Auditor: design/QA review · Sign-off owner: Product owner.

**Scope:** every active mechanic (`MECH-001..MECH-011`), every screen and overlay (`SCR-*`), story/restorations (`STB-*`, `CH-*`, `RST-*`), accessibility, audio/animation/art, rewards and overall product promise. No ad placement, IAP item, notification or retention feature exists, so those categories are audited as verified-absent product rows (`ETH-007`, `ETH-010`..`ETH-015`, `ETH-017`, `ETH-020`, `ETH-055`).

At this design stage all rows are **PASS (design)** with **0 open FIX**. Build-dependent evidence and final release-candidate re-audit are tracked in `test-notes.md` (`TC-ETH-001`, `TC-PT-001`) and remain `HOLD — verification pending`.

| Audit ID | Feature (ID) | Question ID | Result (PASS / FIX) | Evidence | Fix owner and date | Re-audit result |
|---|---|---|---|---|---|---|
| `ETH-001` | Overall reward model | `EQ-01` | PASS | `reward-map.md` rows `DM-001..DM-022` come only from aim/charge skill, physics, discovery, story care and completion; no payment, chance, loot or paid random outcome exists (DEC-011). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-002` | Visual and audio language | `EQ-02` | PASS | `art-assets.md` avoid-list and `animation-audio.md` section 5 ban casino, slot, bet, coin-spend and multiplier imagery/sounds; no shop, spin or purchase surface exists. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-003` | Timers, countdowns and previews | `EQ-03` | PASS | No store, offers, countdowns or daily rewards exist (`screens-and-ui.md` N/A list). `SCR-LEVEL-INTRO-01` previews exact goal, par launches, setter kits and whether a Dream Launch/restoration follows, matching delivered level data. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-004` | Difficulty and help | `EQ-04` | PASS | No purchases exist. Hints are free/unlimited (`mechanics.md` section 7); Recoil card offers a free Hint after 3 Resets; no launch limit or timer exists; relief levels follow each Hard/Expert ramp (`levels.md` section 1). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-005` | Completion access | `EQ-05` | PASS | Premium one-time purchase (ASM-003, DEC-011); all 16 levels, 24 beats, 8 restorations, 5 Journal pages, 48 Sparks, all hints and the full ending are included; no DLC, IAP or paid-help gate exists. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-006` | Copy and tone | `EQ-06` | PASS | `narrative.md` beats and captions are warm and free of guilt or scolding; Recoil copy is 'Off the path — ready to spring again?'; no character begs, scolds or pressures the player. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-007` | Streaks and time away | `EQ-07` | PASS | No daily loop, streak, event, timer, energy or offline earnings exists (`module-activation.md` Retention N/A); missing a day costs nothing. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-008` | Session stopping points | `EQ-08` | PASS | `mechanics.md` section 1 sets a natural stop after each level afterglow and chapter close; `SCR-SOLVED-01` shows 'Progress saved'; every beat/restoration is skippable and state is saved; Pause/Quit confirm safely. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-009` | Near-miss feedback | `EQ-09` | PASS | No percentage, chance-based or fake near-miss prompt exists. Solved card reads exact player launches, Resets and Spark conditions from saved state; Recoil card states only true facts. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-010` | Purchase prompts in play, tutorial and failure | `EQ-10` | PASS | No shop, IAP or purchase UI exists; the 17-screen inventory has no store/purchase/consent screen; tutorial, gameplay, story, Recoil and Solved contain no purchase path. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-011` | Ads | `EQ-11` | PASS | `module-activation.md` marks monetization NOT APPLICABLE — premium offline product, no ads of any kind (DEC-011); no ad UI or ad SDK interface is included. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-012` | Tutorial ad-free | `EQ-12` | PASS | No ads exist anywhere; `LVL-01-01..LVL-01-04` tutorial prompts contain only guidance, free hints and Skip. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-013` | Recoil/retry screen | `EQ-13` | PASS | `SCR-RECOIL-01` primary action is Retry (focused); secondary is free Hint; copy is kind; secondary Map/Quit confirmation keeps saved progress; no ad, interstitial or purchase prompt exists; `DM-014` uses a gentle cushion cue. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-014` | Continue-after-fail purchase or ad | `EQ-14` | PASS | No rewarded ad or paid continue exists; `SCR-RECOIL-01` offers free Retry, Hint and Map only; confirmed absent in `module-activation.md`. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-015` | Paid hints | `EQ-15` | PASS | `mechanics.md` section 7 and `SCR-HINT-01` make hints free and unlimited; no hint SKU, no purchase prompt in play or Recoil; assist after 3 Resets is free. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-016` | Core mechanics satisfy needs | `EQ-16` | PASS | Every `MECH-001..MECH-011` carries need, principle and evidence strength in `mechanics.md` section 10; needs served are competence, autonomy, curiosity, relatedness and calm; needs not targeted are listed in `profile.md`. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-017` | Notifications | `EQ-17` | PASS | No notification system, permission or scheduling exists (`module-activation.md` Retention N/A; `screens-and-ui.md` N/A list). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-018` | Children and pressure | `EQ-18` | PASS | No ads, IAP, accounts, social features, chat, leaderboards, loot boxes, purchases or external links; no personal data collected; art/copy are non-violent and age-appropriate for 10+; no parent gate is needed because no purchase or social path exists. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-019` | Accessibility completeness | `EQ-19` | PASS | `accessibility-localization.md` defines contrast, colourblind patterns, sound-off, reduced motion, 150% text, keyboard-only, screen-reader labels, high contrast, flash limits and haptics toggle; `TC-A11Y-001..007` cover them. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-020` | Consent gating | `EQ-20` | PASS | No analytics, ads, accounts or data sharing exist, so no consent gate is required; `release-legal.md` section 5 specifies a truthful local-only privacy notice and `TC-ETH-002` verifies zero network calls. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-021` | Thank You Test | `EQ-21` | PASS | Players leave with a fair personal 'aha', a warm story about small pushes helping others, optional mastery they chose, and a clean stop with no ads or pressure; final confirmation requires playtest evidence in `TC-PT-001` (not yet run). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-022` | Compression and launch (`MECH-001`) | `EQ-16` | PASS | `mechanics.md` section 10: direct aim/charge gives competence and autonomy; cancel costs nothing; three input schemes and extended preview support access; no timer or launch limit. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-023` | Elastic surfaces (`MECH-002`, `MECH-003`) | `EQ-16` | PASS | `mechanics.md` section 10 and `simulation.md` section 3: readable material identities make physics predictable, supporting competence and curiosity; no hidden random bounce. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-024` | Material and channel non-colour cues | `EQ-19` | PASS | Every surface, relay channel and state has a pattern/shape/icon (`AST-UI-038`, `AST-GP-004..012`, `accessibility-localization.md`); patterns survive colourblind simulation (`TC-GP-022`). | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-025` | Energy transfer and ports (`MECH-004`) | `EQ-16` | PASS | `mechanics.md` section 3, 5, 10: giving stored energy to a dormant spring gives visible agency and relatedness; rejected actions explain why and consume nothing. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-026` | Relay channels and movable bodies (`MECH-005`, `MECH-007`) | `EQ-16` | PASS | One well-aimed launch causing several springs to answer supports mastery and creative planning; channels are deterministic, visible and never chance-based. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-027` | Dream Launches (`MECH-006`) | `EQ-16` | PASS | Filling a creature's spring launches them safely to their dream using their own stored hope; the arc cannot fail, so helping a character never becomes another way to fail. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-028` | Pocket Spring placement (`MECH-008`) | `EQ-16` | PASS | Limited setter kits make placement a real route choice (autonomy); placement/retrieval is free and reset never punishes; sockets show a clear fixed arrow. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-029` | Siphon Roots (`MECH-009`) | `EQ-16` | PASS | The Siphon rule creates a spatial puzzle (charge outside the pull, then switch the root off) with no damage, timer or CU loss; lock icon, text and hum teach the rule kindly. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-030` | Goals and Sparks (`MECH-010`) | `EQ-09` | PASS | Spark rules are exact and deterministic (complete, zero Resets, par launches). Solved stats come from saved state; no fake near-miss, paid booster or chance element exists. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-031` | Recoil, Reset and Retry comfort | `EQ-06` | PASS | `mechanics.md` section 8 and `SCR-RECOIL-01`: no health, currency or permanent loss; calm copy and cushion icon; Retry primary; prior progress always kept. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-032` | Story beats and captions | `EQ-06` | PASS | `narrative.md` section 4 beats are warm and non-judgmental; the Spring Engine is a misunderstood machine, not a villain; every beat is skippable and replayable. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-033` | Cast `CH-01..CH-05` | `EQ-18` | PASS | Pogo, Pip, Sprig, Odo and Fen are gentle, non-violent and age-appropriate; no child character is endangered, shamed or pressured; Odo's size is treated with care; Fen's guilt is met with kindness. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-034` | `SCR-SPLASH-01` | `EQ-10` | PASS | Boot splash shows logo, one short stinger and loading only; skip available after 0.6 s; no purchase prompt, ad or consent dark pattern; reduced-motion instant cut available. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-035` | `SCR-MENU-01` | `EQ-05` | PASS | Menu actions are Continue/New Journey, Dream Map, Settings, Quit; Journal and Credits are reachable from Map/Settings; no store, IAP, account or paid-content entry. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-036` | `SCR-MAP-01` | `EQ-08` | PASS | Dream Map shows current chapter, next level, Spark badges, Journal shortcut, restored backdrop and locked conditions; no timers, FOMO banners or purchase entry; each chapter ends with closure. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-037` | `SCR-LEVEL-INTRO-01` goal preview | `EQ-03` | PASS | Goal card lists exact goal, par launches, setter kits and if a Dream Launch/restoration follows; no countdown or exaggerated reward claim; preview matches level JSON. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-038` | `SCR-LEVEL-INTRO-01` control glyph preview | `EQ-16` | PASS | Shows the active device's controls, free hint and Skip; no purchase prompt; the player can start immediately. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-039` | `SCR-GAME-01` | `EQ-19` | PASS | HUD uses charge pips/numeric CU, port fill icons, kit icons, Spark icons, siphon lock text, channel shapes and aim reticle icons alongside colour; sound-off substitutes and reduced-motion replacements are specified; focus loss pauses. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-040` | `SCR-TUTORIAL-01` | `EQ-16` | PASS | Tutorial prompts teach one idea at a time with hand/arrow and device glyphs; wrong input gives a gentle nudge; Skip is always visible; no timer, ad or purchase prompt. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-041` | `SCR-PAUSE-01` | `EQ-08` | PASS | Pause offers Resume, Reset Attempt, Hint, Settings, Journal, Quit to Map, Quit to Desktop; discarding an attempt requires confirmation; completed progress is kept; clean stopping point. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-042` | `SCR-HINT-01` | `EQ-15` | PASS | Free unlimited three-tier hints derived from canonical data; no cost, ad or purchase prompt; target described in words and highlighted; can close at any time. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-043` | `SCR-RECOIL-01` | `EQ-13` | PASS | Retry is primary and focused; copy 'Off the path — ready to spring again?'; secondary free Hint and Map; no ad, red flash, buzzer or purchase prompt; gentle cushion icon. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-044` | `SCR-SOLVED-01` | `EQ-09` | PASS | Player launches, Resets and Spark conditions are exact from saved state; 'Progress saved' appears only after a successful write; no inflated reward claim or fake near-miss. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-045` | `SCR-STORY-01` | `EQ-06` | PASS | At most two short lines, skippable and advanceable at the player's pace, warm tone, no guilt or shame; purchase-free; text is the caption; replay from Journal. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-046` | `SCR-RESTORE-01` | `EQ-08` | PASS | Restoration can be skipped at any time and state is saved before animation; caption names what changed; no purchase prompt, timer or pressure; returns to Map or next beat cleanly. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-047` | `SCR-JOURNAL-01` | `EQ-16` | PASS | Shows locked/unlocked pages without spoilers, truthful n/5, story replay and restoration keepsakes; no currency, leaderboard, streak or score pressure. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-048` | `SCR-SETTINGS-01` | `EQ-19` | PASS | Independent Master/Music/SFX sliders, haptics toggle default off, reduced motion, extended preview, high contrast, colourblind patterns, 100/125/150% text, input glyphs, tutorial replay, reset save, credits; all states labelled. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-049` | `SCR-CREDITS-01` | `EQ-06` | PASS | Credits and licence list only; no auto-launched external links, trackers, guilt or upsell; music can be lowered or muted. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-050` | `SCR-SAVE-RECOVERY-01` | `EQ-06` | PASS | Friendly plain-language save recovery/error dialogs; raw error codes never shown; safe default focus on Continue/Retry; no purchase prompts; no data upload. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-051` | `SCR-DREAMKEEPER-01` | `EQ-16` | PASS | Shows earned 48-Spark badge, truthful counts and restored-world keepsake; locked state explains the true condition without pressure; replayable whenever the player opens it; no purchase or leaderboard. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-052` | Restoration milestones `RST-001..RST-008` | `EQ-16` | PASS | World visibly improves from player skill and care; restoration is a warm ownership and relatedness reward; skips never lose progress; no paid, timed or chance-based variant. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-053` | Sparks and Dreamkeeper `AST-UI-021`, `AST-UI-042` | `EQ-09` | PASS | Spark conditions are exact and deterministic; Dreamkeeper shows only at 48 truly earned Sparks; worse replays never remove best Sparks; no fake progress or paid shortcut. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-054` | Animation/audio accessibility (`ANM-*`, `SFX-*`, `MUS-*`, `HAP-*`) | `EQ-19` | PASS | Every ANM row has a reduced-motion alternative; every SFX has a sound-off substitute; haptics default off and are never sole feedback; flash limits and `TC-A11Y-006` review are specified. | — | — (design-stage PASS; release-candidate re-audit pending) |
| `ETH-055` | Product model: no ads, IAP, notifications, retention, loot boxes or paid randomness | `EQ-21` | PASS | Premium one-time purchase with zero monetization or return-pressure systems; no notifications, streaks, events or external links; all 16 levels and the full ending included; Thank You Test passes by design and awaits playtest confirmation. | — | — (design-stage PASS; release-candidate re-audit pending) |

## Thank You Test statement

> **Would the player be glad tomorrow that they played and that they spent what they spent?** Yes, by design: they leave with a fair personal 'aha' about how stored energy and timing move a room, a warm story about small pushes helping others reach their dreams, optional mastery they chose rather than were pushed into, and a clean stopping point with no ad, purchase prompt, loot box or guilt. Final confirmation requires real playtest evidence (`TC-PT-001`, `OQ-002`); no runtime result is claimed here.

## Audit summary

| Metric | Value |
|---|---|
| Audit rows | 55 (`ETH-001..ETH-055`) |
| Questions covered | 21 of 21 (`EQ-01..EQ-21`) |
| PASS rows | 55 |
| FIX rows / open FIX | 0 / 0 at design stage |
| Ads / IAP / notifications / retention | None exist; verified absent |
| Runtime re-audit | HOLD until release candidate build exists |

### Coverage by question

| Question ID | Rows | Audit IDs |
|---|---|---|
| `EQ-01` | 1 | `ETH-001` |
| `EQ-02` | 1 | `ETH-002` |
| `EQ-03` | 2 | `ETH-003`, `ETH-037` |
| `EQ-04` | 1 | `ETH-004` |
| `EQ-05` | 2 | `ETH-005`, `ETH-035` |
| `EQ-06` | 6 | `ETH-006`, `ETH-031`, `ETH-032`, `ETH-045`, `ETH-049`, `ETH-050` |
| `EQ-07` | 1 | `ETH-007` |
| `EQ-08` | 4 | `ETH-008`, `ETH-036`, `ETH-041`, `ETH-046` |
| `EQ-09` | 4 | `ETH-009`, `ETH-030`, `ETH-044`, `ETH-053` |
| `EQ-10` | 2 | `ETH-010`, `ETH-034` |
| `EQ-11` | 1 | `ETH-011` |
| `EQ-12` | 1 | `ETH-012` |
| `EQ-13` | 2 | `ETH-013`, `ETH-043` |
| `EQ-14` | 1 | `ETH-014` |
| `EQ-15` | 2 | `ETH-015`, `ETH-042` |
| `EQ-16` | 13 | `ETH-016`, `ETH-022`, `ETH-023`, `ETH-025`, `ETH-026`, `ETH-027`, `ETH-028`, `ETH-029`, `ETH-038`, `ETH-040`, `ETH-047`, `ETH-051`, `ETH-052` |
| `EQ-17` | 1 | `ETH-017` |
| `EQ-18` | 2 | `ETH-018`, `ETH-033` |
| `EQ-19` | 5 | `ETH-019`, `ETH-024`, `ETH-039`, `ETH-048`, `ETH-054` |
| `EQ-20` | 1 | `ETH-020` |
| `EQ-21` | 2 | `ETH-021`, `ETH-055` |

## Sign-off

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner | To be named (`OQ-001`) | Design-stage ethics review PASS; release candidate sign-off pending | 2026-12-24 (design review) | None at design stage; runtime evidence pending (QA lead) |
| Design lead | Design lead (role) | Audit complete, 0 open FIX | 2026-12-24 | Runtime re-audit required at Gate 6 |
| QA lead | QA lead (role) | Test coverage and playtest protocol accept | 2026-12-24 | `TC-ETH-001`, `TC-PT-001` execution pending |

## Acceptance criteria

- [x] Every active mechanic, screen, reward, narrative piece and product-model feature is audited; absent monetization/retention features are verified absent.
- [x] All `EQ-01..EQ-21` are covered; every row is PASS with concrete evidence; zero open FIX at design stage.
- [x] The Thank You Test is answered honestly, with runtime confirmation still pending playtest.
- [x] No mechanic, reward or copy ties value to payment or chance; no ads, purchases, notifications or guilt copy exist.
- [x] **Compliance note:** ethics requirements are satisfied at design level. Re-run this audit on the release candidate with build evidence and record sign-off; release readiness remains `HOLD — verification pending`.
