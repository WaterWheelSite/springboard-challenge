# Progression and Economy — Springboard Challenge: The Little Thing That Could

Owner of progression goals, non-spendable counters, unlock schedule, whole-game balance, anti-exploit rules and progression rationale. This game is **progression-only**: there is no currency, shop, upgrade tree, loot, energy, timer, daily reward or economy simulation (`DEC-016`). Mechanics and level rules live in `mechanics.md` and `levels.md`; save fields live in `technical-plan.md`; screens live in `screens-and-ui.md`.

## 1. Progression goals and player choices

- **Chapter and level path:** 4 chapters × 4 levels (`LVL-01-01..LVL-04-04`), unlocked in order by **completing** levels. Sparks never gate access.
- **Optional mastery:** 3 Sparks per level = 48 total. Spark 1 = complete; Spark 2 = zero manual Resets/auto-recalls; Spark 3 = Spark 2 and player launches ≤ par. Replaying a level can improve best Sparks; a worse replay never removes them.
- **Keepsakes:** 5 Dream Journal pages (`CH-01..CH-05`), 8 visible restoration milestones (`RST-001..RST-008`), 24 replayable story beats (`STB-001..STB-024`) and one Dreamkeeper badge earned at 48/48 Sparks.
- **Player choices:** route choice per level (multiple valid launch/socket/transfer orders), whether to pursue Spark 2/3, when to read optional Journal pages, and when to stop. There are no spend decisions and no build choices.
- **No FOMO and no grind:** no timers, daily resets, decays, streaks, limited offers or random drops; a level can be completed in any number of launches or Resets.

## 2. Currencies and resources

**Currencies: N/A — no currency, wallet, shop, upgrade or economic decision exists (`DEC-016`).** The table below records the four non-spendable progress counters tracked by `SYS-013`; each has no sink.

