# Simulation and Systems — Springboard Challenge: The Little Thing That Could

Owner of the deterministic 2D system model, units, update order, constants (`PARAM-*`), state invariants and validation scenarios (`VAL-SIM-*`). Player-facing controls and rules live in `mechanics.md`; level data lives in `levels.md` / `data/levels/*.json`; Unity systems live in `technical-plan.md`.

## 1. System boundary and fidelity

**Player-facing question the system answers:** "If I compress Pogo to this CU, aim at this angle, and land on/touch that spring, what happens next — exactly and repeatably?"

**In scope:** Pogo and at most one movable parcel per level; terrain rectangles; one-sided elastic/anchor pads; gates and bridges; Energy Ports; Relay Switches and their one-shot channels; Relay Launchers; Setter Sockets and Pocket Springs; Impact Cradles; Siphon Roots; the Level Goal and attempt-state snapshot. Simulation runs only while the level is in gameplay (`READY`, `CHARGING`, `FLIGHT`, `PAUSED`), not during Story/Restore/Solved/Recoil cards.

**Out of scope:** rendering, camera interpolation, UI animation timers, audio scheduling, text pacing, story/restoration playback, save-file I/O and platform input device polling. Those consume simulation events but never write simulation state.

**Fidelity choice:** the simplest model that makes every puzzle rule deterministic and readable in 2D side view. No torque, no rotation, no friction cones, no soft bodies, no random forces, no 3D plane, no Unity Rigidbody. All gameplay bodies are circles; all authored static geometry is axis-aligned rectangles or one-sided line segments with authored normals.

## 2. Entities, state variables and units

All positions are in metres in a 22.0 × 12.4 m room, origin bottom-left, +x right, +y up. Internally all physics values are stored as **Q32.32 signed 64-bit fixed-point** (`1 m = 2^32 units`); angles are stored as an integer index `0..719` representing `0.0°..359.5°` in 0.5° steps. Speeds are metres per second, `CU` is an integer 0..100 (or port capacity 80..300).

| Entity | State variables | Range / invariants | Owned by |
|---|---|---|---|
| Pogo | `posQ`, `velQ`, `storedCU`, `state` (`ANCHORED`,`CHARGING`,`FLYING`), `anchoredPerchId`, `speedQ`, `flightTicks` | `storedCU` 0..100; `speed <= 22.0 m/s`; radius 0.28 m; `flightTicks <= 960` (8.0 s at 120 Hz) | `SpringCore2D` |
| Movable body (`B1`) | `posQ`, `velQ`, `bodyState` (`RESTING`,`FLYING`,`LOCKED`), `homePosQ`, `flightTicks` | radius 0.25 m; `vel <= 22.0 m/s`; one active body per level in launch content | `SpringCore2D` |
| Terrain solid | `id`, `rectQ`, `material` (`wood`,`stone`) | `w>0,h>0`; static | LevelDefinition |
| Elastic/anchor pad | `id`, `kind`, `aQ`, `bQ`, `normalQ`, `requiresChannel`, `active` | `a != b`; unit normal; `active=true` when no channel or channel fired | LevelDefinition + attempt state |
| Energy port | `id`, `posQ`, `requiredCU`, `filledCU`, `contactPerchIds`, `onFill`, `fired` | `0 <= filledCU <= requiredCU`; `fired` true once at full | Attempt state |
| Relay switch | `id`, `posQ`, `radiusQ=0.38 m`, `channel`, `spent` | `spent` true after its channel has fired | Attempt state |
| Channel state | `channelActive[A,B,C]` | each false until first relay on that channel is entered at `speed >= 1.5 m/s`; never resets except attempt reset | Attempt state |
| Setter socket | `id`, `posQ`, `launchAngleIdx`, `launchSpeedQ`, `nearPerchIds`, `placed` | `placed` count across level <= `setterKits` (0..2) | Attempt state |
| Siphon root | `id`, `posQ`, `radiusQ`, `blocksCharge`, `initiallyActive`, `deactivatedByChannel`, `active` | `active` true at start; becomes false when matching receiver fires | Attempt state |
| Gate | `id`, `rectQ`, `initiallyOpen`, `open` | static collision when `open=false`; passable when true | Attempt state |
| Bridge | `id`, `rectQ`, `initiallyExtended`, `extended` | solid when `extended=true` | Attempt state |
| Impact cradle | `id`, `posQ`, `radiusQ=0.55 m`, `matchesBody`, `locked` | `locked` true at most once per attempt; body enters `LOCKED` | Attempt state |
| Level goal | `requiredPorts`, `requiredCradles`, `requiredRelays`, `requirePogoEnd`, `endPerchQ` | IDs must resolve; unchanged during attempt | LevelDefinition |
| Attempt counters | `resets`, `autoRecalls`, `playerLaunches` | monotonic until Retry/reset; `resets`/`autoRecalls` count on the attempt; `playerLaunches` counts only `CTRL-02` launches | Attempt state |

