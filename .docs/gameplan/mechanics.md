# Mechanics and Interaction — Springboard Challenge: The Little Thing That Could

Owner of player action, controls, rules, state transitions, objects, tutorial, hints and recovery. Level curve and content units live in `levels.md`; exact physics constants and update order live in `simulation.md`; feedback timings live in `reward-map.md` and `animation-audio.md`; screen layouts live in `screens-and-ui.md`.

## 1. Core loop and play layers

**Core loop (one line):** Read the room and dream goal → aim and hold Compress (preview arc) → release to launch → land, bounce or pass a relay → transfer CU into a port or place a Pocket Spring → watch gates, bridges, parcels, membranes and Dream Launches answer → reach the End Blossom or finish the dream → see exact Sparks and a story beat → next decision or clean stop.

```text
[Read goal + objects] -> [Aim + hold charge] -> [Release launch] -> [Flight / bounce / relay]
        ^                                                                     |
        |                                                                     v
[Story / restoration / next level] <- [Solved card + Sparks] <- [Goal check] <- [Port / cradle / End Blossom]
```

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1-3 s | Pleasant tactile control | Hold Compress, move aim, release; land or bounce | Squash/stretch, charge fill, dotted arc, launch streak, surface puff, sound and optional haptic | Competence, autonomy | Immediate causal feedback confirms control; limited/self-determination framing (Limited). |
| Level / round | 2-12 min | Complete one dream contraption | Chain launches, transfers, relays, placements and cradles | Relay pulses, port fills, gate/bridge motion, Dream Launch, Solved card with 3 Sparks | Competence, curiosity, relatedness | A clear goal with optional mastery supports flow and closure (Heuristic). |
| Session | 20-35 min | Finish 2-4 levels and a story/restoration beat, then stop | Choose next level or Map; adjust Settings | Saved progress, visible chapter change, Journal update, clean stop | Autonomy, calm | Finite sessions ending at closure support player control (Heuristic). |
| Daily | 1 day | N/A — no daily loop, streak, timer or notification exists by design | N/A | N/A | N/A | Not targeted; no daily obligation (DEC-011, DEC-016). |
| Long-term | 2.5-4 h | Complete all 16 levels, 8 restorations and 5 Journal pages; optionally earn 48 Sparks | Replay for par/no-Reset routes and read keepsakes | Dreamkeeper badge, restored world, credits, Journal | Completion, ownership, relatedness | Optional long-horizon mastery and keepsakes support ownership (Limited/Heuristic). |

**Second-by-second loop (0.1-3 s):** input held ≤100 ms → Pogo squashes and charge meter fills at 55 CU/s → aim dotted preview updates within the same frame → release → launch pose/streak within 40 ms → flight uses deterministic step → contact triggers surface/relay/port feedback on the same tick → flight ends anchored or bouncing.

**Minute-by-minute loop (2-12 min):** read the Dream Map/intro goal card → identify the next unmet condition (port, cradle, relay, End Blossom) → plan charge/angle/perch order → execute and watch cause-before-effect links → adjust or Reset freely → complete → read exact Spark result → read a two-line story beat → optionally watch a restoration.

**Session loop (20-35 min):** Main Menu/Continue → Dream Map → 2-4 levels with story/restoration beats → clean stop at Solved card or chapter close → settings/Journal if desired. No timed event, streak or daily gate exists.

**Natural stopping point:** every Solved card after "Progress saved"; every skippable story beat; every restoration card; every chapter close. The player can always quit safely from Pause; only the current unattempted/active attempt is discarded after confirmation.

## 2. Controls

Input is mapped as **intent** (aim, charge, release, cancel, transfer, place/retrieve, hint, reset, pause, UI navigation), never as raw device events. All aim angles are quantized to the 0.5-degree Q32.32 lookup grid in `simulation.md` so device parity is exact.

