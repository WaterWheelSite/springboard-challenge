# Levels and Content Design — Springboard Challenge: The Little Thing That Could

Owner of the 16-level launch scope, difficulty curve, `spring-level/1` data format, full sample levels, content pipeline and level acceptance criteria. Mechanics and physics rules are owned by `mechanics.md` and `simulation.md`; story beats by `narrative.md`; feedback by `reward-map.md`; asset IDs by `art-assets.md`.

## 1. Structure

- **Chapters:** 4 (`CHAP-01`..`CHAP-04`), 4 handcrafted levels each, **16 levels total** (`LVL-01-01`..`LVL-04-04`).
- **Content types:** Tutorial 2 (`LVL-01-01`, `LVL-01-02`), Standard 6 (`01-03`, `02-02`, `03-01`, `03-03`, `04-02`, `04-03`), Story 6 (`01-04`, `02-01`, `02-03`, `03-02`, `03-04`, `04-01`), Spectacle 2 (`02-04`, `04-04`).
- **Difficulty tiers:** Tutorial 2, Easy 1, Medium 6, Hard 4, Expert 3. No Relax, Daily, Endless or Bonus type exists at launch: this is a finite handcrafted story adventure with no timers, dailies or generated content.
- **Relief after ramps:** lower-load Medium levels follow each Hard/Expert ramp: `LVL-03-01` after Hard `LVL-02-04`, `LVL-04-01` after Expert `LVL-03-04`, and `LVL-02-02`/`LVL-02-03` keep the first two Chapter 2 steps at Medium before the Hard spectacle. Every level allows unlimited free Resets and hints, and has no health, timer or score penalty.
- **Full samples:** Standard requires 5-10 full samples; **8** levels are marked `sample=true` and specified in full in section 4: `LVL-01-01`, `LVL-01-02`, `LVL-01-03`, `LVL-01-04`, `LVL-02-01`, `LVL-02-03`, `LVL-03-02`, `LVL-04-04`. The remaining levels are fully authored in `data/levels/` and covered by the launch map, canonical replay and package validator.
- **No timer, no daily gate, no purchase gate:** each level has a target par launch count (player-initiated compressions) and three Spark conditions; stars are mastery badges, never currency or an unlock requirement.
- **Set-piece cadence:** a new object, material or verb appears every 1-2 levels in Chapter 1-2 and every 2-3 levels in Chapter 3-4; Chapter 4 remixes established verbs rather than adding unrelated systems.

### Chapter overview

| Chapter | Title | Location | Levels | Summary | Restorations |
|---|---|---|---|---|---|
| `CHAP-01` | The First Bounce | Abandoned Spring Workshop | LVL-01-01..LVL-01-04 | Pogo wakes in a silent workshop, learns compression, launch, energy transfer, Pocket Spring placement and relay chains, then rings the Waking Bell. | RST-001 |
| `CHAP-02` | Beyond the Clouds | Floating Islands | LVL-02-01..LVL-02-04 | Pip flies to the Cloud Nest, Sprig blooms into a bridge tree linking two islands, and the islands' clockwork reconnects; Cloud Puff, Still Amber and Dream Membrane join the toybox. | RST-002, RST-003, RST-004 |
| `CHAP-03` | The Lost Potential | Archive of Unused Tomorrows | LVL-03-01..LVL-03-04 | Beneath the islands, Pogo meets Siphon Roots and the sleeping giant Odo; the network's purpose is revealed: it stored the world's unused potential and forgot how to return it. | RST-005, RST-006 |
| `CHAP-04` | The Greatest Launch | The Original Spring Engine | LVL-04-01..LVL-04-04 | Pogo and Fen wake the old engine, combine every elastic tool and launch the world's stored dreams home in the Greatest Launch. | RST-007, RST-008 |

### Launch map