**Invariants:**

1. `storedCU` never increases while `activeSiphonCovers(Pogo.posQ)` is true.
2. `filledCU <= requiredCU`; a port fires onFill only on the transition from below to equal `requiredCU`.
3. A channel fires at most once per attempt and every receiver resolves at most once.
4. `placedCount <= setterKits`; no socket holds more than one spring.
5. A body is launched only from `RESTING`; a cradle locks only a `FLYING` matching body; a `LOCKED` body never moves.
6. All speeds are clamped to 22.0 m/s after any boost.
7. Goal completion is evaluated after each resolved operation and before Recoil on the same tick.
8. No operation depends on wall-clock time, floating-point rounding or iteration order of hash-based collections.
9. Pogo and bodies never move during `PAUSED`, `STORY`, `RESTORE`, `SOLVED`, `RECOIL`, or the scripted `DREAM_LAUNCH` presentation arc.

## 3. Physics model and surface formulas

**Gravity and integration (semi-implicit Euler, fixed 120 Hz):**

```text
dt = 1/120 s
vy_next = vy - 16.0 * dt          (gravity g = 16.0 m/s^2, downward)
vx_next = vx                      (no air drag)
pos_next = pos + v_next * dt
```

All four values are fixed-point; `16.0 * dt = 16/120 = 2/15 m/s` is applied as an exact `round(2^32 * 2 / 15)` Q32.32 step (`PARAM-02`). Launch velocity from stored CU at angle index `i`:

```text
speed = 5.0 + 0.13 * storedCU           (m/s; storedCU integer 5..100)
vx = speed * COS_Q[i]                    (Q32.32 lookup)
vy = speed * SIN_Q[i]                    (Q32.32 lookup)
```

`COS_Q` / `SIN_Q` are precomputed 720-entry Q32.32 tables generated offline from double-precision sin/cos and committed as constants; no runtime `Mathf.Sin` is used.

**Collision resolution:** each dynamic body is a circle (Pogo r=0.28, parcel r=0.25). Each tick, sweep from previous position to integrated next position against all active colliders. A collider is a solid rectangle (expanded by circle radius for swept AABB test) or an elastic segment with authored normal `n`. The earliest time of impact `t` in the tick wins; ties are broken by collider priority (solid=0, pad=1, gate=2, bridge=3, socket=4) then lexicographic `id`. Resolve contact at `t`, continue remaining time with residual velocity; cap 4 contact resolutions per body per tick; if exceeded, body enters `STUCK`.

**Elastic reflection** for a pad with normal `n` (unit, pointing into the air/approach side), incoming velocity `v`, normal scalar `vn = dot(v,n)`, tangent vector `vt = v - vn*n` (only contacts with `vn < 0` are on the front face; back-side contacts ignore the pad):

```text
vout = vt + (-e * vn + boost) * n
if |vout| > 22.0 then vout = vout * (22.0 / |vout|)
```