| Control ID | Action | Mouse + keyboard | Keyboard-only | Gamepad (XInput-compatible) | Tolerance / hit rule | Feedback | Edge case |
|---|---|---|---|---|---|---|---|
| `CTRL-01` | Aim direction | Move mouse pointer; reticle shows aim vector from Pogo | Arrow keys or WASD; hold Shift for 0.5-degree fine steps, otherwise continuous 4-degree/30 Hz steps | Right stick; hold LB for 0.5-degree fine steps | Aim clamped to 0-360°; 0.5° quantized; preview updates within 100 ms; dead zone 0.20 on stick | Reticle, dotted preview, `ANM-CH-001-aim`, `SFX-GP-001` aim tick | Input during flight only moves camera aim preview; it does not steer Pogo. Mouse leaving window pauses via focus loss. |
| `CTRL-02` | Compress / charge / launch | Hold LMB while anchored to charge; release LMB to launch | Hold Space while anchored; release Space to launch | Hold A/Cross while anchored; release A/Cross to launch | Charge 0-100 CU at 55 CU/s; release <5 CU cancels; ≥5 CU launches at `5.0 + 0.13×CU` m/s; hold at 100 CU caps | Pogo squash, meter fill, full-charge ping at 100, launch streak, `ANM-CH-001-charge-loop/launch`, `SFX-GP-002/003/004` | Pressing while airborne does nothing; focus loss pauses and preserves current CU; pause/resume does not auto-launch. |
| `CTRL-03` | Cancel charge | RMB while charging | Backspace while charging | B/Circle while charging | Cancels current charge immediately; release after cancel launches nothing | Pogo returns to idle, meter empties, `SFX-GP-005` soft sigh | If already <5 CU, cancel is a no-op; no cooldown. |
| `CTRL-04` | Transfer stored CU | Press E or click the HUD Transfer prompt when it is shown | E | X/Square | Allowed only when anchored at a listed contact perch of an Energy Port; sends 1-100 CU at 1:1; 350 ms latch per press | Pogo transfer pose, amber stream, port segment ticks, `SFX-GP-018/019`, `ANM-GP-015/016` | Rejected in flight or away from contact perch with reason text; port at full is no-op; does not launch Pogo. |
| `CTRL-05` | Place / retrieve Pocket Spring | Press F or click the HUD Place/Retrieve prompt when shown | F | Y/Triangle | Allowed only when anchored at a listed near perch of an empty/filled Setter Socket and kit cap allows placement; 350 ms latch | Socket/spring drop or lift, arrow lights, `SFX-GP-015/016`, `ANM-GP-023` | Attempt over kit cap or away from near perch is rejected with reason; retrieving an unused spring restores kit count; cannot place while in flight. |
| `CTRL-06` | Fine aim modifier | N/A — mouse is already continuous | Hold Shift while using arrow aim | Hold LB while using right stick | Changes aim step to 0.5° per tick; no effect on charge or physics | Reticle tick pitch becomes finer; small "fine" glyph beside aim reticle | Releasing the modifier keeps the current aim angle. |
| `CTRL-07` | Hint | Click HUD Hint icon | H | D-pad Up | Opens `SCR-HINT-01`; advances one tier per press with 250 ms debounce; never auto-applies | Hint panel, target ring, tier pill, `SFX-UI-003`, `ANM-UI-013-hint-open` | Pressing during flight queues panel until Pogo settles; Esc/B closes panel and restores focus. |
| `CTRL-08` | Reset attempt / Recoil | Click HUD Reset, then confirm on Recoil card, or hold R for 250 ms | Hold R for 250 ms | Hold Back/View for 250 ms | Shorter tap shows tooltip "Hold R to reset"; once triggered, opens `SCR-RECOIL-01` with Retry focused | `ANM-UI-014-recoil-in`, `SFX-GP-030` | Retry is debounced 300 ms; manual Reset never affects saved progress; Reset ignored during Dream Launch scripted payoff. |
| `CTRL-09` | Pause / Back | Esc or HUD Pause icon | Esc | Start/Menu | Opens `SCR-PAUSE-01` in gameplay; in menus Esc/B closes top overlay then returns parent | Pause panel, music duck −8 dB, `SFX-UI-012` | Focus loss auto-pauses; Back in gameplay never instantly discards progress. |
| `CTRL-10` | UI navigation | Mouse hover/click, wheel scroll | Arrows/WASD move focus, Enter/Space activate, Esc/Backspace back, Tab moves focus | D-pad/left stick focus, A/Cross activate, B/Circle back | 300 ms debounce on navigation/purchase-free confirm actions; visible focus ring; 48 px minimum target at 100% | Button state animations, focus ring, `SFX-UI-001/002` | Hold-repeat on lists after 400 ms; modal focus trap; rapid clicks fire once. |

**Visual/keyboard equivalence:** the same actions in `CTRL-01..10` appear in the `AST-UI-017` glyph sheet; `SCR-TUTORIAL-01` and `SCR-HINT-01` show the glyph for the active input device within 100 ms of switch. The pointer cursor changes via `AST-UI-040` (`default`, `aim`, `interact`).

## 3. Rules

### 3.1 Objective and win/lose

- **Objective:** satisfy every goal condition in the level's `spring-level/1` data. Conditions: `requiredPorts` all filled to `requiredCU`; `requiredCradles` all locked by their matching body; `requiredRelays` all triggered; if `requirePogoEnd` is true, Pogo must end at the End Blossom (`END` perch).
- **Win condition (exact):** after an operation resolves (launch landing/end, transfer, relay/cradle resolution, body settle), all goal conditions are true. The level completes once and `SCR-SOLVED-01` opens. Dream Launch/finale levels with no End Blossom complete when their final port fills; the completion event (Dream Launch, heart wake, restoration or finale) then plays.
- **Lose condition:** none. There is no health, timer, shot limit, currency loss or permanent failure. The Recoil card is a recovery/reset flow, not a fail screen.
- **Partial success:** every completed level earns Spark 1 regardless of Resets, player launch count or time. Spark 2 and Spark 3 are optional partial-mastery markers:
  - **Spark 1 — Kindled:** complete the goal.
  - **Spark 2 — Clean Flight:** complete with `resets == 0` AND `autoRecalls == 0` for the successful attempt.
  - **Spark 3 — True Spring:** Spark 2 conditions AND `playerLaunches <= parLaunches`.
- **No limits:** no time limit, no maximum launches, no energy budget, no lives. `parLaunches` is a target for Spark 3 only; alternative routes with more launches complete normally with Spark 1 and possibly Spark 2.
- **Boundary examples:** level with `parLaunches = 2`: (a) complete with 1 launch, 0 Resets → Sparks 1, 2, 3; (b) 2 launches, 0 Resets → Sparks 1, 2, 3; (c) 3 launches, 0 Resets → Sparks 1, 2; (d) 2 launches with 1 manual Reset or 1 auto-recall → Spark 1 only, because any Reset/auto-recall fails Spark 2 and therefore Spark 3; (e) 3 launches with 1 Reset → Spark 1 only. A worse replay never removes saved best Sparks.
- **Simultaneous win/lose resolution order:** completion is evaluated after each resolved operation, before Recoil evaluation; if both goal conditions and a Recoil trigger occur on the same tick, **completion wins** and no Recoil card opens.
- **No combo score:** relay chains affect feedback colour/pitch and world state only; there is no score multiplier, currency or chance reward.
- **Star/Spark display:** exact values come from saved state; counts are never rounded up or falsely labelled.

### 3.2 Charge, launch and aiming numbers