| Level | Title | Ch. | Tier / type | Par launches | Setter kits | New idea | Teaching purpose | Restorations | Story before / after |
|---|---|---|---|---|---|---|---|---|---|
| `LVL-01-01` | First Compression | 1 | Tutorial / Tutorial | 2 | 0 | Compression, directional launch, trajectory preview and landing on perches | Hold to compress Pogo, aim with the pointer, release to launch through the workshop doorway, then launch again to the high End Blossom. | N/A | STB-001, STB-002 |
| `LVL-01-02` | Pass It On | 1 | Tutorial / Tutorial | 1 | 0 | Energy transfer, Energy Ports, segmented fill and port-opened gates | Charge Pogo beside the Dream Bulb, press Transfer to send the stored energy into the port, watch the gate open, then launch through the doorway to the End Blossom. | N/A | STB-003 |
| `LVL-01-03` | A Pocket of Spring | 1 | Easy / Standard | 2 | 1 | Pocket Spring placement, Setter Sockets and fixed-vector socket launches | Launch to the Setter Post, place your Pocket Spring into the nearby socket, then hop onto the spring to ride its arrow across the gap. | N/A | STB-004 |
| `LVL-01-04` | The Waking Bell | 1 | Medium / Story | 2 | 0 | Relay Switches, Relay Channels, Relay Launchers and a movable Bell Clapper | Pass through the glowing Channel A relay in mid-flight; it launches the Bell Clapper from its home spring into the bell cradle while Pogo lands on the middle shelf. | RST-001 | STB-005, STB-006 |
| `LVL-02-01` | The Bird Who Forgot | 2 | Medium / Story | 1 | 0 | Dream Launch: filling a Dream Spring port launches a creature safely along a scripted arc | Reach the Spring Heart contact perch beside Pip's giant spring, charge fully and transfer 100 CU; the spring sends Pip gliding to the Cloud Nest. | RST-002 | STB-007, STB-008 |
| `LVL-02-02` | Cloudstep Garden | 2 | Medium / Standard | 2 | 0 | Cloud Puff elastic surface (+2.0 m/s normal boost) and Still Amber anchor pad | Aim low onto the Cloud Puff pad so its gentle boost carries Pogo to the middle island; Still Amber stops the landing so Pogo can charge again, then launch to the high End island. | N/A | STB-009 |
| `LVL-02-03` | Seed Over the Gap | 2 | Medium / Story | 2 | 0 | Two-contact 200 CU Dream Port: fill one half at the left garden, one half at the middle garden | The Dream Planter needs 200 CU. Fill 100 CU from the left contact perch, launch to the middle contact perch, and send the second 100 CU to launch Sprig into the floating garden. | RST-003 | STB-010, STB-011 |
| `LVL-02-04` | The Bridge That Grew | 2 | Hard / Spectacle | 2 | 0 | Dream Membrane pad: dormant and non-colliding until Relay Channel B wakes it; +6.0 m/s launch boost | Pass through Relay B to wake the Dream Membrane and extend the flower bridge; then launch onto the active membrane for its strong boost to the high End shelf. | RST-004 | STB-012 |
| `LVL-03-01` | Unused Tomorrows | 3 | Medium / Standard | 2 | 0 | Siphon Root charge-suppression field, switched off by its linked Relay Channel A | The Siphon Root prevents charging at the middle perch. Aim through Relay A first to switch the root off, then land, fill the Archive Port and launch through the opened gate. | N/A | STB-013 |
| `LVL-03-02` | The Heart Asleep | 3 | Hard / Story | 2 | 0 | Two-lobe Heart Port (2 x 150 CU), each lobe under its own Siphon Root and Relay Channel | Each heart lobe needs 150 CU and each contact perch is inside a different Siphon Root's pull. Trigger Relay A on the first arc to free the left lobe, then Relay B on the second arc to free the right lobe. | RST-005 | STB-014, STB-015 |
| `LVL-03-03` | Siphon Switchback | 3 | Hard / Standard | 2 | 0 | Resonant Gel ramp (restitution 1.08, +1.5 m/s normal boost) and Channel C multi-receiver relay | One Channel C relay switches off the Siphon Root, fires a parcel toward its cradle and opens the route; after filling the port, launch onto the slanted Resonant Gel ramp for the stronger bounce to the End shelf. | N/A | STB-016 |
| `LVL-03-04` | The Keeper's Door | 3 | Expert / Story | 3 | 1 | Expert combination: relay channel, siphon, parcel cradle, port gate and Pocket Spring final launch | Trigger Channel A to switch off the Siphon Root and send the parcel to its cradle; fill the port to open the next gate; land on the far platform, place your Pocket Spring and ride it to the archive's End Blossom. | RST-006 | STB-017, STB-018 |
| `LVL-04-01` | The Tinker's Workshop | 4 | Medium / Story | 3 | 0 | Two-stage machine: sequential Energy Ports (100 CU Bellows, then 200 CU Engine) each open the next gate | Fill the Bellows Port to open the first gate, launch through to the Engine platform, fill the 200 CU Engine Port with two transfers, then launch through its gate to the End Blossom. | RST-007 | STB-019, STB-020 |
| `LVL-04-02` | Gears of Tomorrow | 4 | Hard / Standard | 2 | 0 | Two-channel relay chain: Relay A throws the heavy parcel through Relay B into its cradle; Relay B frees the siphoned port and extends a bridge | Launch through Relay A; it launches the heavy parcel, which passes through Relay B mid-air, locks in the far cradle and switches off the Siphon Root. Then fill the port, pass the opened gate and land on the End Blossom. | N/A | STB-021 |
| `LVL-04-03` | Every Little Push | 4 | Expert / Standard | 3 | 1 | Mastery remix of every tool: relay chain, siphon, port gate, Pocket Spring and a timed parcel cradle | Wake Relay A; the parcel passes Relay B to lock its cradle and open the far gate. Fill the port to open the first gate, land at the far platform, place your Pocket Spring and ride it through the far gate to the End Blossom. | N/A | STB-022 |
| `LVL-04-04` | The Greatest Launch | 4 | Expert / Spectacle | 2 | 0 | Finale combination: two-relay parcel chain, siphoned side port, active Dream Membrane launch and 300 CU Spring Engine core | Wake Channel A to free the side port and throw the parcel; the parcel passes Relay B to open the first gate. Fill the Side Port to open the second gate, launch onto the active Dream Membrane to reach the engine core, then give the engine 300 CU. | RST-008 | STB-023, STB-024 |