- **Bounce Moss (`PARAM-06`):** `e = 0.95`, `boost = 0.0 m/s`, tangent retention 1.00.
- **Cloud Puff (`PARAM-07`):** `e = 1.00`, `boost = +2.0 m/s`.
- **Resonant Gel (`PARAM-09`):** `e = 1.08`, `boost = +1.5 m/s`.
- **Dream Membrane (`PARAM-10`):** only when `active = true`; `e = 1.05`, `boost = +6.0 m/s`. When dormant (`active=false`) the pad is skipped entirely — no collision, no bounce.
- **Still Amber (`PARAM-08`):** `e = 0.0`, `boost = 0.0`; on front contact the body's velocity becomes 0 and Pogo is anchored at contact if normal speed < 0.8 m/s; a parcel comes to rest. Still Amber never launches a body; it only stops/anchors.
- **Solid wood/stone (`PARAM-11`):** walkable top faces (normal `(0,1)`) absorb normal velocity and allow anchoring when contact vertical speed is below 0.8 m/s; side faces use `e = 0.18` and preserve 1.00 tangential; bottom faces (ceilings) use `e = 0.05` and preserve tangential. A body sliding down a side wall remains `FLYING` until it reaches a top face, bounds or 8.0 s.
- **Gates/bridges:** treated as solid rectangles with walkable top if `open`/`extended` true (gate closed is solid; bridge retracted is absent). Their side/ceiling behaviour follows solid rules.

**Anchoring and charging:**

- Pogo is `ANCHORED` when after contact his vertical speed is below 0.8 m/s on a top-walkable solid/gate/bridge, on Still Amber, on named start perch, or on End Blossom while horizontal speed < 0.25 m/s; he snaps to the surface top at `y_surface + 0.28`.
- Pogo can also anchor only on a surface's top; he cannot cling to walls or ceilings (only Still Amber pads mounted sideways would anchor, but launch levels keep Still Amber top-mounted or sloped as specified).
- While `ANCHORED` and Compress held: `storedCU = min(100, storedCU + floor(55 * dt * 2^32) / 2^32 per tick aggregated as integer hundredths)`. Implementation stores CU in hundredths during a charge then floors to integer CU on release; the displayed/used integer CU is what enters the formula. Charge gain per tick = `55/120 = 0.45833 CU`; after 218 ticks (1.8167 s) storedCU reaches 100 integer (with 100-cap clamp in fixed point).
- If `activeSiphonCovers(Pogo.posQ)`: charge gain for the tick = 0 exactly; `storedCU` is unchanged (no loss).
- Release: if `storedCU_int < 5` → cancel; else set launch velocity from formulas above, set `storedCU=0`, increment `playerLaunches`, enter `FLYING`.

**Launch velocity / speed cap (`PARAM-05`):** `v = 5.0 + 0.13 × CU` => at CU 5/25/50/75/100: 5.65 / 8.25 / 11.50 / 14.75 / 18.00 m/s. Global cap 22.0 m/s applied in Q32.32 after any boost.

## 4. Subsystem rules and update order

### 4.1 Update order per fixed tick

1. **Sample input intents** captured since previous tick (aim index, charge held/released/cancelled, transfer, place/retrieve, reset, pause). Multiple intents in one tick collapse by priority: Pause > Reset > Cancel > Release > Transfer/Place; repeated confirm intents within 350 ms are latched.
2. **Apply anchored intents** in state `READY`/`CHARGING`: start/continue charge, cancel, release, transfer, place/retrieve.
3. **Integrate** Pogo and any `FLYING` body with gravity; increment `flightTicks`.
4. **Sweep and resolve contacts** in collider order solid → pad → gate → bridge → socket → cradle; apply surface formulas and record contact events.
5. **Trigger checks** using post-resolution positions:
   - sockets: a body/Pogo on a placed socket pad receives the socket's fixed launch vector and remains `FLYING` (not counted as `playerLaunches`);
   - relays: each `FLYING` body/Pogo whose centre is within 0.38 m of an armed relay with `speed >= 1.5 m/s` is added to a sorted hit set by relay ID;
   - cradles: each `FLYING` body within 0.55 m of its matching unlocked cradle locks;
   - siphons: active flags unchanged here unless a receiver fires in step 6.