- Stored charge is `storedCU` in `[0,100]`. While Compress is held in READY state, `storedCU` increases at `55 CU/s` and clamps at 100. Charge gain is 0 inside an active Siphon Root radius (§4 `OBJ-015`).
- Release with `storedCU < 5`: cancels (no launch, stored CU becomes 0 after a 180 ms vent animation).
- Release with `5 <= storedCU <= 100`: launch speed `v = 5.0 + 0.13 × storedCU` m/s (5.65-18.0 m/s) at aim angle `theta`, where `theta` is the quantized 0.5-degree aim direction; stored CU becomes 0 on launch.
- Global speed cap: 22.0 m/s; applied after any surface boost.
- Launch only from anchored rest; no mid-air charging or steering. After a launch Pogo is in flight until he anchors on a walkable solid top, Still Amber pad, named start perch or End Blossom, or the attempt ends.
- Aim preview: dotted predicted path from Pogo's centre using the same `SpringCore2D` step; standard setting stops at the first solid or elastic collision; Extended Arc Preview stops after the first elastic bounce (two arcs) and is available to all players with no Spark effect. The preview is a prediction only; physics is authoritative.
- Socket launches (placed Pocket Spring) use the socket's authored fixed angle/speed and do not read Pogo's stored CU; they do not increment `playerLaunches`.

### 3.3 Energy Ports and transfer

- An Energy Port has `requiredCU` (80/100/150/200/300 in launch levels), `contactPerches`, and `onFill` actions (`open_gate`, `dream_launch`, `heart_lobe`, `finale`).
- While Pogo is anchored (not in flight) at a listed contact perch and the port is not full, pressing Transfer sends `amount = min(storedCU, 100, requiredCU - filledCU)` CU at 1:1: `filledCU += amount`, `storedCU -= amount`. If Pogo has 0 CU, Transfer shows "Charge first" and sends nothing.
- Port fill is integer CU and never exceeds `requiredCU`: the transferred amount is capped at the port's remaining capacity, so any excess stays in Pogo. On the press that reaches `requiredCU`, each `onFill` action resolves exactly once and cannot retrigger in the same attempt.
- The 350 ms latch blocks repeat presses faster than 350 ms; a held prompt does not auto-repeat at launch (each press is intentional). Transfer never works in flight.
- On Reset/Recoil, all port fills, gate/bridge states, relay/channel states, placed springs, bodies, cradles and siphons return to level start; Pogo returns to `START` anchored with 0 CU.

### 3.4 Pocket Springs and Setter Sockets

- Each level sets `setterKits` 0-2. A Pocket Spring may be placed in an empty Setter Socket only while Pogo is anchored at that socket's listed `nearPerches` and `placedCount < setterKits`; pressing Place consumes one kit and marks that socket filled.
- Retrieving is allowed only while anchored at a near perch of a filled socket; it frees the socket and restores one kit. Retrieval is not allowed once a body/Pogo is currently being launched by that socket (next tick after settle is fine).
- A placed socket launches Pogo or a movable body that lands on its pad along the socket's fixed `launchAngleDeg` and `launchSpeed` (levels use 9.5-14.5 m/s, 38-50°) regardless of incoming speed; it cannot be re-aimed by the player.
- Socket launch does not count as a player-initiated compression launch for Spark 3; it does count as continuous flight for that launch. Pogo may chain from a socket bounce into a relay or End Blossom in the same flight.

### 3.5 Relay Channels, movable bodies and cradles