## 2. Difficulty curve

Targets are `ASM` starting values to validate in prototype and vertical-slice playtests. The ramp rises over two or three levels, then gives a lower-load level or a clean new idea in a safe shape. First-try targets fall from 95% in the tutorial to 30% in the finale; hints, auto-reset and assist are always free.

| Level | Tier | Type | Par | Target first-try (`ASM`) | Avg. time (`ASM`) | Psych target | New element / notes |
|---|---|---|---|---|---|---|---|
| `LVL-01-01` | Tutorial | Tutorial | 2 | 95% | 2.0 min | Curiosity and safety | Compression, directional launch, trajectory preview and landing on perches |
| `LVL-01-02` | Tutorial | Tutorial | 1 | 92% | 2.5 min | Competence, shared cause | Energy transfer, Energy Ports, segmented fill and port-opened gates |
| `LVL-01-03` | Easy | Standard | 2 | 88% | 3.5 min | Autonomy, small ownership | Pocket Spring placement, Setter Sockets and fixed-vector socket launches |
| `LVL-01-04` | Medium | Story | 2 | 72% | 5.0 min | Competence, chain surprise | Relay Switches, Relay Channels, Relay Launchers and a movable Bell Clapper |
| `LVL-02-01` | Medium | Story | 1 | 80% | 4.0 min | Wonder, relatedness | Dream Launch: filling a Dream Spring port launches a creature safely along a scripted arc |
| `LVL-02-02` | Medium | Standard | 2 | 74% | 5.0 min | Curiosity, surface reading | Cloud Puff elastic surface (+2.0 m/s normal boost) and Still Amber anchor pad |
| `LVL-02-03` | Medium | Story | 2 | 70% | 5.0 min | Relatedness, shared growth | Two-contact 200 CU Dream Port: fill one half at the left garden, one half at the middle garden |
| `LVL-02-04` | Hard | Spectacle | 2 | 58% | 6.5 min | Insight, spectacle | Dream Membrane pad: dormant and non-colliding until Relay Channel B wakes it; +6.0 m/s launch boost |
| `LVL-03-01` | Medium | Standard | 2 | 66% | 5.0 min | Synthesis, rule insight | Siphon Root charge-suppression field, switched off by its linked Relay Channel A |
| `LVL-03-02` | Hard | Story | 2 | 50% | 7.5 min | Relatedness, focused mastery | Two-lobe Heart Port (2 x 150 CU), each lobe under its own Siphon Root and Relay Channel |
| `LVL-03-03` | Hard | Standard | 2 | 48% | 6.5 min | Planning, synthesis | Resonant Gel ramp (restitution 1.08, +1.5 m/s normal boost) and Channel C multi-receiver relay |
| `LVL-03-04` | Expert | Story | 3 | 38% | 9.0 min | Earned pride, trust | Expert combination: relay channel, siphon, parcel cradle, port gate and Pocket Spring final launch |
| `LVL-04-01` | Medium | Story | 3 | 64% | 6.0 min | Confidence, hope | Two-stage machine: sequential Energy Ports (100 CU Bellows, then 200 CU Engine) each open the next gate |
| `LVL-04-02` | Hard | Standard | 2 | 46% | 7.0 min | Insight, machinery delight | Two-channel relay chain: Relay A throws the heavy parcel through Relay B into its cradle; Relay B frees the siphoned port and extends a bridge |
| `LVL-04-03` | Expert | Standard | 3 | 34% | 9.5 min | Mastery, ownership | Mastery remix of every tool: relay chain, siphon, port gate, Pocket Spring and a timed parcel cradle |
| `LVL-04-04` | Expert | Spectacle | 2 | 30% | 12.0 min | Awe, belonging, closure | Finale combination: two-relay parcel chain, siphoned side port, active Dream Membrane launch and 300 CU Spring Engine core |

### Emotional arc per level

Every level follows the arc owned by `references/game-feel-and-reward.md`: Setup (clear goal card and one new object), Struggle (aiming and reading the route), Insight (the intended chain becomes visible), Payoff (level solved sequence and three-Spark card), Afterglow (warm character reaction and a quiet beat), Teaser (next level or restoration preview, never a trap). `SCR-LEVEL-INTRO-01` previews the exact goal, par launch count, setter kits and whether a Dream Launch or restoration follows; previews always match delivered content.