| Counter ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CNT-01` | Sparks | Optional per-level mastery badge (3 per level) | Completing a level (1), zero Resets/auto-recalls on the successful attempt (2), Spark 2 plus launches ≤ par (3) | None — never spent | 0 | 48 (3 per level × 16) | Competence and autonomy: voluntary mastery goals without spending or gating (Heuristic). |
| `CNT-02` | Journal pages | Character keepsake page + story replay | Meeting each cast member (Pip L05, Sprig L07, Odo L10, Fen L13; Pogo page unlocked at start) | None | 1 (Pogo) | 5 | Relatedness and ownership: visible story memory of each friend (Limited). |
| `CNT-03` | Restorations | World-change keepsake | Completing mapped restoration levels (`RST-001..RST-008`) | None | 0 | 8 | Ownership and closure: the world visibly remembers the player's push (Limited). |
| `CNT-04` | Dreamkeeper badge | Long-term meta keepsake | Earning all 48 Sparks; revealed on `SCR-DREAMKEEPER-01` | None | Locked | 1 (earned/locked) | Completion: optional far-horizon goal that never gates content (Limited). |

**Every source has a test:** `TC-PROG-001`, `TC-PROG-002`, `TC-GP-015`, `TC-NAR-004`, `TC-NAR-005`, `TC-GP-023`. **Sinks:** none; no spend action exists. There are no paid sources, no rewarded-ad sources, no chance-based sources and no offline earnings.

## 3. Full-game balance (all 16 launch levels)

Because there is no currency, "balance" means: unlock pacing, maximum earnable Sparks, truthful page/restoration totals and time-to-complete. All times are `ASM` targets to validate in playtest. Every level's completion alone unlocks the next; no Spark threshold is required to advance.

| Level | Par launches | Max Sparks | Cumulative max Sparks | Expected time (`ASM`) | Unlocks on completion | Notes |
|---|---|---|---|---|---|---|
| `LVL-01-01` | 2 | 3 | 3 | 2.0 min | `LVL-01-02` | Tutorial: compression/launch. |
| `LVL-01-02` | 1 | 3 | 6 | 2.5 min | `LVL-01-03` | Tutorial: transfer/port gate. |
| `LVL-01-03` | 2 | 3 | 9 | 3.5 min | `LVL-01-04` | Pocket Spring placement. |
| `LVL-01-04` | 2 | 3 | 12 | 5.0 min | `LVL-02-01`, `UNLOCK-02` Chapter 2, `RST-001`, `STB-006` | Relay chain + Waking Bell. |
| `LVL-02-01` | 1 | 3 | 15 | 4.0 min | `LVL-02-02`, Pip page (`UNLOCK-03`), `RST-002` | Dream Launch of Pip. |
| `LVL-02-02` | 2 | 3 | 18 | 5.0 min | `LVL-02-03` | Cloud Puff + Still Amber. |
| `LVL-02-03` | 2 | 3 | 21 | 5.0 min | `LVL-02-04`, Sprig page, `RST-003` | 200 CU planter; Bridge Tree. |
| `LVL-02-04` | 2 | 3 | 24 | 6.5 min | `LVL-03-01`, `UNLOCK-04` Chapter 3, `RST-004`, `STB-012` | Dream Membrane spectacle. |
| `LVL-03-01` | 2 | 3 | 27 | 5.0 min | `LVL-03-02` | Siphon Root + Relay A. |
| `LVL-03-02` | 2 | 3 | 30 | 7.5 min | `LVL-03-03`, Odo page (`UNLOCK-05`), `RST-005`, `STB-015` | Two-lobe heart; midpoint. |
| `LVL-03-03` | 2 | 3 | 33 | 6.5 min | `LVL-03-04` | Resonant Gel + Channel C chain. |
| `LVL-03-04` | 3 | 3 | 36 | 9.0 min | `LVL-04-01`, `UNLOCK-06` Chapter 4, `RST-006`, `STB-018` | Expert three-stage lock. |
| `LVL-04-01` | 3 | 3 | 39 | 6.0 min | `LVL-04-02`, Fen page, `RST-007`, `STB-020` | Two machine ports. |
| `LVL-04-02` | 2 | 3 | 42 | 7.0 min | `LVL-04-03` | Two-channel parcel chain. |
| `LVL-04-03` | 3 | 3 | 45 | 9.5 min | `LVL-04-04` | Mastery remix. |
| `LVL-04-04` | 2 | 3 | 48 | 12.0 min | Ending `STB-024`, `RST-008`, `UNLOCK-08` Credits; Dreamkeeper if 48/48 | Spring Engine + Greatest Launch. |
| **Total** | **34 launches in canonical paths** | **48** | **48** | **~113.5 min levels + story/Journalling ≈ 2.5-4 h first run** | All 4 chapters, 8 restorations, 5 pages, 1 ending | No currency, no soft lock, no purchase gate. |

**Pacing checks:** every level is completable with any number of launches and Resets, so no level can soft-lock progression. A player who earns only Spark 1 on every level still finishes all 16 levels, unlocks all restorations, pages, story and ending with 16/48 Sparks; 48/48 is optional. Expected sessions: Day-1 first session 20-35 min reaches Chapter 2 start; returning Day-7 (expected 2-4 sessions) reaches Chapter 3-4; Day-30 is an optional completion/mastery checkpoint, not a gate or obligation. No time-based unlock, no clock manipulation surface, no negative balance or currency overflow exists.

## 4. Unlock schedule

`UNLOCK-*` rows describe what becomes available; none costs currency.

| Unlock ID | Feature / world / character / mode | Unlock condition | Exact level or cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNLOCK-01` | Dream Map + Dream Journal | Start New Journey / have any save; Journal accessible from Map; Pogo page open from start | Free; no currency | Menu "New Journey" / "Continue"; Map shows Chapter 1 and locked chapters; Journal shows 1/5 pages with Pogo | Autonomy and clear orientation. |
| `UNLOCK-02` | Chapter 2 — Beyond the Clouds (`LVL-02-01..04`) | Complete `LVL-01-04` (any Sparks) | Complete 4 Chapter 1 levels | Locked chapter tab with condition "Complete Chapter 1"; story tease `STB-006` | Goal gradient and anticipation. |
| `UNLOCK-03` | Pip Journal page | Complete `LVL-02-01` | Complete L05 (any Sparks) | Locked medallion silhouette + "Meet this friend in Chapter 2" (no spoilers) | Relatedness and keepsake motivation. |
| `UNLOCK-04` | Chapter 3 — The Lost Potential (`LVL-03-01..04`) | Complete `LVL-02-04` (any Sparks) | Complete Chapter 2 (L05-L08) | Locked chapter tab with condition "Complete Chapter 2"; `STB-012` teases below | Curiosity and midpoint pull. |
| `UNLOCK-05` | Odo Journal page + `RST-005` | Complete `LVL-03-02` | Complete L10 (any Sparks) | Locked Odo medallion + siphon-locked chapter silhouette | Relatedness and compassion. |
| `UNLOCK-06` | Chapter 4 — The Greatest Launch (`LVL-04-01..04`) | Complete `LVL-03-04` (any Sparks) | Complete Chapter 3 (L09-L12) | Locked chapter tab with condition "Complete Chapter 3"; `STB-018` teases engine path | Resolve and culmination. |
| `UNLOCK-07` | Dreamkeeper earned badge | Earn all 48 Sparks (3 on every level) — optional | No currency; 48/48 Sparks | Journal badge shows locked state with truthful count (e.g. 42/48) and chapters with missing Sparks | Long-horizon mastery, no pressure. |
| `UNLOCK-08` | Ending `STB-024`, `RST-008`, Credits prompt | Complete `LVL-04-04` (any Sparks) | Complete L16 | Finale banner and `STB-023` before level; no Spark gate | Warm closure and completion. |