6. **Resolve newly triggered relays** in sorted relay ID order: for each relay not yet spent, mark it spent; if its channel was not active, set `channelActive[channel]=true` and execute every receiver on that channel in its authored list order: `open_gate`, `extend_bridge`, `activate_membrane`, `deactivate_siphon`, `launch_body` (only if target body `RESTING` → set `FLYING` with authored velocity, `flightTicks=0`, emit event). Later relays on the same already-active channel become spent with no receiver execution.
7. **Resolve port fills** triggered by step 2 transfers: cap `filledCU`, if newly full set `fired=true` and execute `onFill` once: `open_gate`, `dream_launch` (request scripted arc), `heart_lobe` (mark lobe), `finale` (request finale). Port `dream_launch` and `finale` set the state machine to `DREAM_LAUNCH`/`CINEMATIC` after goal check; physics stops for that tick's remaining movement and resumes only after script.
8. **Settle / anchor / stuck / bounds checks:** anchored Pogo sets `ANCHORED`, `anchoredPerchId` (if on a named perch), resets `storedCU=0`? Stored CU is already 0 after launch; if landing after socket, 0. A body landing on solid/amber → `RESTING` unless it is at a cradle/socket (socket relaunches before settle). If no contact resolution and `speed < 0.10 m/s` for 0.75 s while not anchored → `STUCK`; outside bounds or `flightTicks > 960` → `RECOIL_REQUEST`.
9. **Goal evaluation:** evaluate `goalComplete()` once using current attempt state. If true and state not already `SOLVED`, set `SOLVED` and emit `GoalCompleted`; this precedes any Recoil request from the same tick.
10. **Snapshot / hash / emit:** if state is `READY` and no pending script, write stable READY snapshot and compute deterministic hash; emit ordered event list for presentation.

### 4.2 Energy Port rules

- Ports accept transfer only via `CTRL-04` in step 2 while Pogo is `ANCHORED` at a contact perch; transfer is applied immediately: `amount = min(storedCU, 100, requiredCU - filledCU)`; if `storedCU==0` or `filledCU==requiredCU`, no change and emit `TransferRejected(reason)`.
- A 350 ms latch (`9000/24000`? exact: 42 ticks = 0.35 s) between accepted Transfer presses; latching is tracked in ticks, not wall clock.
- `requiredCU` must be a positive multiple of 10; fill is tracked in integer CU. Charging accumulates `storedCentiCU` in 0..10000 for a smooth meter, while the domain uses whole `storedCU = floor(storedCentiCU / 100)` for transfer amounts and launch calculations; transfer amounts and test fixtures are therefore exact integers.
- OnFill actions validate target IDs at data load; a port cannot fire twice.

### 4.3 Pocket Spring and Setter Socket rules

- `setterKits` 0..2. `Place` allowed only in step 2 while Pogo `ANCHORED` at a `nearPerch` of an empty socket and `placedCount < setterKits`; sets `socket.placed=true`, `placedCount+=1`, plays placement SFX/ANM; `Retrieve` allowed at a near perch of a placed socket not currently launching a body this tick; sets `placed=false`, `placedCount-=1`.
- A `FLYING` Pogo or body whose centre is within the socket's 0.60 m pad radius and overlapping the pad top (after contact resolution) receives `v = launchSpeed * (cos,sin)(launchAngleIdx)` exactly, `storedCU` unchanged (0 for launched Pogo), stays `FLYING`; does not increment `playerLaunches`; emits `SocketLaunched`.
- A placed socket is a one-way launcher, not an elastic bounce: its outgoing vector is independent of incoming speed and direction.

### 4.4 Relay channel and receiver rules

- Channels are `A`, `B`, `C`; one-shot per attempt; `channelActive[ch]` starts false.
- A relay is triggered when a `FLYING` body/Pogo centre is within 0.38 m and its speed at that tick is ≥1.5 m/s. Idle/resting bodies on a relay do not trigger it.
- Receivers execute in authored `relayReceivers` order. `open_gate` sets `gate.open=true`; `extend_bridge` sets `bridge.extended=true`; `activate_membrane` sets `pad.active=true` for a Dream Membrane; `deactivate_siphon` sets `siphon.active=false`; `launch_body` sets target body `FLYING` from `RESTING` with its authored launch vector, or no-ops if not resting.
- A spent relay never retriggers; a relay on an already-active channel marks itself spent and emits `RelaySpent` without running receivers. There is no time-limited relay window.

### 4.5 Siphon Root rules

- `siphon.active` starts true; while true and `distance(Pogo.posQ, siphon.posQ) <= siphon.radiusQ`, charge gain in step 2 is forced to 0 for that tick; `storedCU` is not reduced; no health/state changes occur.
- `deactivate_siphon` receiver sets `siphon.active=false`; from the next tick, charging inside the former radius gains normally. Reset restores `active=true`.