## 3. Content unit data format — `spring-level/1`

Each level is stored as JSON under `data/levels/<level-id>.json`. All 16 launch levels are present and validate against the field and state rules below. Coordinates are design `ASM` values in metres (origin bottom-left; room 22.0 x 12.4 m; +x right; +y up). The canonical solution is an event-level plan checked by `tools/verify_level_solutions.py`; exact ballistic timing is tuned in Unity and verified by the planned physics replay test.

| Field | Rule |
|---|---|
| `schema` | Must be `spring-level/1`. |
| `id` | Unique `LVL-<chapter>-<index>`; 16 values `LVL-01-01`..`LVL-04-04`. |
| `chapter`, `index` | Integer chapter 1-4 and index 1-4 matching the ID. |
| `titleKey`, `title` | Localization key and English working title. |
| `tier`, `type`, `difficulty` | Allowed enums: tier `Tutorial/Easy/Medium/Hard/Expert`; type `Tutorial/Standard/Story/Spectacle`. |
| `parLaunches` | Integer 1-6; equals the canonical number of player-initiated launches. Socket bounces are not counted as player launches. |
| `expectedMinutes`, `targetFirstTry` | Positive starting values labelled `ASM` until playtest; never used by runtime rules. |
| `music`, `storyBefore`, `storyAfter`, `restoration` | Existing IDs from `animation-audio.md` and `narrative.md`; `null` where not applicable. |
| `room`, `start`, `endPerch`, `setterKits` | Room size 22.0 x 12.4 m and gravity 16.0 m/s²; `start` is a named perch with id `START`; `endPerch` is named `END` or `null`; `setterKits` is 0-2. |
| `perches` | Named reference points `{id, pos}` used by goals, ports, sockets and canonical landings. |
| `solids` | Axis-aligned terrain rectangles `{id, x, y, w, h}`; top faces are walkable anchors, side faces are walls, bottom faces are ceilings. |
| `pads` | Elastic/anchor segments `{id, kind, a, b, normal, requiresChannel}`; kind is `bounce_moss/cloud_puff/resonant_gel/dream_membrane/still_amber`; `requiresChannel` is `A/B/C` for a Dream Membrane or `null`. |
| `energyPorts` | `{id, name, pos, requiredCU, contactPerches, onFill}`; requiredCU is a multiple of 10; `onFill` uses `open_gate:<gate>`, `dream_launch:<CH>`, `heart_lobe:left|right` or `finale:<key>`. Pogo transfers only while anchored at a listed contact perch. |
| `relays` | `{id, pos, radius, channel}` with channel `A/B/C`; entering the radius in flight activates the channel once. |
| `relayReceivers` | `{id, channel, action, target, params?}`; action is `open_gate`, `extend_bridge`, `activate_membrane`, `deactivate_siphon` or `launch_body` (params: speed 1-18 m/s, angle 0-360°). |
| `sockets` | `{id, pos, launchAngleDeg, launchSpeed, radius, nearPerches}`; placing/retrieving requires standing at a listed near perch; landing on a placed spring launches along its fixed arrow without consuming a player launch. |
| `bodies`, `cradles` | Movable parcels `{id, kind, pos, radius}`; cradles `{id, pos, radius, matchesBody}`. A cradle locks only its matching body while the body is flying. |
| `siphons` | `{id, pos, radius, blocksCharge, initiallyActive, deactivatedByChannel}`; while active, Pogo cannot gain charge inside the radius; a matching `deactivate_siphon` receiver switches it off for the attempt. |
| `gates`, `bridges` | Gate `{id, rect, initiallyOpen}` blocks movement until opened; bridge `{id, rect, initiallyExtended}` becomes solid when extended. |
| `goal`, `completion` | `goal` holds required port IDs, cradle IDs, relay IDs and `requirePogoEnd`; `completion` names the ending event (`reach_exit`, `dream_launch`, `heart_awake`, `story_restore`, `finale`) with `character`, `restoration` and label. |
| `canonicalSolution` | Ordered ops: `launch {chargeCU 5-100, angleDeg 0-360}`, `land {perch}`, `end_at {perch}`, `transfer {port, amountCU 1-100, at}`, `place/retrieve {socket, at}`, `socket_bounce {socket}`, `pad_bounce {pad}`, `hit_relay {relay, by:'pogo'|'body:<id>'}`, `cradle {cradle, body}`. |
| `starRules` | Fixed rules: 1 Spark = complete goal; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls AND player launches <= parLaunches. |