- There are three channels: **A** coral + triangle, **B** violet + star, **C** teal + circle. Each channel can activate **at most once per attempt**. The first armed Relay Switch entered by Pogo or a movable body with speed `>= 1.5 m/s` at the tick of overlap activates its channel; a second switch on an active channel becomes spent without refiring.
- Relay radius is 0.38 m from its centre; relays do not collide physically. Trigger check uses the moving body's centre distance and total speed at the tick.
- When a channel activates, every linked receiver resolves once in listed order: `open_gate` (gate leaf becomes passable), `extend_bridge` (bridge rectangle becomes solid), `activate_membrane` (Dream Membrane pad becomes elastic), `deactivate_siphon` (Siphon Root stops suppressing charge), `launch_body` (the linked body, if resting, leaves its home spring at the receiver's authored speed/angle and becomes flying).
- A movable body is always one of `bell_clapper`, `seed_parcel`, `gear_parcel` or equivalent visual kind with radius 0.25 m. It obeys the same gravity and surface profiles as Pogo, cannot charge or transfer, and triggers armed relays whenever its speed ≥1.5 m/s on overlap.
- A body can be launched only from rest; attempting to launch a flying or locked body is a no-op with no error flash. A body locks only into a cradle whose `matchesBody` equals its ID while the body is flying; on lock, the body enters `LOCKED`, leaves physics, and never relaunches in that attempt. A non-matching cradle does nothing.
- Cradles are round cups (radius 0.55 m). Entry is checked when the body's centre is within the radius while flying; locking resolves once with check-seal feedback.

### 3.6 Siphon Roots

- A Siphon Root has a centre, radius (2.0-2.4 m in launch levels), `initiallyActive: true` and `deactivatedByChannel`.
- While active, if Pogo's centre is inside the radius, charge gain from Compress is **0 CU/s** and the charge meter shows a lock icon plus the word **Siphoned**; outside the radius Charging works normally. Siphon Roots do not reduce stored CU, health, progress or port fill, and there is no timer or damage.
- When the linked channel's `deactivate_siphon` receiver fires, the root becomes inactive for the attempt; charging inside its former radius works from the next tick. Reset restores the root to active.
- If Pogo attempts to charge inside an active root, the HUD/feedback explains the rule immediately (lock icon, text, hum, wisps, soft `SFX-GP-023`) and the tutorial/hint line for LVL-03-01 names it.

### 3.7 Surfaces, elastic rules and speed cap

Exact formulas live in `simulation.md` section 3; player-facing identities:

| Surface | Visual identity and pattern | Behaviour for Pogo | Behaviour for movable bodies | First level |
|---|---|---|---|---|
| Bounce Moss | Bright leaf-green pad, cream chevrons | Elastic bounce e=0.95, tangent preserved; never anchors | Elastic bounce e=0.95 | `LVL-01-01` workshop rails (solid pads), formal pad `LVL-02-02` |
| Cloud Puff | Cream cloud lobes, sky wave, up-arrow | Elastic bounce e=1.00 + 2.0 m/s along normal | Same | `LVL-02-02` |
| Still Amber | Honey-amber honeycomb, anchor mark | Stops Pogo and anchors him so he can charge; e=0 | Stops body (rests) | `LVL-02-02` |
| Resonant Gel | Violet jelly ramp, ripple bands, double arrow | Elastic bounce e=1.08 + 1.5 m/s along normal | Same | `LVL-03-03` |
| Dream Membrane | Dormant: dashed outline, closed-eye; Active: violet-sky wave, open-eye, launch chevrons | Dormant: no collision; Active: e=1.05 + 6.0 m/s along normal | Same when active | `LVL-02-04` (wake via Relay B), `LVL-04-04` |

- Solid wood/stone platforms: top faces are walkable anchors; side faces reflect weakly (e=0.18) and slide; bottom faces are ceilings. Pogo anchors when grounded on a top face and his normal speed after collision is below 0.8 m/s.
- Global speed cap 22.0 m/s applies after any surface normal boost; speeds are clamped along the velocity vector.
- All surfaces are deterministic; no random bounce, friction noise or chance-based bonus exists.

### 3.8 State machine

| State | Entry condition | Allowed actions | Exit / event |
|---|---|---|---|
| `READY` | Level starts; Pogo anchors after flight; Recoil Retry; Pause Resume | Aim, begin Compress (`CHARGING`), Transfer if at contact perch, Place/Retrieve if at near perch, Hint, Reset, Pause | `CHARGING`, `SOLVED`, `RECOIL`, `PAUSED` |
| `CHARGING` | Compress begins while anchored and charge gain >0 or storedCU >0 | Aim, release (launch), Cancel, Pause | Release >=5 CU → `FLIGHT`; release <5 or Cancel → `READY`; Siphon inside ring means storedCU stays 0 but state remains `CHARGING` until release/cancel |
| `FLIGHT` | Player launch, socket bounce, or body/parcel flight active | Pause, Hint (queued), Reset; no steering/charging/transfer/place | Anchor/land → `READY` unless goal completes; `end_at`/goal → `SOLVED`; out-of-bounds/stuck/8 s → `RECOIL` |
| `DREAM_LAUNCH` | Dream-port onFill or heart/finale completion | Skip (story/restoration skip) only; no physics inputs | Script completes → `STORY`/`RESTORE`/`SOLVED`; state saved before animation |
| `STORY` | Story beat opens | Advance, Skip, Pause (not available during beat; skip first) | `CINEMATIC_DONE` → next beat, restoration, or `READY`/`SOLVED` |
| `RESTORE` | Restoration milestone begins | Skip | `RESTORE_DONE` → `STORY` or `SOLVED`/`READY`; saved before animation |
| `SOLVED` | Goal conditions true | Continue (next level), Revisit/Map, Journal, Pause disabled; `S` skip to settled | `SOLVED_CLOSED` → `READY` next level or Map |
| `RECOIL` | Out-of-bounds, stuck, manual reset | Retry (primary), Hint, Map/Quit with confirm | `RETRY` resets attempt → `READY`; `HINT_OPEN` → `RECOIL`; `QUIT_CONFIRM` → Map |
| `PAUSED` | Pause pressed/focus loss | Resume, Reset Attempt, Hint, Settings, Journal, Quit to Map (confirm if attempt changed) | Resume → previous state; Reset → `RECOIL`; Quit → Map |

**Transition rules:** a state-changing event resolves once per tick in fixed order (`SYS-004` → `SYS-009`); goal check precedes Recoil; Pause does not change physics state; focus loss enters Pause and mutes audio; Pause during flight is allowed and preserves exact flight state; Story/Restore always save before animation.

### 3.9 Edge cases

- **Zero stored CU:** Compress begins charging from 0; Transfer shows "Charge first"; no launch can occur from 0 CU.
- **Rapid tap/release:** release below 5 CU cancels; repeated launch input cannot produce more than one launch per anchored cycle.
- **Full port or full socket:** pressing Transfer/Place gives a clear no-op reason and consumes nothing.
- **Active Siphon inside radius:** charge remains 0; release cancels; UI explains "Siphoned"; no soft lock because Reset is always free and hint Tier 1 names the rule.
- **Dormant Dream Membrane:** treated as absent for collision; Pogo passes through; stage hint/intro identifies channel B/A and says it must wake first.
- **Multiple relays on one channel / receiver order:** channel fires once; receivers resolve in listed order; later relay switches are spent; elapsed real time never changes this.
- **Body leaves bounds or never reaches cradle:** body flight times out at 8.0 s or out-of-bounds, then despawns softly? A lost body would soft-lock a level that needs its cradle. Recovery: body out-of-bounds/stuck after 8 s plays gentle swirl, returns to its home spring and the channel remains spent; **but** goal requires cradle, so the level would soft-lock; therefore the player must Reset. To avoid a silent soft-lock, the HUD objective strip shows "Cradle missing — Reset to recall parcel" and Hint Tier 1 says "Reset to bring the parcel home." Reset restores everything. No lost save data. This is an intended puzzle reset, not a fail state. The Recoil card can also open automatically when a required body is unrecoverable, with Retry primary.
- **Rapid Pause/Resume during charge:** charge is paused, not auto-released; resume returns to `CHARGING` with exact CU; focus loss pauses.
- **Pause/Quit during attempt:** confirmation states "Current attempt will restart from the last saved perch"; completed progress remains.
- **App killed during flight:** last READY snapshot restored; no mid-flight save.
- **Long translated text / 150% text:** affects UI only; gameplay hitboxes remain at least 48 px targets; no control clipped.
- **Dream Launch + Reset:** Reset input is disabled for the 1.4-1.8 s scripted arc; no failure or skip conflict.
- **Two players?** Single-player only; no network or shared state.

## 4. Objects, obstacles, collectibles and power-ups

| Object ID | Name | Category | First level | Behaviour and states | Physics / state values | Counter-play / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Pogo | Player body | `LVL-01-01` | Anchored, charging, flying, bouncing, transferring, happy, soft-concern, celebrating; stores 0-100 CU | Radius 0.28 m; launch 5.65-18.0 m/s; speed cap 22.0 m/s; charge 55 CU/s | Cannot steer mid-air; charge only while anchored; Cancel/Reset always available | Competence and autonomy through direct control | `ANM-CH-001-*`; `SFX-CHAR-001..004`, `SFX-GP-002/003/004/005/029` |
| `OBJ-002` | Bounce Moss | Elastic surface | Workshop rails; formal pad `LVL-02-02` | Idle/squash; bounces Pogo or parcel | e=0.95, tangent retention 1.00; no boost; never anchors | Not a resting place; land on solid/amber to charge | Material literacy and curiosity | `ANM-GP-003/004`; `SFX-GP-006`; `AST-GP-004` |
| `OBJ-003` | Cloud Puff | Elastic surface | `LVL-02-02` | Idle/poof; adds lift along normal | e=1.00, +2.0 m/s normal; cap 22.0 | Only adds modest lift; does not anchor | Discovery of readable material rules | `ANM-GP-005/006`; `SFX-GP-007`; `AST-GP-005` |
| `OBJ-004` | Still Amber | Anchor surface | `LVL-02-02` | Idle/catch; stops Pogo and anchors him | e=0; stops both Pogo and parcels; Pogo anchored | Stops momentum, so choose landing intentionally | Contrast and relief; enables re-charging | `ANM-GP-007/008`; `SFX-GP-008`; `AST-GP-006` |
| `OBJ-005` | Resonant Gel | Elastic surface | `LVL-03-03` | Idle/ring; stronger normal boost | e=1.08, +1.5 m/s normal; cap 22.0 | Stronger than moss/cloud but still below membrane; requires aim | Mastery of surface identity | `ANM-GP-009/010`; `SFX-GP-009`; `AST-GP-007` |
| `OBJ-006` | Dream Membrane | Gated elastic surface | `LVL-02-04` | Dormant (no collision) / active (elastic); wakes only via linked channel | e=1.05, +6.0 m/s normal when active; cap 22.0 | Must trigger the linked relay before landing on it | Insight: cause then ride the consequence | `ANM-GP-011/012/013`; `SFX-GP-010/025`; `AST-GP-008` |
| `OBJ-007` | Energy Port — Dream Bulb | Energy port | `LVL-01-02` | Empty/partial/full; receives CU from contact perch; fires onFill once | requiredCU 80/100/200/300 per level; transfer 1-100 CU per press; latch 350 ms | Must be anchored at contact perch; no in-flight transfer | Relatedness and competence; visible giving | `ANM-GP-014/015/016`; `SFX-GP-018/019`; `AST-GP-009` |
| `OBJ-008` | Energy Port — Heart Spring Lobe | Energy port (paired) | `LVL-03-02` | Left/right 150 CU lobes; each under a Siphon Root and Relay | requiredCU 150 each; both required to wake Odo | Two different relay channels and contact perches required | Relatedness; care for the sleeping giant | `ANM-GP-010`; `SFX-GP-018/019`; `AST-GP-010` |
| `OBJ-009` | Energy Port — Spring Engine Core | Energy port (finale) | `LVL-04-04` | Three 100 CU segments; filling all triggers finale | requiredCU 300; contact PERCH-ENGINE | Long fill requires three intentional Transfer presses after routing | Ownership and shared payoff | `ANM-GP-032`; `SFX-GP-028`; `AST-GP-011` |
| `OBJ-010` | Relay Switch | Relay trigger | `LVL-01-04` | Armed / spent; channel A/B/C shape+colour; triggers once per channel | Radius 0.38 m; speed threshold 1.5 m/s; one-shot channel | Can be triggered by Pogo or a parcel; spent after channel fires | Curiosity, planning, multi-launch mastery | `ANM-GP-017..021`; `SFX-GP-011..014`; `AST-GP-012` |
| `OBJ-011` | Relay Launcher | Spring mount | `LVL-01-04` | Holds a movable parcel on its home spring; fires when linked channel activates | Authored launch speed 9.0-13.5 m/s at angle 45-70°; body must be resting | Only receiver-specific body launches; relaying wrong body wastes channel for attempt | Insight and mechanical delight | `ANM-GP-022`; `SFX-GP-022`; `AST-GP-013` |
| `OBJ-012` | Setter Socket + Pocket Spring | Placement pair | `LVL-01-03` | Socket empty/filled; Pocket Spring carried/placed/retrieved; fixed launch vector | setterKits 0-2; socket radius 0.60 m; launch 9.5-14.5 m/s at 38-50°; no player launch counted | Place only at near perch; cap 2; retrieve unused freely | Autonomy and route ownership | `ANM-GP-023/024`; `SFX-GP-015/016/017`; `AST-GP-014/015` |
| `OBJ-013` | Movable Parcel | Movable body | `LVL-01-04` | Bell Clapper / Seed Parcel / Gear Parcel; resting → flying → locked | Radius 0.25 m; same surfaces; launches only from rest; 8.0 s flight cap | No charging; wrong cradle does not lock; Reset recalls it | Physical puzzle agency and spectacle | `ANM-GP-026`; `SFX-GP-022`; `AST-GP-016` |
| `OBJ-014` | Impact Cradle | Goal receiver | `LVL-01-04` | Empty/locked; snaps matching flying body into LOCKED | Radius 0.55 m; matching body only; locks once | Requires matching body while flying; failed shot can be Reset | Closure and clear cause/effect | `ANM-GP-025`; `SFX-GP-021`; `AST-GP-017` |
| `OBJ-015` | Siphon Root | Suppression zone | `LVL-03-01` | Active/dormant; suppresses charge gain inside radius; relay switches off | Radius 2.0-2.4 m; charge gain 0 inside active radius; no damage/CU loss; no timer | Hit linked relay to switch off; charge outside; free Reset | Calm problem-solving; theme of lost potential | `ANM-GP-027/028`; `SFX-GP-023/024`; `AST-GP-018` |
| `OBJ-016` | Launch Gate | Gate | `LVL-01-02` | Closed/open; blocks until linked port fills or channel fires | Rect collider from level data; passable once open; restore closed on Reset | Plan route through gate after its port/channel | Cause-and-effect clarity | `ANM-GP-029`; `SFX-GP-025`; `AST-GP-019` |
| `OBJ-017` | Dream Bridge | Extendable platform | `LVL-02-04` | Retracted/extended; becomes solid when Channel B fires | Authored rect collider; once extended stays in attempt; Reset retracts | No collision while retracted; tied to its relay channel | World visibly answers the push | `ANM-GP-030`; `SFX-GP-026`; `AST-GP-020` |
| `OBJ-018` | End Blossom | Goal marker | `LVL-01-01` | Idle/ready; completes level when required conditions true and Pogo ends there | Named `END` perch radius 0.60 m; goal check after landing; completion beats Recoil | Only a goal when other required conditions are met | Closure and warm visual destination | `ANM-GP-002`; `SFX-GP-019`; `AST-GP-001` |

**No collectibles or power-ups:** there are no coins, keys, boosts, consumables, upgrades or shop items. Sparks, Journal pages and restorations are non-spendable progression/keepsake badges tracked by `SYS-013` and documented in `economy.md`. `N/A — no power-up system exists; all tools are deterministic level objects.`

## 5. Physics and determinism plan (summary)

The owning specification is `simulation.md`; the short plan:

- Fixed 120 Hz step; 64-bit Q32.32 integer position/velocity; gravity 16.0 m/s² downward; Pogo radius 0.28 m; movable body radius 0.25 m; max active dynamic bodies = 2 (Pogo + at most one movable parcel per level); speed cap 22.0 m/s.
- Collision uses swept-circle vs axis-aligned rectangle and one-sided elastic segment; contacts resolved in stable order: solids → pads → gates/bridges → perches/ports/relays/cradles triggers; overlap tie-breaks by smallest time-of-impact then lowest stable entity index.
- Aim angle is quantized to 0.5° using a precomputed Q32.32 sine/cosine table; launch velocity is computed in integer math.
- Determinism is proven by 100 repeated canonical replays on at least two hardware classes and two render caps producing identical state hashes and rest perches (`TC-GP-021`). Unity Rigidbody physics never determines gameplay outcomes.
- Settled/anchored detection: on top-walkable surface with normal speed below 0.8 m/s; still bodies with speed <0.10 m/s for 0.75 s enter a `STUCK` result; flight longer than 8.0 s or outside bounds enters Recoil; Dream Launch arcs are scripted and exempt.
- Low FPS / render cap: simulation steps are fixed; rendering interpolates for display only. App resume restores exact snapshot state; mid-flight application kill restores last READY snapshot.
- Pooling: Pogo and bodies are persistent objects per level; VFX/particles pool with cap 220; no gameplay body is instantiated/destroyed during a step.

## 6. Tutorial and onboarding

**Principles:** learn by doing, one idea at a time, safe practice, no timer, no punishment, no ads, always skippable and replayable. Tutorial prompts live on `SCR-TUTORIAL-01` (a small non-blocking card at the top-centre with a hand/arrow highlight and the active device glyph). Returning players with `tutorial-complete` skip the early prompts by default; Settings → Replay Tutorial re-enables them without touching progress.

| Level | Prompt(s) — exact short copy | One idea taught | Safe practice moment | Exit condition | Accessibility variants |
|---|---|---|---|---|---|
| `LVL-01-01` | 1) "Hold [LMB / Space / A] to compress Pogo." 2) "Move the pointer / right stick to aim. Gold dots show your path." 3) "Release to launch. Land on the glowing perch." | Compression -> aim -> release -> anchor | Wide start floor and doorway; End Blossom visible | Pogo anchored at `PERCH-02` then reaches `END`; Skip marks tutorial complete | Large text 150%, captions, sound-off (meter + arc + text), reduced motion (static hand/highlight), keyboard/gamepad glyphs |
| `LVL-01-02` | 1) "This Dream Bulb is an Energy Port. Hold [LMB / Space / A] to charge, then press [E / X]." 2) "The gate is open! Charge, aim through the doorway and release." | Charge + Transfer 1:1; port opens a gate | Start perch already in contact with port; no timer | Port fills 100/100 and Pogo reaches `END`; Skip available | Port ring + text "Fill 100 CU", sound-off tick + stream, reduced static |
| `LVL-01-03` | 1) "Land at the Setter Post, then press [F / Y] to place your Pocket Spring." 2) "Hop onto the spring. Its arrow shows where it will launch you." | Placement choice and fixed-vector socket launch | No penalty for placing/retrieving; kit count visible | Socket filled and Pogo ends at `END` after riding it | Arrow direction text, sound-off glowing arrow + ring, reduced static |
| `LVL-01-04` | 1) "The coral triangle bud is a Relay. Passing through it wakes the Bell Clapper spring." 2) "Launch through the Relay, then land on the middle shelf." | One launch triggers a linked spring elsewhere | Bell Clapper cannot miss its cradle in this level; Retry free | `REL-A1` triggered, `CRADLE-01` locked, Pogo ends at `END` | Relay shape + label "Channel A", cradle check icon, sound-off link line + caption |
| `LVL-02-01` | On approaching Spring Heart: "Fill Pip's Spring Heart to send her to the Cloud Nest. [E / X] Transfer." | Dream Launch as safe payoff | Scripted arc cannot fail; no input needed | `PORT-PIP` fills 100/100 and RST-002 plays | Caption + arc line, reduced static launch pose, glyph sheet |
| `LVL-02-02` | First landing on Cloud Puff: "Cloud Puff adds a little lift. Sticky amber stops you so you can charge again." | Surface identity: lift vs anchor | First pad is wide; no fail state | Pogo anchors on Still Amber and reaches `END` | Pattern + icon + text legend; sound-off surface names; reduced static |
| `LVL-02-03` | On first contact: "This Dream Planter needs 200 CU. Fill it from both garden perches." | Multi-contact 200 CU port | Partial 100/200 fill stays lit; can travel between perches | Both 100 CU transfers complete `PORT-SPRIG` | Two-ring count text, sound-off 100/200 + 200/200, static |
| `LVL-02-04` | At start: "Relay B wakes Dream Membranes and grows the flower bridge. Pass through the violet star bud first." | Membrane gated by channel | Relay is before the membrane on the intended arc; Reset free | REL-B1 triggers, membrane active; Pogo ends at `END` | Star shape + label "Channel B", dormant/active eye icon + text, reduced static |
| `LVL-03-01` | At first Siphon ring: "A Siphon Root blocks charging inside its ring. Hit the coral triangle Relay to switch it off." | Siphon suppression and relay release | Relay is on the first intended arc; no damage if charged inside | REL-A1 fires, siphon off, port fills, Pogo reaches `END` | Lock icon + "Siphoned" text, sound-off hum substitute, reduced static ring |
| `LVL-03-02` | At Odo: "Each heart lobe has its own Siphon Root and Relay. Free the left, then the right." | Two-channel pairing and two-lobe goal | Each lobe keeps its fill; retry free | Both 150 CU lobes filled and Odo wakes | Per-lobe labels, lock icons, shapes A/B, sound-off fill text, static wake pose |