### 4.6 Goal and Spark evaluation

- `goalComplete()` = all required ports `fired`, all required cradles `locked`, all required relays `spent`, and (`requirePogoEnd == false` OR Pogo is anchored at the `END` perch). If requirePogoEnd is true, ending at END is recorded on landing during step 8; `end_at` in canonical data is the event-level representation of that landing.
- On first `goalComplete()`: `state = SOLVED`, `spark1 = true`, `spark2 = (resets==0 AND autoRecalls==0)`, `spark3 = spark2 AND (playerLaunches <= parLaunches)`. No other rule affects Sparks.
- A Recoil request in the same tick is discarded if `goalComplete()` became true; goal wins.

### 4.7 Attempt reset and snapshots

- `ResetAttempt` (manual or Retry) rebuilds physical attempt state from immutable LevelDefinition: Pogo anchored at `START`, storedCU 0, all ports 0, relays unspent, channels inactive, sockets empty, bodies home/resting, cradles unlocked, siphons initially active, gates closed, bridges retracted, pads with `requiresChannel` inactive, and `playerLaunches=0`. A manual Reset increments `resets` once; an automatic Recoil increments `autoRecalls` once. Both counters persist across Retry until the level is completed or re-entered fresh from the Map, so Spark 2/3 cannot be farmed by resetting; when a level is first entered from the Map all three counters start at 0.
- READY snapshot fields: `levelId`, `snapshotTick`, `pogoPerchId`, Pogo pos, `playerLaunches`, `resets`, `autoRecalls`, port fills/fired, relay spent, channelActive, sockets placed, bodies state/pos, cradles locked, siphons active, gates open, bridges extended, pads active. Only written in `READY`; cleared on level completion. On app relaunch, restore validated snapshot if level ID and definition hash match; otherwise start at START.
- No mid-flight snapshot; app kill during flight restores last READY snapshot.

## 5. Resource flows, bottlenecks and failure behaviour

- **Energy generation:** Pogo creates energy from compression time (55 CU/s) while anchored outside an active Siphon; energy is not scarce and has no cap across the level, only per-store caps (100 in Pogo, port capacities). This keeps the game a spatial/timing puzzle, not a grind.
- **Energy sinks:** transfer to ports; launching consumes Pogo's stored CU; Reset discards all attempt state including port fill. No currency, upgrade, regeneration loop or scoring multiplier exists.
- **Bottlenecks:** each port requires Pogo at a listed contact perch; a Siphon can force a relay detour; a single parcel and one-shot channel restrict multi-launch chains; a setter kit cap of 0-2 restricts route shaping.
- **Feedback loops:** none runaway — no automatic energy generation by machines, no positive score loop, no random rewards. The only world feedback is the designed one-shot channel/port effect graph (acyclic in launch content: channels once; ports once; no receiver activates another receiver directly except via launched body → relay, max chain depth 2 in L04-02/L04-03/L04-04).
- **Agent decision rules:** N/A — no AI agents, opponents or autonomous NPCs exist; characters' Dream Launches are scripted sequences triggered by ports.
- **Failure behaviour:** out-of-bounds, stuck, max flight time → Recoil request; missing/unrecoverable required body → HUD prompt + Hint Tier 1 + automatic Recoil offer with Retry (no silent soft-lock); port overfill/transfer invalid → no-op with reason; channel duplicate → spent no-op; receiver with unavailable target body → no-op logged; snapshot hash/level mismatch → discard snapshot and start at START with friendly toast; any simulation invariant failure in dev builds → fail fast with state dump, in release builds → safe Recoil with diagnostic code hidden from player.

## 6. Player observability

The player can observe every state the system uses: charge meter/numeric CU and pips; dotted trajectory preview; Pogo and body positions; surface patterns and impact effects; port segmented rings and exact required CU text on inspect; relay channel shape/colour and spent state; link-line pulses to receivers; gate/bridge open/extended states; socket filled state and fixed arrow; cradle locked check-seal; Siphon lock icon + "Siphoned" text + hum/wisps; objective strip; Recoil reason line; Solved exact stats. Hidden state is limited to internal Q32.32 values, which are inferable from the deterministic preview/hints.