**Validation rules:** unique IDs; all referenced perch, port, socket, relay, receiver, body, cradle, siphon, gate, bridge and pad IDs exist and are compatible; canonical launches stay in 5-100 CU and 0-360°; transfer amounts never exceed 100 CU per action or the port's remaining capacity; a port fills only from a contact perch while Pogo is not in flight; Port on-fill actions resolve exactly once; relays trigger once per channel; bodies launch only from rest; cradles lock only flying matching bodies; siphons suppress charging until a matching receiver fires; sockets hold at most `setterKits` placed springs; placed sockets launch only when landed on; Dream Membranes bounce only after their channel is active; goal conditions all become true on the last canonical operation; par equals canonical player launches.

**Example file:** [`data/levels/LVL-01-01.json`](data/levels/LVL-01-01.json). All 16 JSON files follow the same shape.

## 4. Full sample levels

### `LVL-01-01` — First Compression (Tutorial Tutorial)

| Field | Content |
|---|---|
| Goal | Reach the End Blossom on the right shelf. |
| Layout | Full workshop floor with a low brass wall across the middle; a 1.0 m high doorway at y=2.2-3.2 lets a launched Pogo pass through. A raised End ledge sits on the right. |
| Layout note | All coordinates in metres, origin bottom-left of a 22.0 x 12.4 room; top-left 45-degree lighting. The doorway silhouette and a soft gold trail arrow teach the route without text. |
| Objects | Start perch START at (2.0, 1.2); mid floor perch PERCH-02 at (14.0, 1.2); End Blossom END at (19.2, 2.9) on ledge S_end. No energy ports, relays, sockets or movable bodies. |
| Limits and Sparks | Par **2** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 2. |
| Setter kits | 0 |
| Canonical solution | Launch 1: charge 85 CU, aim 24 degrees, pass through the brass doorway, land at PERCH-02. Launch 2: charge 50 CU, aim 55 degrees, land on the End Blossom. |
| Teaching purpose | Hold to compress Pogo, aim with the pointer, release to launch through the workshop doorway, then launch again to the high End Blossom. |
| Expected time (`ASM`) | 2.0 minutes; first-try target 95% (`ASM`) |
| Psych Rationale | Competence and autonomy: the first action gives immediate physical feedback and full control of angle and charge with no timer or fail pressure. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-01-01.json`; music `MUS-003`; story before `STB-001`; story after `STB-002`; restoration `N/A` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 2 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

### `LVL-01-02` — Pass It On (Tutorial Tutorial)

| Field | Content |
|---|---|
| Goal | Fill the Dream Bulb so the doorway gate opens, then reach the End Blossom. |
| Layout | Left charge room with floor, a brass doorway wall at x=10.5, and a closed Launch Gate blocking the doorway. The far End floor lies beyond the doorway. |
| Layout note | The Dream Bulb floats above Pogo's start perch at chest height so the Transfer prompt has no ambiguity. Gate and doorway share a mint outline when open. |
| Objects | START at (6.0, 1.2); PORT-01 Dream Bulb at (6.0, 1.9), required 100 CU, contact perch START; it opens GATE-01 at (10.5, 2.2, 0.6, 1.0). END at (17.7, 1.2). |
| Limits and Sparks | Par **1** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 1. |
| Setter kits | 0 |
| Canonical solution | Transfer 100 CU into PORT-01 from START; GATE-01 opens; launch with charge 70 CU at 35 degrees through the doorway and land on END. |
| Teaching purpose | Charge Pogo beside the Dream Bulb, press Transfer to send the stored energy into the port, watch the gate open, then launch through the doorway to the End Blossom. |
| Expected time (`ASM`) | 2.5 minutes; first-try target 92% (`ASM`) |
| Psych Rationale | Competence and relatedness: giving energy to a dormant object makes the world respond visibly, reinforcing cause and effect. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-01-02.json`; music `MUS-003`; story before `STB-003`; story after `N/A`; restoration `N/A` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 1 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

### `LVL-01-03` — A Pocket of Spring (Easy Standard)

