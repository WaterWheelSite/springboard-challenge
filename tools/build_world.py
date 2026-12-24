"""Generate data/levels/*.json, levels.md and narrative.md from spec_world.py."""
from __future__ import annotations
import json
from pathlib import Path
from spec_world import (LEVELS, CHAPTERS, CAST, BEATS, BEAT_BY_ID, RESTORATIONS,
                        MYSTERY_BOXES, ROOM)
from verify_level_solutions import verify_all

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data" / "levels"


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def json_payload(level):
    return {
        "schema": "spring-level/1",
        "id": level["id"],
        "chapter": level["chapter"],
        "index": level["index"],
        "titleKey": level["titleKey"],
        "title": level["title"],
        "tier": level["tier"],
        "type": level["type"],
        "difficulty": level["difficulty"],
        "parLaunches": level["parLaunches"],
        "expectedMinutes": level["expectedMinutes"],
        "targetFirstTry": level["targetFirstTry"],
        "music": level["music"],
        "storyBefore": level["storyBefore"],
        "storyAfter": level["storyAfter"],
        "restoration": level["restoration"],
        "newElement": level["newElement"],
        "teaching": level["teaching"],
        "summary": level["summary"],
        "goalText": level["goalText"],
        "layout": level["layout"],
        "layoutNote": level["layoutNote"],
        "objectsDetail": level["objectsDetail"],
        "solutionText": level["solutionText"],
        "psychRationale": level["psychRationale"],
        "sample": level["sample"],
        "room": level["room"],
        "start": level["start"],
        "endPerch": level["endPerch"],
        "setterKits": level["setterKits"],
        "perches": level["perches"],
        "solids": level["solids"],
        "pads": level["pads"],
        "energyPorts": level["energyPorts"],
        "relays": level["relays"],
        "relayReceivers": level["relayReceivers"],
        "sockets": level["sockets"],
        "bodies": level["bodies"],
        "cradles": level["cradles"],
        "siphons": level["siphons"],
        "gates": level["gates"],
        "bridges": level["bridges"],
        "goal": level["goalSpec"],
        "completion": level["completion"],
        "starRules": {
            "one": "Complete the level goal.",
            "two": "Complete the level with zero manual Resets and zero auto-recalls.",
            "three": "Complete with zero Resets and zero auto-recalls AND complete with player-initiated launches <= parLaunches.",
        },
        "canonicalSolution": level["canonicalSolution"],
    }