## 7. Balancing parameters and calibration

All values are `ASM` starting values to validate in the prototype and vertical-slice tests; changing a value requires a `DEC` entry and re-running `VAL-SIM-01..05`.

| Param ID | Name | Starting value | Unit | Validation method |
|---|---|---|---|---|
| `PARAM-01` | Fixed simulation step | 120 Hz (`dt=1/120 s`) | ticks/s | `TC-GP-021`, `VAL-SIM-05` |
| `PARAM-02` | Gravity | 16.0 downward | m/s² | `VAL-SIM-01`, trajectory replay |
| `PARAM-03` | Body radii | Pogo 0.28; parcel 0.25 | m | `VAL-SIM-01`, `TC-LVL-004` |
| `PARAM-04` | Charge rate and cap | 55 CU/s; cap 100; min launch 5 | CU, CU/s | `TC-GP-001`, `VAL-SIM-01` |
| `PARAM-05` | Launch speed formula | `v = 5.0 + 0.13 × CU`; speed cap 22.0; range 5.65-18.0 | m/s | `TC-GP-001`, `VAL-SIM-01` |
| `PARAM-06` | Bounce Moss profile | e=0.95; tangent 1.00; boost 0 | —, m/s | `TC-GP-003`, `VAL-SIM-01` |
| `PARAM-07` | Cloud Puff profile | e=1.00; tangent 1.00; boost +2.0 | —, m/s | `TC-GP-003`, `VAL-SIM-01` |
| `PARAM-08` | Still Amber profile | e=0.0; stop and anchor; no boost | — | `TC-GP-003`, `VAL-SIM-01` |
| `PARAM-09` | Resonant Gel profile | e=1.08; tangent 1.00; boost +1.5 | —, m/s | `TC-GP-003`, `VAL-SIM-01` |
| `PARAM-10` | Dream Membrane profile | dormant no collision; active e=1.05, boost +6.0 | —, m/s | `TC-GP-003`, `VAL-SIM-04` |
| `PARAM-11` | Solid surfaces | wood/stone top anchor when normal speed <0.8; side e=0.18; ceiling e=0.05 | —, m/s | `VAL-SIM-01`, `TC-LVL-004` |
| `PARAM-12` | Relay trigger | radius 0.38; min speed 1.5; channel one-shot A/B/C | m, m/s | `TC-GP-009/010`, `VAL-SIM-02` |
| `PARAM-13` | Transfer rule | 1-100 CU per press at 1:1; latch 350 ms; contact perch only; no flight | CU, ms | `TC-GP-005/006`, `VAL-SIM-02` |
| `PARAM-14` | Setter socket | radius 0.60; launch 9.5-14.5 m/s at 38-50°; setterKits 0-2; no player-launch count | m, m/s, ° | `TC-GP-007/008`, `VAL-SIM-02` |
| `PARAM-15` | Siphon Root | radius 2.0-2.4; charge gain 0 inside active; relay off | m, CU/s | `TC-GP-012`, `VAL-SIM-04` |
| `PARAM-16` | Recovery thresholds | bounds x<-0.8/x>22.8/y<-1.0/y>13.6; stuck speed <0.10 for 0.75 s; max flight 8.0 s; cradle radius 0.55 | m, s, m/s | `TC-GP-011/016`, `VAL-SIM-03` |

## 8. Validation scenarios