Tutorial wrong-input rule: any incompatible action (for example, pressing Transfer while not at a contact perch, or pressing Launch during flight) shows `ANM-TUT-005-wrong-input-nudge` with the expected control for 1200 ms and plays `SFX-UI-014`; it never scolds, deducts anything or hides Skip. Tutorial content is ad-free.

## 7. Hints, undo and assist

- **Button and placement:** HUD Hint icon (`AST-UI-036`) at top-right; press `H` / D-pad Up or click. Opens `SCR-HINT-01` without pausing physics during READY (the panel overlays, game waits for close).
- **Three free tiers, unlimited, no cost:**
  - **Tier 1 — Goal clue:** names the next unfinished verb and object ("Switch off the Siphon Root with Relay A", "Fill the Gear Port").
  - **Tier 2 — Target/perch clue:** names the exact target/perch/socket and, if relevant, the required CU or channel ("Land at PERCH-02, then press E to send 100 CU to PORT-01").
  - **Tier 3 — Ghost arc:** shows the next canonical operation's charge CU and aim angle for 2.5 s as a translucent ghost arc/preview, or highlights the exact perch/port for transfer/placement ops. It never auto-applies.
- **Source of truth:** hints are generated from `canonicalSolution` in the same `spring-level/1` data used by `tools/verify_level_solutions.py`; `TC-LVL-005` proves the ghost matches the canonical next operation. If the player's current state diverges from the canonical prefix, hints first say "Reset to line up the next step" with a Reset button; the canonical hint never references absent objects.
- **No penalty:** using hints never changes Sparks, par, saved best or ending access.
- **Auto-assist:** after 3 Resets on the same level (manual or auto-recall; tracked per level per attempt session), the Recoil card includes a quiet secondary line "Need a nudge? Open a free hint" with a Hint button once per visit; no modal pops automatically, no nagging, declining does nothing further. There is no paid hint, rewarded ad or purchase path anywhere.
- **Undo:** there is no rewind stack. Reset/Retry is the undo: it restores the entire attempt in under 1 second; placed springs can be retrieved individually while anchored at a near perch. Completed progress is never undone by Reset.