def write_json():
    DATA.mkdir(parents=True, exist_ok=True)
    for lv in LEVELS:
        p = DATA / f"{lv['id']}.json"
        p.write_text(json.dumps(json_payload(lv), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(LEVELS)


PSYCH = {
    "LVL-01-01": "Curiosity and safety", "LVL-01-02": "Competence, shared cause",
    "LVL-01-03": "Autonomy, small ownership", "LVL-01-04": "Competence, chain surprise",
    "LVL-02-01": "Wonder, relatedness", "LVL-02-02": "Curiosity, surface reading",
    "LVL-02-03": "Relatedness, shared growth", "LVL-02-04": "Insight, spectacle",
    "LVL-03-01": "Synthesis, rule insight", "LVL-03-02": "Relatedness, focused mastery",
    "LVL-03-03": "Planning, synthesis", "LVL-03-04": "Earned pride, trust",
    "LVL-04-01": "Confidence, hope", "LVL-04-02": "Insight, machinery delight",
    "LVL-04-03": "Mastery, ownership", "LVL-04-04": "Awe, belonging, closure",
}


def beats_for(level):
    return [b for b in (level["storyBefore"], level["storyAfter"]) if b]


def write_levels_md():
    type_counts = {t: sum(1 for l in LEVELS if l["type"] == t) for t in ("Tutorial", "Standard", "Story", "Spectacle")}
    tier_counts = {t: sum(1 for l in LEVELS if l["tier"] == t) for t in ("Tutorial", "Easy", "Medium", "Hard", "Expert")}
    samples = [l for l in LEVELS if l["sample"]]
    lines = []
    lines.append("# Levels and Content Design — Springboard Challenge: The Little Thing That Could")
    lines.append("")
    lines.append("Owner of the 16-level launch scope, difficulty curve, `spring-level/1` data format, full sample levels, content pipeline and level acceptance criteria. Mechanics and physics rules are owned by `mechanics.md` and `simulation.md`; story beats by `narrative.md`; feedback by `reward-map.md`; asset IDs by `art-assets.md`.")
    lines.append("")
    lines.append("## 1. Structure")
    lines.append("")
    lines.append("- **Chapters:** 4 (`CHAP-01`..`CHAP-04`), 4 handcrafted levels each, **16 levels total** (`LVL-01-01`..`LVL-04-04`).")
    lines.append(f"- **Content types:** Tutorial {type_counts['Tutorial']} (`LVL-01-01`, `LVL-01-02`), Standard {type_counts['Standard']} (`01-03`, `02-02`, `03-01`, `03-03`, `04-02`, `04-03`), Story {type_counts['Story']} (`01-04`, `02-01`, `02-03`, `03-02`, `03-04`, `04-01`), Spectacle {type_counts['Spectacle']} (`02-04`, `04-04`).")
    lines.append(f"- **Difficulty tiers:** Tutorial {tier_counts['Tutorial']}, Easy {tier_counts['Easy']}, Medium {tier_counts['Medium']}, Hard {tier_counts['Hard']}, Expert {tier_counts['Expert']}. No Relax, Daily, Endless or Bonus type exists at launch: this is a finite handcrafted story adventure with no timers, dailies or generated content.")
    lines.append("- **Relief after ramps:** lower-load Medium levels follow each Hard/Expert ramp: `LVL-03-01` after Hard `LVL-02-04`, `LVL-04-01` after Expert `LVL-03-04`, and `LVL-02-02`/`LVL-02-03` keep the first two Chapter 2 steps at Medium before the Hard spectacle. Every level allows unlimited free Resets and hints, and has no health, timer or score penalty.")
    sample_list = [l["id"] for l in samples]
    lines.append(f"- **Full samples:** Standard requires 5-10 full samples; **{len(samples)}** levels are marked `sample=true` and specified in full in section 4: " + ", ".join(f"`{s}`" for s in sample_list) + ". The remaining levels are fully authored in `data/levels/` and covered by the launch map, canonical replay and package validator.")
    lines.append("- **No timer, no daily gate, no purchase gate:** each level has a target par launch count (player-initiated compressions) and three Spark conditions; stars are mastery badges, never currency or an unlock requirement.")
    lines.append("- **Set-piece cadence:** a new object, material or verb appears every 1-2 levels in Chapter 1-2 and every 2-3 levels in Chapter 3-4; Chapter 4 remixes established verbs rather than adding unrelated systems.")
    lines.append("")
    lines.append("### Chapter overview")
    lines.append("")
    lines.append("| Chapter | Title | Location | Levels | Summary | Restorations |")
    lines.append("|---|---|---|---|---|---|")
    for c in CHAPTERS:
        lines.append(f"| `{c['id']}` | {c['title']} | {c['location']} | {c['range']} | {md(c['summary'])} | {c['restoration']} |")
    lines.append("")
    lines.append("### Launch map")
    lines.append("")
    lines.append("| Level | Title | Ch. | Tier / type | Par launches | Setter kits | New idea | Teaching purpose | Restorations | Story before / after |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for l in LEVELS:
        story = ", ".join(beats_for(l)) or "N/A"
        lines.append(f"| `{l['id']}` | {md(l['title'])} | {l['chapter']} | {l['tier']} / {l['type']} | {l['parLaunches']} | {l['setterKits']} | {md(l['newElement'])} | {md(l['teaching'])} | {l['restoration'] or 'N/A'} | {story} |")
    lines.append("")
    lines.append("## 2. Difficulty curve")
    lines.append("")
    lines.append("Targets are `ASM` starting values to validate in prototype and vertical-slice playtests. The ramp rises over two or three levels, then gives a lower-load level or a clean new idea in a safe shape. First-try targets fall from 95% in the tutorial to 30% in the finale; hints, auto-reset and assist are always free.")
    lines.append("")
    lines.append("| Level | Tier | Type | Par | Target first-try (`ASM`) | Avg. time (`ASM`) | Psych target | New element / notes |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for l in LEVELS:
        lines.append(f"| `{l['id']}` | {l['tier']} | {l['type']} | {l['parLaunches']} | {l['targetFirstTry']} | {l['expectedMinutes']} min | {md(PSYCH[l['id']])} | {md(l['newElement'])} |")
    lines.append("")
    lines.append("### Emotional arc per level")
    lines.append("")
    lines.append("Every level follows the arc owned by `references/game-feel-and-reward.md`: Setup (clear goal card and one new object), Struggle (aiming and reading the route), Insight (the intended chain becomes visible), Payoff (level solved sequence and three-Spark card), Afterglow (warm character reaction and a quiet beat), Teaser (next level or restoration preview, never a trap). `SCR-LEVEL-INTRO-01` previews the exact goal, par launch count, setter kits and whether a Dream Launch or restoration follows; previews always match delivered content.")
    lines.append("")
    lines.append("## 3. Content unit data format — `spring-level/1`")
    lines.append("")
    lines.append("Each level is stored as JSON under `data/levels/<level-id>.json`. All 16 launch levels are present and validate against the field and state rules below. Coordinates are design `ASM` values in metres (origin bottom-left; room 22.0 x 12.4 m; +x right; +y up). The canonical solution is an event-level plan checked by `tools/verify_level_solutions.py`; exact ballistic timing is tuned in Unity and verified by the planned physics replay test.")
    lines.append("")
    lines.append("| Field | Rule |")
    lines.append("|---|---|")
    lines.append("| `schema` | Must be `spring-level/1`. |")
    lines.append("| `id` | Unique `LVL-<chapter>-<index>`; 16 values `LVL-01-01`..`LVL-04-04`. |")
    lines.append("| `chapter`, `index` | Integer chapter 1-4 and index 1-4 matching the ID. |")
    lines.append("| `titleKey`, `title` | Localization key and English working title. |")
    lines.append("| `tier`, `type`, `difficulty` | Allowed enums: tier `Tutorial/Easy/Medium/Hard/Expert`; type `Tutorial/Standard/Story/Spectacle`. |")
    lines.append("| `parLaunches` | Integer 1-6; equals the canonical number of player-initiated launches. Socket bounces are not counted as player launches. |")
    lines.append("| `expectedMinutes`, `targetFirstTry` | Positive starting values labelled `ASM` until playtest; never used by runtime rules. |")
    lines.append("| `music`, `storyBefore`, `storyAfter`, `restoration` | Existing IDs from `animation-audio.md` and `narrative.md`; `null` where not applicable. |")
    lines.append("| `room`, `start`, `endPerch`, `setterKits` | Room size 22.0 x 12.4 m and gravity 16.0 m/s²; `start` is a named perch with id `START`; `endPerch` is named `END` or `null`; `setterKits` is 0-2. |")
    lines.append("| `perches` | Named reference points `{id, pos}` used by goals, ports, sockets and canonical landings. |")
    lines.append("| `solids` | Axis-aligned terrain rectangles `{id, x, y, w, h}`; top faces are walkable anchors, side faces are walls, bottom faces are ceilings. |")
    lines.append("| `pads` | Elastic/anchor segments `{id, kind, a, b, normal, requiresChannel}`; kind is `bounce_moss/cloud_puff/resonant_gel/dream_membrane/still_amber`; `requiresChannel` is `A/B/C` for a Dream Membrane or `null`. |")
    lines.append("| `energyPorts` | `{id, name, pos, requiredCU, contactPerches, onFill}`; requiredCU is a multiple of 10; `onFill` uses `open_gate:<gate>`, `dream_launch:<CH>`, `heart_lobe:left|right` or `finale:<key>`. Pogo transfers only while anchored at a listed contact perch. |")
    lines.append("| `relays` | `{id, pos, radius, channel}` with channel `A/B/C`; entering the radius in flight activates the channel once. |")
    lines.append("| `relayReceivers` | `{id, channel, action, target, params?}`; action is `open_gate`, `extend_bridge`, `activate_membrane`, `deactivate_siphon` or `launch_body` (params: speed 1-18 m/s, angle 0-360°). |")
    lines.append("| `sockets` | `{id, pos, launchAngleDeg, launchSpeed, radius, nearPerches}`; placing/retrieving requires standing at a listed near perch; landing on a placed spring launches along its fixed arrow without consuming a player launch. |")
    lines.append("| `bodies`, `cradles` | Movable parcels `{id, kind, pos, radius}`; cradles `{id, pos, radius, matchesBody}`. A cradle locks only its matching body while the body is flying. |")
    lines.append("| `siphons` | `{id, pos, radius, blocksCharge, initiallyActive, deactivatedByChannel}`; while active, Pogo cannot gain charge inside the radius; a matching `deactivate_siphon` receiver switches it off for the attempt. |")
    lines.append("| `gates`, `bridges` | Gate `{id, rect, initiallyOpen}` blocks movement until opened; bridge `{id, rect, initiallyExtended}` becomes solid when extended. |")
    lines.append("| `goal`, `completion` | `goal` holds required port IDs, cradle IDs, relay IDs and `requirePogoEnd`; `completion` names the ending event (`reach_exit`, `dream_launch`, `heart_awake`, `story_restore`, `finale`) with `character`, `restoration` and label. |")
    lines.append("| `canonicalSolution` | Ordered ops: `launch {chargeCU 5-100, angleDeg 0-360}`, `land {perch}`, `end_at {perch}`, `transfer {port, amountCU 1-100, at}`, `place/retrieve {socket, at}`, `socket_bounce {socket}`, `pad_bounce {pad}`, `hit_relay {relay, by:'pogo'|'body:<id>'}`, `cradle {cradle, body}`. |")
    lines.append("| `starRules` | Fixed rules: 1 Spark = complete goal; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls AND player launches <= parLaunches. |")
    lines.append("")
    lines.append("**Validation rules:** unique IDs; all referenced perch, port, socket, relay, receiver, body, cradle, siphon, gate, bridge and pad IDs exist and are compatible; canonical launches stay in 5-100 CU and 0-360°; transfer amounts never exceed 100 CU per action or the port's remaining capacity; a port fills only from a contact perch while Pogo is not in flight; Port on-fill actions resolve exactly once; relays trigger once per channel; bodies launch only from rest; cradles lock only flying matching bodies; siphons suppress charging until a matching receiver fires; sockets hold at most `setterKits` placed springs; placed sockets launch only when landed on; Dream Membranes bounce only after their channel is active; goal conditions all become true on the last canonical operation; par equals canonical player launches.")
    lines.append("")
    lines.append("**Example file:** [`data/levels/LVL-01-01.json`](data/levels/LVL-01-01.json). All 16 JSON files follow the same shape.")
    lines.append("")
    lines.append("## 4. Full sample levels")
    lines.append("")
    for l in samples:
        lines.append(f"### `{l['id']}` — {l['title']} ({l['tier']} {l['type']})")
        lines.append("")
        lines.append("| Field | Content |")
        lines.append("|---|---|")
        lines.append(f"| Goal | {md(l['goalText'])} |")
        lines.append(f"| Layout | {md(l['layout'])} |")
        lines.append(f"| Layout note | {md(l['layoutNote'])} |")
        lines.append(f"| Objects | {md(l['objectsDetail'])} |")
        lines.append(f"| Limits and Sparks | Par **{l['parLaunches']}** player launches; no timer or fail count. 1 Spark = complete; 2 Sparks = complete with zero Resets/auto-recalls; 3 Sparks = zero Resets/auto-recalls and launches <= {l['parLaunches']}. |")
        lines.append(f"| Setter kits | {l['setterKits']} |")
        lines.append(f"| Canonical solution | {md(l['solutionText'])} |")
        lines.append(f"| Teaching purpose | {md(l['teaching'])} |")
        lines.append(f"| Expected time (`ASM`) | {l['expectedMinutes']} minutes; first-try target {l['targetFirstTry']} (`ASM`) |")
        lines.append(f"| Psych Rationale | {md(l['psychRationale'])} |")
        lines.append(f"| Data mapping | `data/levels/{l['id']}.json`; music `{l['music']}`; story before `{l['storyBefore'] or 'N/A'}`; story after `{l['storyAfter'] or 'N/A'}`; restoration `{l['restoration'] or 'N/A'}` |")
        lines.append("")
        lines.append(f"**Three-Spark check:** `tools/verify_level_solutions.py` replays the canonical events: {l['parLaunches']} player launches, all required ports/cradles/relays and the goal, with zero resets, so all three Sparks are reachable at design level.")
        lines.append("")
    lines.append("**Sample coverage check:** the eight samples cover Tutorial, Easy, Medium, Hard and Expert tiers, and Tutorial, Standard, Story and Spectacle types; the full 16-level set in JSON covers all mechanics including setter placement (`01-03`, `03-04`, `04-03`), relay chains (`01-04`, `02-04`, `03-03`, `03-04`, `04-02`, `04-03`, `04-04`), siphons (`03-01`..`03-04`, `04-02`..`04-04`), Resonant Gel (`03-03`) and the Spring Engine finale (`04-04`).")
    lines.append("")
    lines.append("## 5. Content pipeline")
    lines.append("")
    lines.append("1. **Author in Unity:** a Level Definition ScriptableObject holds room bounds, start/end perches, solids, pads, ports, relays and receivers, sockets, bodies, cradles, siphons, gates, bridges, goal and canonical solution; the editor exports `spring-level/1` JSON for validation and diffing.")
    lines.append("2. **Schema and reference validator:** `tools/validate_package.py` checks fields, IDs, references, sample count, story/music/restoration links and forbidden placeholders.")
    lines.append("3. **Canonical replay verifier:** `tools/verify_level_solutions.py` checks launch bounds, placement limits, transfer capacities, port fills, relay activation, parcel flight and cradle locks, siphon suppression, membrane activation, goal completion and par.")
    lines.append("4. **Unity physics replay (planned at bootstrap):** a PlayMode replay driver runs the canonical charge/angle inputs through `SpringCore2D` and records state hashes, contact points, port fills, cradle locks and rest perches. 100 repeated runs on two hardware classes must agree (REQ-034, TC-GP-020). Geometry is tuned until every canonical plan passes in the real step simulation.")
    lines.append("5. **Human play check:** designer plays without hints, then with hints; QA checks readability, soft locks and whether the intended insight appears before frustration; playtest compares first-try success and time with the `ASM` targets.")
    lines.append("6. **Rejection criteria:** unsolvable or non-reproducible; ambiguous aim or hidden required contact; soft lock without reset; hint mismatch; repeated idea with no new twist or emotional purpose; unreadable surface/port/channel state; over performance budget; first-try success below target for two playtest rounds without a design fix.")
    lines.append("7. **Production rate (`ASM`):** 1.5 finished levels per designer-week including data validation, Unity replay and one human play check; one new mechanic greybox per two weeks before content scale.")
    lines.append("8. **Versioning and rollback:** level IDs are stable; schema version bumps require migration; a bad level is rolled back by restoring its JSON and ScriptableObject from Git; saves store completion by level ID, never array index.")
    lines.append("")
    lines.append("## 6. Post-launch content")
    lines.append("")
    lines.append("N/A — no live-ops service, seasonal events, daily puzzles or paid DLC is in launch scope (premium one-time purchase, DEC-011). `release-legal.md` section 2 lists optional update ideas only as a business backlog, not promised live-service content.")
    lines.append("")
    lines.append("## 7. Level acceptance criteria")
    lines.append("")
    lines.append("- [x] Every level has an ID, tier, type, intended solution, par launch count and three-Spark thresholds.")
    lines.append("- [x] Every launch level passes canonical event-level replay (`tools/verify_level_solutions.py`); full Unity physics replay is tracked as `TC-LVL-004` and `TC-GP-020`, `HOLD — verification pending` until a build exists.")
    lines.append("- [x] Standard requires 5-10 full samples; 8 full samples are specified in section 4 and the other 8 are fully authored in JSON.")
    lines.append("- [x] Every hint in `SCR-HINT-01` is generated from the same `canonicalSolution` data used by the replay verifier.")
    lines.append("- [x] Difficulty curve shows ramps, relief levels and `ASM` first-try targets.")
    lines.append("- [x] No level requires a paid hint or purchase; hints and auto-reset are free and unlimited.")
    lines.append("- [x] No Relax type exists at launch; if one is added later it must have no fail state before shipping.")
    lines.append("- [x] Target durations are marked `ASM`; playtest validation is tracked in `test-notes.md`.")
    lines.append("- [x] All 16 JSON files are checked for canonical completion, soft-lock rules and broken references by the package validator.")
    lines.append("- [x] **Compliance note:** level design requirements are satisfied at design level. Ballistic geometry, exact contacts, timing targets and duration validation remain `HOLD — verification pending` until the Unity prototype and playtests exist.")
    lines.append("")
    (DOCS / "levels.md").write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


def write_narrative_md():
    lines = []
    lines.append("# Narrative and World — Springboard Challenge: The Little Thing That Could")
    lines.append("")
    lines.append("Owner of premise, world rules, cast, story beats, mystery boxes and visible restorations. Story beats are `STB-001..STB-024`; each has exactly two short lines delivered on `SCR-STORY-01`, is skippable and is replayable from `SCR-JOURNAL-01`. Every quoted line is at most 72 English characters.")
    lines.append("")
    lines.append("## 1. Premise, player role, tone and world rules")
    lines.append("")
    lines.append("**Premise:** In Bounceria, enormous living springs once stored the world's natural motion and returned it as lift, light, travel and bounce. When the springs lost their elasticity, buildings became unreachable, floating islands drifted down, and creatures stopped trying to reach the places they once dreamed of. Pogo, a tiny spring creature, wakes in an abandoned workshop and discovers he can compress to store elastic energy, release it in an aimed launch, and transfer stored energy into other springs, ports and dreams.")
    lines.append("")
    lines.append("**Player role:** Pogo — a small coral spring ball with mechanical legs who travels by charging, aiming and launching, cannot walk freely, and can give energy only from an anchored contact perch. He is not a chosen one; he is simply the first small creature willing to try a push.")
    lines.append("")
    lines.append("**Tone:** warm, tactile, playful and quietly moving; family-friendly for a 10+ audience; no violence, gore, horror, humiliation, guilt or sarcasm. There is no villain: the Spring Engine did what it was built to do — keep unused potential safe — and simply forgot how to give it back.")
    lines.append("")
    lines.append("**World rules:**")
    lines.append("- Every creature and mechanism in Bounceria has a **potential spring**: stored energy shaped by something it still hopes to do.")
    lines.append("- Pogo's compression stores 0-100 **Coil Units (CU)**. Releasing a launch converts stored CU to speed; Pogo arrives with 0 CU, so energy transfer always happens from a charged, anchored position at a contact perch.")
    lines.append("- **Energy Ports** are spring hearts, bulbs, planters and machine intakes. Filling them at listed contact perches triggers their linked gate, dream launch or machine.")
    lines.append("- **Relay Channels A/B/C** are living spring switches. One moving body passing through a switch wakes every linked receiver on the same channel once: gates, bridges, parcel launchers, Siphon Roots or Dream Membranes.")
    lines.append("- **Siphon Roots** are thirsty brass-and-briar taps built by the old network. While active, their pull stops Pogo gaining charge inside the ring; hitting the linked relay switches the root off for that attempt without hurting anyone.")
    lines.append("- **Dream Launches** are safe scripted launches: once the linked port is full, the creature's own spring carries them along a golden arc to their dream. The launch cannot miss and cannot be failed.")
    lines.append("- The original **Spring Engine** was built by Fen to collect the world's unused potential during lean seasons and give it back when the world needed a push. It became stuck open, collecting dreams faster than it returned them.")
    lines.append("- The world changes visibly at eight restoration milestones (`RST-001`..`RST-008`). There is one warm ending; no ending is ranked, paid or gated behind optional mastery.")
    lines.append("")
    lines.append("## 2. Cast")
    lines.append("")
    lines.append("| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for c in CAST:
        wfc = f"**Want:** {c['want']} **Flaw:** {c['flaw']} **Change:** {c['change']}"
        lines.append(f"| `{c['id']}` | {c['name']} | {c['role']} | {md(wfc)} | {md(c['personality'])} | {md(c['visual'])} | {md(c['behaviour'])} | {md(c['sound'])} |")
    lines.append("")
    lines.append("## 3. Story arc")
    lines.append("")
    lines.append("| Story IDs | Beat | Level range / chapter | What changes in the game world | Emotional purpose |")
    lines.append("|---|---|---|---|---|")
    lines.append("| `STB-001`..`STB-006` | Hook and first restoration | `LVL-01-01`..`LVL-01-04` · `CHAP-01` | The abandoned workshop lamps wake, the Waking Bell rings, practice rails glow and a path to the floating islands appears; Pip calls from above. | Safety, curiosity and the promise that small pushes restore real places. |")
    lines.append("| `STB-007`..`STB-012` | Rising action and second restoration arc | `LVL-02-01`..`LVL-02-04` · `CHAP-02` | Pip flies to the Cloud Nest, Sprig grows the bridge tree connecting two islands, and the islands' clockwork turns again; warm motes are seen sinking below. | Wonder, companionship and the first hint that the network is taking something. |")
    lines.append("| `STB-013`..`STB-015` | Midpoint reframe | `LVL-03-01`..`LVL-03-02` · `CHAP-03` | Siphon Roots are explained and switched off; Odo wakes and reveals the network was built to keep unused dreams safe, then forgot how to return them. | Compassionate surprise; the world's brokenness is a misunderstanding to heal, not a villain to defeat. |")
    lines.append("| `STB-016`..`STB-018` | Rising resolve | `LVL-03-03`..`LVL-03-04` · `CHAP-03` | Resonant Gel answers Pogo's push; Odo lifts the fallen archive door and the road to the original engine rises. | Trust, synthesis and earned momentum. |")
    lines.append("| `STB-019`..`STB-023` | Falling action and final preparation | `LVL-04-01`..`LVL-04-04` · `CHAP-04` | Fen's workshop wakes, the engine's purpose is explained, and Pip, Sprig and Odo gather to push with Pogo. | Forgiveness, shared agency and steady courage before the finale. |")
    lines.append("| `STB-024` | Ending and closure | After `LVL-04-04` · `CHAP-04` | The Spring Engine opens; dream-light arcs across Bounceria, islands rise, creatures bounce home and every restoration remains visible on the Dream Map. | Warm closure; the smallest creature's push completes a world-sized launch. |")
    lines.append("")
    lines.append("## 4. Story delivery")
    lines.append("")
    lines.append("| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |")
    lines.append("|---|---|---|---|---|---|---|")
    for b in BEATS:
        text = f'{b["speaker1"]}: "{b["line1"]}" / {b["speaker2"]}: "{b["line2"]}"'
        lines.append(f"| `{b['id']}` | {md(b['location'])} | {md(b['speaker1'] + ' / ' + b['speaker2'])} | {text} | Yes | {md(b['purpose'])} | {md(b['pair'])} |")
    lines.append("")
    lines.append("`STB-024` plays on `SCR-STORY-01` after the `LVL-04-04` finale restoration and before the Journal/credits prompt; it is the only ending and is not gated by Sparks or optional choices.")
    lines.append("")
    lines.append("## 5. Mystery boxes")
    lines.append("")
    lines.append("| World | Mystery question | Planted at | Recalled at | Answered at |")
    lines.append("|---|---|---|---|---|")
    for m in MYSTERY_BOXES:
        lines.append(f"| {md(m['world'])} | {md(m['question'])} | `{m['planted']}` | `{m['recalled']}` | `{m['answered']}` |")
    lines.append("")
    lines.append("## 6. Visible world changes at restoration milestones")
    lines.append("")
    lines.append("| Restoration ID | Title | After level | Chapter | What changes in the game world | Art overlay | Animation | Sound | Caption |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for r in RESTORATIONS:
        lines.append(f"| `{r['id']}` | {md(r['title'])} | `{r['after']}` | `{r['chapter']}` | {md(r['change'])} | `{r['art']}` | `{r['anim']}` | `{r['sound']}` | {md(r['caption'])} |")
    lines.append("")
    lines.append("Restoration state is written to the save before its animation begins; skipping `SCR-STORY-01` or `SCR-RESTORE-01`, or quitting during the animation, never loses restored progress. Each chapter's Dream Map backdrop swaps to its restored visual state after its final restoration (`RST-001`, `RST-004`, `RST-006`, `RST-008`).")
    lines.append("")
    lines.append("## 7. Delivery format and narrative state")
    lines.append("")
    lines.append("- **Localization keys:** every line uses `story.stb_<nnn>.l1` and `story.stb_<nnn>.l2`; speaker names use `char.<id>.name`; captions use `restoration.<id>.caption`; the ending uses `story.ending_01.l1/.l2`; all UI microcopy uses `ui.*` keys. No story or UI text is baked into art.")
    lines.append("- **Skippable and replayable:** every `STB-*` appears on `SCR-STORY-01` with a visible **Skip (Esc / Gamepad B)** control, a two-dot line indicator and a 350 ms advance debounce. First view adds the beat to `seenStoryBeats`; skipped beats are still marked seen and remain replayable from `SCR-JOURNAL-01` → Story tab.")
    lines.append("- **State variables in `save_v1.json`:** `seenStoryBeats` (set of STB IDs), `seenRestorations` (set of RST IDs), `unlockedCharacters` (set of CH IDs), `tutorialSeen` (set of tutorial step IDs), `tutorialSkipped` (bool), `journalPagesRead` (set of CH IDs) and `finaleSeen` (bool). None gate access, difficulty, Sparks or purchases.")
    lines.append("- **Continuity validation:** `tools/validate_package.py` checks that all 24 beats exist, each has exactly two quoted lines of at most 72 characters, every level's `storyBefore`/`storyAfter` resolves to an existing beat, every cast ID is used, every restoration maps to an existing level, art, animation and sound ID, and every mystery box reference resolves.")
    lines.append("- **Voice and captions:** no spoken voice acting; all character sounds are wordless tones, and the story text is the caption. Sound-off and reduced-motion modes show identical text.")
    lines.append("")
    lines.append("## 8. Ending and world state")
    lines.append("")
    lines.append("After `LVL-04-04` fills the Spring Engine, `ANM-WORLD-008` plays while `STB-024` is shown. Every restoration overlay remains visible on the Dream Map, all five Journal pages are unlocked for replay and the Dreamkeeper badge shows truthful Spark completion. The ending is warm, single and unhurried; there is no choice screen, best ending, paid epilogue or guilt copy.")
    lines.append("")
    lines.append("## 9. Acceptance criteria")
    lines.append("")
    lines.append("- [x] Every character has a want, flaw and change; five cast members cover protagonist, two dreamers, the gentle giant and the inventor.")
    lines.append("- [x] Every beat maps to a level or screen, is skippable, is at most two short lines (checked at most 72 characters each) and is replayable from the Journal.")
    lines.append("- [x] Every chapter's mystery box is planted, recalled and answered in the table in section 5.")
    lines.append("- [x] Story text lives in localization keys, not baked into art.")
    lines.append("- [x] Characters appear in animation, sound and asset tables (`ANM-CH-*`, `SFX-CHAR-*`, `AST-CHAR-*`, `AST-PORTRAIT-*`).")
    lines.append("- [x] No guilt, shame, panic or scary content beyond the intended 10+ audience; the Spring Engine is a misunderstood machine, not a villain; the ending is dignified.")
    lines.append("- [x] **Compliance note:** narrative and world requirements are satisfied at design level. Final text proofreading, age-rating sign-off and localization review remain `HOLD — verification pending` until the build and legal review exist.")
    lines.append("")
    (DOCS / "narrative.md").write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


if __name__ == "__main__":
    errs, _ = verify_all()
    if errs:
        for e in errs:
            print("ERROR:", e)
        raise SystemExit(1)
    njson = write_json()
    nl = write_levels_md()
    nn = write_narrative_md()
    print(f"Wrote {njson} level JSON files, levels.md ({nl} lines) and narrative.md ({nn} lines)")