| Field | Content |
|---|---|
| Goal | Place the Pocket Spring in SOCK-01 and ride it to the End Blossom across the gap. |
| Layout | Left workshop floor ends at x=12.0 above an open gap; the End platform floats at x=17.0-21.2, top y=4.0. A Setter Post and empty socket sit on the left floor. |
| Layout note | The empty socket has a dashed spring outline and a faint directional arrow; placed spring shows the same arrow glowing. Gap below has a soft cream cloud floor rather than spikes. |
| Objects | START at (2.0, 1.2); PERCH-PLACE at (8.8, 1.2); SOCK-01 at (9.7, 1.2), launch 45 degrees at 14.5 m/s, near PERCH-PLACE; END at (18.5, 4.0). setterKits=1. |
| Limits and Sparks | Par **2** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 2. |
| Setter kits | 1 |
| Canonical solution | Launch 1: charge 48 CU at 50 degrees to land at PERCH-PLACE. Place Pocket Spring in SOCK-01. Launch 2: charge 15 CU at 10 degrees onto the spring; the socket launches Pogo at 45 degrees, 14.5 m/s to END. |
| Teaching purpose | Launch to the Setter Post, place your Pocket Spring into the nearby socket, then hop onto the spring to ride its arrow across the gap. |
| Expected time (`ASM`) | 3.5 minutes; first-try target 88% (`ASM`) |
| Psych Rationale | Autonomy and competence: choosing where a portable spring goes turns the level into a small route-design decision. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-01-03.json`; music `MUS-003`; story before `STB-004`; story after `N/A`; restoration `N/A` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 2 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

### `LVL-01-04` — The Waking Bell (Medium Story)

| Field | Content |
|---|---|
| Goal | Trigger Relay A so the Bell Clapper locks into the bell cradle, then reach the End Blossom. |
| Layout | Tall workshop hall with start floor at left, a middle shelf at top y=4.7, and the bell shelf at top y=5.7. The bell cradle hangs high right; the clapper rests on a relay launcher post. |
| Layout note | Channel A uses coral colour plus triangle marks everywhere (switch, launcher, moving clapper trail). The bell is the visual landmark at the top right. |
| Objects | START (2.0, 1.2); REL-A1 at (8.0, 5.0), channel A; REL-A1 receiver RR-01 launches B1 (bell_clapper) from its home spring at (13.0, 2.2) at 65 degrees, 13.5 m/s; CRADLE-01 at (16.3, 6.5) locks B1; PERCH-02 at (11.6, 4.7); END at (19.5, 5.7). |
| Limits and Sparks | Par **2** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 2. |
| Setter kits | 0 |
| Canonical solution | Launch 1: charge 75 CU at 50 degrees; pass through REL-A1, which launches the clapper into CRADLE-01; land at PERCH-02. Launch 2: charge 55 CU at 50 degrees to END. |
| Teaching purpose | Pass through the glowing Channel A relay in mid-flight; it launches the Bell Clapper from its home spring into the bell cradle while Pogo lands on the middle shelf. |
| Expected time (`ASM`) | 5.0 minutes; first-try target 72% (`ASM`) |
| Psych Rationale | Competence and curiosity: one launch causes a visible chain beyond Pogo, making the world feel alive and responsive. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-01-04.json`; music `MUS-003`; story before `STB-005`; story after `STB-006`; restoration `RST-001` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 2 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

### `LVL-02-01` — The Bird Who Forgot (Medium Story)

| Field | Content |
|---|---|
| Goal | Fill Pip's Spring Heart with 100 CU and launch her to the Cloud Nest. |
| Layout | Three floating islets: start islet left with floor; Pip's giant spring and Spring Heart contact perch on the same lower islet to the right; Cloud Nest high on the far right as a scripted destination. |
| Layout note | The Spring Heart port is a coral heart-shaped bulb above the contact perch. Pip's launch arc is a scripted golden ribbon; it cannot miss and needs no input during flight. |
| Objects | START (2.0, 1.2); PERCH-01 (6.0, 1.2); PORT-PIP Spring Heart at (6.2, 1.9), required 100 CU, contact PERCH-01; on fill dream_launch CH-02; Pip visual spring at (15.5, 2.8), Cloud Nest at (19.0, 6.2). |
| Limits and Sparks | Par **1** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 1. |
| Setter kits | 0 |
| Canonical solution | Launch 1: charge 31 CU at 25 degrees to land at PERCH-01. Transfer 100 CU into PORT-PIP; Pip launches to the Cloud Nest and RST-002 plays. |
| Teaching purpose | Reach the Spring Heart contact perch beside Pip's giant spring, charge fully and transfer 100 CU; the spring sends Pip gliding to the Cloud Nest. |
| Expected time (`ASM`) | 4.0 minutes; first-try target 80% (`ASM`) |
| Psych Rationale | Relatedness and competence: the player's stored energy directly enables another character's long-held dream, pairing mastery with warmth. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-02-01.json`; music `MUS-004`; story before `STB-007`; story after `STB-008`; restoration `RST-002` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 1 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

### `LVL-02-03` — Seed Over the Gap (Medium Story)

| Field | Content |
|---|---|
| Goal | Fill Sprig's Dream Planter with 200 CU across its two contact perches. |
| Layout | Left island with first contact perch; a 4.5 m wide middle island at top y=3.0 with the second contact perch; the floating garden and Sprig's launching cradle sit high right as a scripted destination. |
| Layout note | The planter shows two 100-CU ring halves; the first half stays lit as Pogo travels. Mid island has a soft amber landing pad. |
| Objects | START (2.0, 1.2); PERCH-01 (6.0, 1.2) and PERCH-02 (13.2, 3.0) both contact PORT-SPRIG; PORT-SPRIG Dream Planter at (9.8, 3.4), required 200 CU, on fill dream_launch CH-03; middle island S_mid top 3.0. |
| Limits and Sparks | Par **2** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 2. |
| Setter kits | 0 |
| Canonical solution | Launch 1: charge 31 CU at 25 degrees to PERCH-01; transfer 100 CU to PORT-SPRIG. Launch 2: charge 55 CU at 50 degrees to PERCH-02; transfer 100 CU; Sprig launches and RST-003 plays. |
| Teaching purpose | The Dream Planter needs 200 CU. Fill 100 CU from the left contact perch, launch to the middle contact perch, and send the second 100 CU to launch Sprig into the floating garden. |
| Expected time (`ASM`) | 5.0 minutes; first-try target 70% (`ASM`) |
| Psych Rationale | Autonomy and relatedness: splitting a shared goal across two places makes the island itself part of Sprig's dream. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-02-03.json`; music `MUS-004`; story before `STB-010`; story after `STB-011`; restoration `RST-003` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 2 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