## 8. Failure and recovery

- **Triggers:** Pogo centre leaves bounds (`x < -0.8`, `x > 22.8`, `y < -1.0` or `y > 13.6`); Pogo speed `< 0.10 m/s` for `0.75 s` without being anchored; manual Reset `CTRL-08`; or a required movable body becomes unrecoverable (out of bounds, stuck 0.75 s, or flight exceeds 8.0 s) → Recoil card opens with the specific line "The parcel slipped away — Retry brings it home."
- **Recoil card (`SCR-RECOIL-01`):** calm cushion icon `AST-UI-030`, headline "Off the path — ready to spring again?", primary **Retry** focused, secondary **Free Hint**, tertiary **Map**; no red flash, buzzer, ad or purchase prompt. Opening auto-pauses the simulation.
- **Restart target:** Retry/reset restores a playable attempt in **under 1 second** from activation (target 0.8 s on low-end desktop). It resets Pogo to `START` anchored with 0 CU and restores ports, gates, bridges, relays, channels, sockets, bodies, cradles and siphons to level data.
- **No data loss:** completed levels, best Sparks, story flags, restorations, Journal pages, tutorial flags and settings persist through every Recoil/reset.
- **Dream Launch exception:** Reset/Recoil detection is disabled during the 1.2-1.8 s scripted Dream Launch arc; the arc cannot fail and always resolves to arrival.
- **Near-miss feedback:** none exists. The Solved card reports exact `playerLaunches`, `resets`, `autoRecalls` and Spark conditions from saved state; the Recoil card states only true facts.
- **Pause/quit:** Pause during flight preserves exact state; Quit to Map/Desktop shows confirmation when the current attempt has changed; saved progress is kept. Focus loss auto-pauses and mutes audio; app kill restores last READY snapshot.
- **Reset restore timing:** fade/swirl 260 ms + state rebuild ≤300 ms + focus 80 ms = target ≤0.8 s; input is accepted as soon as READY.