**Day 1 / Day 7 / Day 30:** there are no daily timers or scheduled unlocks. In expected play (not a calendar gate), **Day 1** (first 20-35 min) reaches Chapter 2 start after `LVL-01-04`; **Day 7** (after 2-4 sessions) reaches Chapter 3-4 with several Journal pages/restorations; **Day 30** is only a possible point for a mastery player to earn the optional Dreamkeeper badge or replay for True Spring. Missing any number of days costs nothing and unlocks nothing less.

## 5. Collection and restoration tree

This is a fixed keepsake tree, not a spend/upgrade tree; every item has no cost and no trade-off beyond optional skill goals.

| Item ID | Keepsake | Pages / tiers | Prerequisite | Effect | Visible world change | Time to earn for a free player (`ASM`) |
|---|---|---|---|---|---|---|
| `JRN-01` | Pogo page | 1 page | Start New Journey | Pogo wants/flaw/change text; no gameplay effect | Pogo medallion lit in Journal | 0 min |
| `JRN-02` | Pip page | 1 page | Complete `LVL-02-01` | Pip's dream text + beat replay; `RST-002` | Cloud Nest overlay on Map | ~10-15 min |
| `JRN-03` | Sprig page | 1 page | Complete `LVL-02-03` | Sprig's dream text + beat replay; `RST-003` | Bridge Tree overlay on Map | ~20-25 min |
| `JRN-04` | Odo page | 1 page | Complete `LVL-03-02` | Odo's dream text + beat replay; `RST-005` | Heart-halo Odo overlay on Map | ~40-50 min |
| `JRN-05` | Fen page | 1 page | Complete `LVL-04-01` | Fen's dream text + beat replay; `RST-007` | Tinker's machine overlay on Map | ~60-75 min |
| `RST-001..008` | Restoration stamps | 8 stamps | Complete mapped levels (`LVL-01-04`, `02-01`, `02-03`, `02-04`, `03-02`, `03-04`, `04-01`, `04-04`) | Map/world keepsake; no gameplay stat change | Lamps/bell, Cloud Nest, Bridge Tree, Island Clockwork, Odo's heart, Archive Gate, Tinker's Machine, Greatest Launch | ~2.5-4 h full run |
| `CNT-01` | 48 Sparks | 48 badges (3 per level) | Per-level Spark conditions | Best-Spark display; Dreamkeeper at 48 | Spark badges on Map and Solved cards | Optional ~4-7 h with replays for mastery players |
| `CNT-04` | Dreamkeeper badge | 1 badge | 48/48 Sparks | Badge reveal on `SCR-DREAMKEEPER-01` only; no new level/currency | Earned medallion + restored montage in Journal | Optional post-completion |

**Restoration order:** `RST-001` (Ch1) → `RST-002`, `RST-003`, `RST-004` (Ch2) → `RST-005`, `RST-006` (Ch3) → `RST-007`, `RST-008` (Ch4). All are tracked in `seenRestorations`; the Dream Map chapter backdrop swaps after `RST-001`, `RST-004`, `RST-006`, `RST-008`.