### `LVL-03-02` — The Heart Asleep (Hard Story)

| Field | Content |
|---|---|
| Goal | Fill both 150 CU Heart Port lobes and wake Odo. |
| Layout | Left floor with left heart contact perch under SIPH-L; right floating platform at top y=3.5 with right heart contact perch under SIPH-R; two relay switches sit high along the two flight arcs. |
| Layout note | Odo's huge heart spring sits between the islands; left lobe glows coral, right lobe violet-sky. Each lobe shows two 75 CU segment marks and a small 150 CU label icon. |
| Objects | START (2.0, 1.2); REL-A1 (4.6, 4.2) channel A disables SIPH-L; PERCH-L (6.6, 1.2), SIPH-L at (6.6, 2.2) r=2.0, PORT-ODO-L at (8.2, 2.5) required 150, contact PERCH-L; REL-B1 (10.8, 5.0) channel B disables SIPH-R; PERCH-R (16.1, 3.5), SIPH-R at (16.0, 4.5) r=2.0, PORT-ODO-R at (14.9, 4.0) required 150, contact PERCH-R. |
| Limits and Sparks | Par **2** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 2. |
| Setter kits | 0 |
| Canonical solution | Launch 1: charge 45 CU at 70 degrees; pass REL-A1, land at PERCH-L; transfer 100 + 50 CU to PORT-ODO-L. Launch 2: charge 70 CU at 55 degrees; pass REL-B1, land at PERCH-R; transfer 100 + 50 CU to PORT-ODO-R; Odo wakes and RST-005 plays. |
| Teaching purpose | Each heart lobe needs 150 CU and each contact perch is inside a different Siphon Root's pull. Trigger Relay A on the first arc to free the left lobe, then Relay B on the second arc to free the right lobe. |
| Expected time (`ASM`) | 7.5 minutes; first-try target 50% (`ASM`) |
| Psych Rationale | Relatedness and mastery: the player literally recharges a giant's divided heart through two acts of care, and the midpoint reveal rewards completion. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-03-02.json`; music `MUS-005`; story before `STB-014`; story after `STB-015`; restoration `RST-005` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 2 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

### `LVL-04-04` — The Greatest Launch (Expert Spectacle)

| Field | Content |
|---|---|
| Goal | Trigger Relay A and Relay B, lock the parcel, fill the Side Port, reach the engine platform and fill the Spring Engine core with 300 CU. |
| Layout | Start floor; middle platform top y=2.4 with siphoned Side Port; first gate at x=12.0 opens when the parcel hits Relay B; second gate at x=15.2 opens when the Side Port fills; active Dream Membrane at (14.8, 2.6) launches Pogo through the second gate to the engine platform top y=4.8; Spring Engine core hangs above the engine platform. |
| Layout note | The Spring Engine dominates the right side as a giant brass-and-moss heart coil with three 100 CU ring segments. The Dream Membrane and the two gates glow in matching violet when Channel B completes. |
| Objects | START (2.0, 1.2); REL-A1 (6.5, 3.6) channel A disables SIPH-01 and launches B1 from (14.8, 3.6) at 9.0 m/s, 45 degrees; B1 passes REL-B1 (16.2, 4.6) channel B which opens GATE-01 (12.0, 2.4, 0.5, 3.6) and activates DM-01 at (14.8, 2.6) normal up; CRADLE-01 (20.6, 2.6); PERCH-02 (11.5, 2.4); PORT-SIDE at (11.0, 3.1) required 100, contact PERCH-02, opens GATE-02 (15.2, 3.0, 0.5, 3.0); PERCH-ENGINE (17.8, 4.8) on platform x=16.5-19.2; PORT-ENGINE at (17.8, 5.5), required 300, contact PERCH-ENGINE, on fill finale. |
| Limits and Sparks | Par **2** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= 2. |
| Setter kits | 0 |
| Canonical solution | Launch 1: charge 65 CU at 42 degrees; pass REL-A1, B1 passes REL-B1 and locks in CRADLE-01, land at PERCH-02. Transfer 100 CU to PORT-SIDE; GATE-02 opens. Launch 2: charge 30 CU at 25 degrees onto active DM-01; the membrane launches Pogo through GATE-02 to PERCH-ENGINE. Transfer 100 + 100 + 100 CU to PORT-ENGINE; the Spring Engine fires and RST-008 + STB-024 play. |
| Teaching purpose | Wake Channel A to free the side port and throw the parcel; the parcel passes Relay B to open the first gate. Fill the Side Port to open the second gate, launch onto the active Dream Membrane to reach the engine core, then give the engine 300 CU. |
| Expected time (`ASM`) | 12.0 minutes; first-try target 30% (`ASM`) |
| Psych Rationale | Competence, autonomy, relatedness and awe: every learned verb contributes, the whole cast is present, and the final act is giving energy rather than defeating anything. Evidence: Heuristic. |
| Data mapping | `data/levels/LVL-04-04.json`; music `MUS-008`; story before `STB-023`; story after `STB-024`; restoration `RST-008` |