## 9. Mechanic list and Psych Rationale

| Mechanic ID | Name | Description and rules | Introduced level | Mastery arc (first learn → practice → expert) | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Compression and directional launch | Hold to store 0-100 CU at 55 CU/s; aim with preview; release 5-100 CU to launch at `5 + 0.13×CU`; cancel free; no steering in flight | `LVL-01-01` | Aim+launch on flat floor → choose arc through doorway/upper shelf → use partial charge for precise landings and chain into surfaces/relays | **Competence + autonomy**; direct causal control and choice of angle/power (Heuristic) | Hold-release imprecision (RSK-001): 100 ms preview, optional extended preview, fine aim, no timer. |
| `MECH-002` | Elastic surfaces | Bounce Moss/Cloud Puff/Resonant Gel/Dream Membrane reflect with distinct restitution and normal boosts; Still Amber stops/anchors | `LVL-02-02`, `LVL-02-04`, `LVL-03-03` | Learn moss/cloud/amber contrast → use gel ramp for stronger arc → ride activated membrane for big launch | **Curiosity + competence**; predictable material identities reward reading (Limited) | Colour-only confusion (RSK-008): patterns, icons, distinct VFX/SFX and legend prompts. |
| `MECH-003` | Material identity and readability | Every surface has a distinct silhouette, pattern, impact VFX, sound and colourblind overlay | `LVL-02-02` | Recognise at a glance → predict landing/anchor → plan boosted routes | **Competence**; reduced uncertainty supports flow (Heuristic) | Overlapping colours: shape/pattern priority; colourblind simulation tests. |
| `MECH-004` | Energy transfer and ports | Anchored at contact perch, Transfer 1-100 CU at 1:1 with 350 ms latch; ports fill and fire once at required CU | `LVL-01-02` | Fill a 100 CU bulb → split a 200 CU planter across two perches → fill 150/300 CU lobes/core with multiple presses | **Relatedness + competence**; giving energy makes the world and characters respond (Limited) | Repetitive presses for 300 CU: each 10 CU tick and visible segment count; hold-to-fill considered only via DEC if playtest shows fatigue. |
| `MECH-005` | Relay channels | A/B/C one-shot channels triggered at ≥1.5 m/s; receivers open gates, extend bridges, launch bodies, switch off siphons, activate membranes | `LVL-01-04` | Hit one relay to launch clapper → hit relay in a flight and land on shelf → chain parcel through second relay for two receivers | **Autonomy + curiosity**; planning one trajectory that wakes several systems feels expressive (Limited) | Comprehension (RSK-002): consistent colour+shape grammar, link lines, one idea per level, Tier 2 hints. |
| `MECH-006` | Dream Launches | Filling a dream port launches Pip/Sprig/Odo on a safe scripted arc to their dream; cannot miss/fail; skip available | `LVL-02-01` | See Pip launched → help Sprig bridge two islands → wake Odo with two heart lobes | **Relatedness**; the character's own spring carries them to a place they gave up on (Heuristic) | Loss of agency during script: short 1.2-1.8 s arc, skippable, clear who/what/where; story beat follows. |
| `MECH-007` | Movable bodies and cradles | Bodies rest/launch/fly/lock under same physics; launch only from rest via relay; lock only in matching cradle while flying | `LVL-01-04` | Clapper drops into cradle → Gear Parcel crosses two relays → final engine parcel chain inside finale | **Competence + insight**; seeing a moving object carry a plan into a second relay is a strong "aha" (Heuristic) | Lost body soft-lock: HUD message + Hint Tier 1 + Recoil auto-offer + free Reset; body flight capped 8 s. |
| `MECH-008` | Pocket Spring placement | Place up to `setterKits` springs at near-perch sockets; fixed launch vector; retrieve unused; socket launch not counted as player launch | `LVL-01-03` | Place one spring to cross gap → place on far platform as final launch → choose between sockets under kit limit | **Autonomy**; the player literally shapes the route and sees their placed spring used (Limited) | Wrong placement frustration: free retrieve, clear arrow, invalid reason text, Reset free. |
| `MECH-009` | Siphon Roots | Active root sets charge gain to 0 inside its radius; linked relay switches it off; no damage/timer/stored-CU loss | `LVL-03-01` | Encounter lock inside ring → hit relay first then land/charge → manage two siphons and two lobes | **Calm + competence**; removing a friction source with a clear rule restores agency without pressure (Limited) | Feels like bug (RSK-016): lock icon + "Siphoned" + hum + wisps + Tier 1 hint + tutorial copy. |
| `MECH-010` | Goals, par and Sparks | Complete required ports/cradles/relays/End Blossom; Sparks = complete (1), zero Resets (2), zero Resets + launches ≤ par (3); completion beats Recoil | `LVL-01-01` | Finish any route → finish without Resets → finish within par for True Spring | **Competence + autonomy**; optional mastery goals support pride without forcing one solution (Heuristic) | Over-focus on 3 Sparks: no UI nagging, no fail for fewer Sparks, “True Spring” never gates content. |
| `MECH-011` | Tutorial, hints and kind recovery | One-idea prompts, 3 free hint tiers from canonical data, Recoil card with Retry primary and free Hint, 3-Reset quiet assist offer | `LVL-01-01` | Follow prompts → ask for a nudge → use ghost arc → play independently | **Competence + calm**; scaffolding and kind recovery lower shame and support learning (Limited) | Hint dependency: hints never auto-apply and keep last tier user-controlled; no paid shortcut exists. |

## 10. Prototype acceptance criteria

- [x] Core mechanic is explainable simply and playable in the greybox: hold to compress, aim, release, land, transfer, relay chain.
- [x] Player goal, rules, feedback and consequence are clear in `LVL-01-01`, `LVL-01-02` and `LVL-01-04`.
- [x] Win/Recoil/Retry/Pause/Quit paths are defined with exact conditions and timings.
- [x] The one thing that must be fun (trajectory "aha" + tactile chain reactions) is the first thing tested in `TC-PT-001`.
- [x] Every mechanic has a Psych Rationale, evidence strength and edge cases.
- [x] No unsupported genre feature (combat, currency, daily loop, multiplayer, random loot) is included.
- [x] Prototype gate thresholds follow `references/quality-gates-and-validation.md`; current Gate 4 outcome remains `HOLD` until a build and playtest exist.
- [x] **Compliance note:** mechanics design is complete at design level. Feel tuning (`ASM` values), geometry replay and real playtest evidence remain `HOLD — verification pending`.