## 6. Anti-exploit and integrity rules

- **No negative balances / overflow:** counters are capped integers (`Sparks` 0-48, pages 0-5, restorations 0-8, each level best Sparks 0-3); save loader clamps to valid ranges and flags tamper.
- **Double-reward prevention:** a level completion updates `bestSparks = max(old, new)` and `completed = true` idempotently; `RST-*` and `seenStoryBeats` are sets; re-triggering the same completion/first-view does not duplicate counters or replay rewards. Save is written after state commits.
- **Spark farming prevention:** `resets`/`autoRecalls` persist across Retry for the level entry until completion or re-entry from Map (`simulation.md` §4.7); Spark 2/3 require zero Resets/auto-recalls; worse replays never reduce best.
- **Device clock:** no timer, streak, daily reward, offline earning or expiry exists, so changing the system clock has no effect on any unlock or counter.
- **Save tamper:** save file has SHA-256 checksum, schema version, backup copy and optional snapshot hash tied to level definition hash; invalid data is rejected to backup/start-fresh recovery, never silently rewarded; no leaderboards or paid items exist to exploit.
- **Interrupted claim:** completion/save is atomic (temp → replace, backup). If the app is killed after the Solved card but before save flush, relaunch restores last valid save; completed level is not shown as saved until the write succeeds, and `SCR-SAVE-RECOVERY-01` offers Retry Save.
- **Dominant strategy / economy inflation:** N/A — no economy, upgrades or trade; every level has at least its canonical route and unlimited Resets; hints never auto-solve; no strategy can generate spendable value.
- **Save tampering detection response:** friendly `SCR-SAVE-RECOVERY-01`; no punitive language; player can load backup or start fresh after confirmation.

## 7. Simulator

**N/A — no economy or ads exist.** The Standard simulator rule applies only when an economy or ads are present; here progression is deterministic unlock + capped counters, verified by `TC-PROG-001`, `TC-PROG-002`, `TC-GP-015`, `TC-SAVE-005` and the package validator instead of a Monte Carlo economy simulator. No simulator run count or result is fabricated.

## 8. Psych Rationale and evidence strength

| Mechanic | Need served | Principle | Evidence strength | UX guardrail |
|---|---|---|---|---|
| Chapter unlock by completion | Competence, autonomy | Goal gradient / visible next step (`player-experience-principles.md`) | Limited / Heuristic | Locked tabs state the exact completion condition; no Spark gate, no timer. |
| Three-Spark badges | Competence, autonomy | Optional mastery, self-determination | Heuristic | Never required for progression or ending; exact conditions shown in Level Intro; worse replay never reduces best. |
| Five Journal pages | Relatedness, ownership | Narrative transportation / ownership | Heuristic | Locked pages hide spoilers; all pages non-missable (every level can be completed). |
| Eight restoration milestones | Ownership, closure | Peak-end / visible world change | Heuristic | Saved before animation; skippable; persists on Map. |
| Dreamkeeper badge | Completion | Long-horizon goal gradient | Limited | Locked state shows truthful remaining count; no popup pressure, no new content gate. |

## 9. Acceptance criteria

- [x] Every non-spendable counter has an ID, source, cap and test; no currency/shop/upgrade exists (`CNT-01..CNT-04`, `N/A — no currency`).
- [x] Whole-game balance table covers all 16 launch levels through the ending and shows 48 max Sparks, 5 pages, 8 restorations.
- [x] Free-player completion is verified: Spark 1 on every level finishes the whole game, including the ending; no purchase or paid help exists.
- [x] Negative balances, double claims, clock cheating and interrupted claims are handled by caps, idempotent sets, no-clock rules and atomic save.
- [x] Unlock schedule states Day 1, Day 7 and Day 30 as progress expectations with no time gates.
- [x] Simulator run count is `N/A — no economy or ads exist`; deterministic progression tests cover the logic.
- [x] Every progression mechanic has a Psych Rationale and evidence strength.
- [x] No progression rule violates `ethics.md` hard rules 1-5 (no paid randomness, gambling, false urgency, pay-to-win or paywalled completion).
- [x] **Compliance note:** progression design is complete at design level; runtime unlock/counter behaviour remains `HOLD — verification pending` until Unity tests run.