**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: 2 player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.

**Sample coverage check:** the eight samples cover Tutorial, Easy, Medium, Hard and Expert tiers, and Tutorial, Standard, Story and Spectacle types; the full 16-level set in JSON covers all mechanics including setter placement (`01-03`, `03-04`, `04-03`), relay chains (`01-04`, `02-04`, `03-03`, `03-04`, `04-02`, `04-03`, `04-04`), siphons (`03-01`..`03-04`, `04-02`..`04-04`), Resonant Gel (`03-03`) and the Spring Engine finale (`04-04`).

## 5. Content pipeline

1. **Author in Unity:** a Level Definition ScriptableObject holds room bounds, start/end perches, solids, pads, ports, relays and receivers, sockets, bodies, cradles, siphons, gates, bridges, goal and canonical solution; the editor exports `spring-level/1` JSON for validation and diffing.
2. **Schema and reference validator:** `tools/validate_package.py` checks fields, IDs, references, sample count, story/music/restoration links and forbidden placeholders.
3. **Canonical replay verifier:** `tools/verify_level_solutions.py` checks launch bounds, placement limits, transfer capacities, port fills, relay activation, parcel flight and cradle locks, siphon suppression, membrane activation, goal completion and par.
4. **Unity physics replay (planned at bootstrap):** a PlayMode replay driver runs the canonical charge/angle inputs through `SpringCore2D` and records state hashes, contact points, port fills, cradle locks and rest perches. 100 repeated runs on two hardware classes must agree (REQ-034, TC-GP-020). Geometry is tuned until every canonical plan passes in the real step simulation.
5. **Human play check:** designer plays without hints, then with hints; QA checks readability, soft locks and whether the intended insight appears before frustration; playtest compares first-try success and time with the `ASM` targets.
6. **Rejection criteria:** unsolvable or non-reproducible; ambiguous aim or hidden required contact; soft lock without reset; hint mismatch; repeated idea with no new twist or emotional purpose; unreadable surface/port/channel state; over performance budget; first-try success below target for two playtest rounds without a design fix.
7. **Production rate (`ASM`):** 1.5 finished levels per designer-week including data validation, Unity replay and one human play check; one new mechanic greybox per two weeks before content scale.
8. **Versioning and rollback:** level IDs are stable; schema version bumps require migration; a bad level is rolled back by restoring its JSON and ScriptableObject from Git; saves store completion by level ID, never array index.

## 6. Post-launch content

N/A — no live-ops service, seasonal events, daily puzzles or paid DLC is in launch scope (premium one-time purchase, DEC-011). `release-legal.md` section 2 lists optional update ideas only as a business backlog, not promised live-service content.

## 7. Level acceptance criteria

- [x] Every level has an ID, tier, type, intended solution, par launch count and three-Spark thresholds.
- [x] Every launch level passes canonical event-level replay (`tools/verify_level_solutions.py`); full Unity physics replay is tracked as `TC-LVL-004` and `TC-GP-020`, `HOLD — verification pending` until a build exists.
- [x] Standard requires 5-10 full samples; 8 full samples are specified in section 4 and the other 8 are fully authored in JSON.
- [x] Every hint in `SCR-HINT-01` is generated from the same `canonicalSolution` data used by the replay verifier.
- [x] Difficulty curve shows ramps, relief levels and `ASM` first-try targets.
- [x] No level requires a paid hint or purchase; hints and auto-reset are free and unlimited.
- [x] No Relax type exists at launch; if one is added later it must have no fail state before shipping.
- [x] Target durations are marked `ASM`; playtest validation is tracked in `test-notes.md`.
- [x] All 16 JSON files are checked for canonical completion, soft-lock rules and broken references by the package validator.
- [x] **Compliance note:** level design requirements are satisfied at design level. Ballistic geometry, exact contacts, timing targets and duration validation remain `HOLD — verification pending` until the Unity prototype and playtests exist.