| Scenario ID | Setup | Expected result / range | Failure signal |
|---|---|---|---|
| `VAL-SIM-01` | Physics rig: flat pads of each profile and a 10.0 m/s normal test body; charge/launch at 5/25/50/75/100 CU at 45° | Launch speeds 5.65/8.25/11.50/14.75/18.00 m/s ±0.01; post-bounce normal speeds 9.50 (moss) / 12.00 (cloud) / 0 + anchor (amber) / 9.30 (gel) / 16.00 (membrane) ±0.01 before cap; cap 22.0 never exceeded; tangent preservation per profile; dormant membrane has no collision | Any value outside ±0.05 m/s, any speed >22.0, any anchor failure on amber, any collision with dormant membrane |
| `VAL-SIM-02` | Test level: 150 CU port on contact perch A; relay B with `open_gate` + `launch_body`; socket with 12.0 m/s 38°; Pogo anchored at A and B | Transfer 1/100/100 CU yields fills 1/101/150 with no overfill; onFill once; relay at 1.49 m/s fails, 1.50 m/s fires both receivers once; socket launch vector matches 12.0 m/s at 38° ±0.01; `playerLaunches` unchanged by socket | Overfill, double onFill, channel refire, wrong socket vector, launch count increments by socket |
| `VAL-SIM-03` | Test level with B1 home spring, REL-A triggers `launch_body B1`, B1 passes REL-B (`deactivate_siphon` + `extend_bridge`) and locks in matching CRADLE-C; body flight capped at 8.0 s | B1 launches from rest only, enters FLYING, triggers REL-B once, channel B fires two receivers once, locks in CRADLE-C once; after lock body pos fixed and relaunch rejected; Reset restores home/rest; out-of-bounds/8 s body produces Recoil/HUD recovery path | Body relaunch while flying/locked, receiver double fire, cradle lock without match, body moves after lock, silent soft-lock |
| `VAL-SIM-04` | Test level: active SIPH-01 radius 2.0 covering PERCH-CH; Pogo anchors at PERCH-CH; Relay A has `deactivate_siphon`; dormant Dream Membrane DM-01; Relay B has `activate_membrane` | Hold charge 2 s inside active siphon → storedCU stays 0, HUD lock; Relay A fires → siphon off, next tick charge rate 55 CU/s ±0.5; body passes through dormant DM-01 with no contact; Relay B fires → DM-01 active and a 10.0 m/s normal bounce gives 16.0 m/s vy before cap | Any CU gain inside active siphon, any stored-CU loss, any collision with dormant membrane, missing +6 boost when active |
| `VAL-SIM-05` | Replay harness: canonical op inputs for LVL-01-04, 02-04, 03-04 and 04-04; 100 runs on hardware class A and B; 30 FPS and 144 FPS render caps | Identical Q32.32 state hashes, contact order, port fills, cradle locks, siphon states and rest perches across all 400 runs per level; zero nondeterminism exceptions | Any differing hash or final state, any run using float physics, any Unity Rigidbody-driven outcome |
| `VAL-SIM-06` (design-level) | Event-level replay verifier (`tools/verify_level_solutions.py`) over all 16 JSON levels | 16/16 PASS: par launches, allowed transfers, relay/channel rules, cradle locks, siphon/membrane preconditions, goal completion on last op | Any level fails canonical replay or goal does not complete |

## 9. Save/load and continuation

- Simulation state is saved only in `READY` as an attempt snapshot (fields in §4.7) together with the level data hash; active flight, mid-charge `storedCU` and scripted Dream Launch progress are **not** saved. On relaunch, the snapshot is validated against `spring-level/1` data hash; mismatch discards it and starts at `START` with a neutral toast.
- App pause/focus loss preserves in-memory state; quitting from Pause confirms discarding only the current attempt; app kill during flight restores the last READY snapshot; completed levels, best Sparks, story, restorations, Journal pages and settings are saved separately through `SYS-014` (`technical-plan.md` section 4).
- Fixed-point determinism makes snapshot restore bit-exact; READY snapshot stores only integer/fixed-point positions and state, never floating-point render transforms.

## 10. Acceptance criteria

- [x] System boundary, entities, state and units are defined with invariants.
- [x] Time model (fixed 120 Hz), update order and determinism approach (Q32.32, 720-entry aim table) are explicit.
- [x] Every input, output, constraint and invariant is recorded.
- [x] Failure behaviour (stuck, out-of-bounds, lost body, invalid transfer, double relay, snapshot mismatch) is specified.
- [x] Tuning parameters `PARAM-01..16` have starting values and calibration plans.
- [x] Save/load and continuation across pause, flight, kill and relaunch are specified.
- [x] Validation scenarios `VAL-SIM-01..06` exist with expected ranges and failure signals.
- [x] No simulator run count for economy/ads is claimed because no economy or ads exist.
- [x] **Compliance note:** the simulation model is complete at design level. Unity execution, geometry tuning and the 100-run determinism evidence remain `HOLD — verification pending` until the prototype exists.
