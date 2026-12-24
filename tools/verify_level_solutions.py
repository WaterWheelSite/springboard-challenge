#!/usr/bin/env python3
"""Verify every canonical Springboard Challenge level plan at design-event level.

Checks rule-state transitions for compression launches, Pocket Springs, energy transfer,
relay channels, movable parcels, cradles, siphon suppression, elastic pads and goals against
`spring-level/1` data. Ballistic geometry and contact timing are checked in Unity production
tests (TC-LVL-004, TC-GP-020); this verifier proves the authored event plan is internally
consistent and reaches the three-Spark conditions.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spec_world import LEVELS, RESTORE_BY_ID, CAST_BY_ID  # noqa: E402

VALID_PAD_ELASTIC = {"bounce_moss", "cloud_puff", "resonant_gel", "dream_membrane"}
VALID_PAD_ANCHOR = {"still_amber"}
VALID_KINDS = {"bounce_moss", "cloud_puff", "resonant_gel", "dream_membrane", "still_amber"}
CHANNELS = {"A", "B", "C"}


def _unique(ids, label, lid, errors):
    seen = set()
    for i in ids:
        if i in seen:
            errors.append(f"{lid}: duplicate {label} id {i}")
        seen.add(i)


def verify_level(level, beat_ids=None, restore_ids=None, cast_ids=None):
    errors = []
    lid = level["id"]
    if not re.fullmatch(r"LVL-0[1-4]-0[1-4]", lid):
        errors.append(f"{lid}: invalid level id")
    par = level["parLaunches"]
    if not (1 <= par <= 6):
        errors.append(f"{lid}: parLaunches {par} outside 1..6")

    solid_ids = {s["id"] for s in level["solids"]}
    pads = {p["id"]: p for p in level["pads"]}
    ports = {p["id"]: p for p in level["energyPorts"]}
    relays = {r["id"]: r for r in level["relays"]}
    receivers = level["relayReceivers"]
    sockets = {s["id"]: s for s in level["sockets"]}
    bodies = {b["id"]: b for b in level["bodies"]}
    cradles = {c["id"]: c for c in level["cradles"]}
    siphons = {s["id"]: s for s in level["siphons"]}
    gates = {g["id"]: g for g in level["gates"]}
    bridges = {b["id"]: b for b in level["bridges"]}
    perches = {p["id"]: p for p in level["perches"]}
    start_id = level["start"]["id"]
    endp = level["endPerch"]
    gs = level.get("goalSpec", level.get("goal"))

    _unique([s["id"] for s in level["solids"]], "solid", lid, errors)
    _unique([p["id"] for p in level["pads"]], "pad", lid, errors)
    _unique([p["id"] for p in level["energyPorts"]], "port", lid, errors)
    _unique([r["id"] for r in level["relays"]], "relay", lid, errors)
    _unique([r["id"] for r in receivers], "receiver", lid, errors)
    _unique([s["id"] for s in level["sockets"]], "socket", lid, errors)
    _unique([b["id"] for b in level["bodies"]], "body", lid, errors)
    _unique([c["id"] for c in level["cradles"]], "cradle", lid, errors)
    _unique([s["id"] for s in level["siphons"]], "siphon", lid, errors)
    _unique([g["id"] for g in level["gates"]], "gate", lid, errors)
    _unique([b["id"] for b in level["bridges"]], "bridge", lid, errors)
    _unique(list(perches), "perch", lid, errors)

    if start_id not in perches:
        errors.append(f"{lid}: start id {start_id} missing from perches")
    if endp is not None and endp["id"] not in perches:
        errors.append(f"{lid}: endPerch {endp['id']} missing from perches")
    if gs["requirePogoEnd"] and endp is None:
        errors.append(f"{lid}: goal requires Pogo end but endPerch is null")
    if not (1 <= level["room"]["width"] <= 24 and 1 <= level["room"]["height"] <= 14):
        errors.append(f"{lid}: room bounds outside design envelope")
    for s in level["solids"]:
        if s["w"] <= 0 or s["h"] <= 0:
            errors.append(f"{lid}: solid {s['id']} has non-positive size")
    for p in level["pads"]:
        if p["kind"] not in VALID_KINDS:
            errors.append(f"{lid}: pad {p['id']} unknown kind {p['kind']}")
        if p["requiresChannel"] is not None and p["requiresChannel"] not in CHANNELS:
            errors.append(f"{lid}: pad {p['id']} bad requiresChannel")
        if len(p["a"]) != 2 or len(p["b"]) != 2 or len(p["normal"]) != 2:
            errors.append(f"{lid}: pad {p['id']} bad geometry")
        elif p["a"] == p["b"]:
            errors.append(f"{lid}: pad {p['id']} zero length")

    for p in ports.values():
        if p["requiredCU"] <= 0 or p["requiredCU"] % 10 != 0:
            errors.append(f"{lid}: port {p['id']} requiredCU must be positive multiple of 10")
        if not p["contactPerches"]:
            errors.append(f"{lid}: port {p['id']} has no contact perch")
        for c in p["contactPerches"]:
            if c not in perches:
                errors.append(f"{lid}: port {p['id']} unknown contact perch {c}")
        for act in p["onFill"]:
            if act.startswith("open_gate:"):
                if act.split(":", 1)[1] not in gates:
                    errors.append(f"{lid}: port {p['id']} opens unknown gate {act}")
            elif act.startswith("dream_launch:"):
                if cast_ids is not None and act.split(":", 1)[1] not in cast_ids:
                    errors.append(f"{lid}: port {p['id']} launches unknown character {act}")
            elif act.startswith("heart_lobe:"):
                if act.split(":", 1)[1] not in ("left", "right"):
                    errors.append(f"{lid}: port {p['id']} bad heart lobe action {act}")
            elif act.startswith("finale:"):
                pass
            else:
                errors.append(f"{lid}: port {p['id']} unknown onFill action {act}")

    for r in relays.values():
        if r["channel"] not in CHANNELS:
            errors.append(f"{lid}: relay {r['id']} bad channel {r['channel']}")
    for rr in receivers:
        if rr["channel"] not in CHANNELS:
            errors.append(f"{lid}: receiver {rr['id']} bad channel {rr['channel']}")
        a, t = rr["action"], rr["target"]
        if a == "open_gate":
            if t not in gates:
                errors.append(f"{lid}: receiver {rr['id']} unknown gate {t}")
        elif a == "extend_bridge":
            if t not in bridges:
                errors.append(f"{lid}: receiver {rr['id']} unknown bridge {t}")
        elif a == "activate_membrane":
            if t not in pads or pads[t]["kind"] != "dream_membrane":
                errors.append(f"{lid}: receiver {rr['id']} target {t} is not a dream_membrane")
        elif a == "deactivate_siphon":
            if t not in siphons:
                errors.append(f"{lid}: receiver {rr['id']} unknown siphon {t}")
        elif a == "launch_body":
            if t not in bodies:
                errors.append(f"{lid}: receiver {rr['id']} unknown body {t}")
            params = rr.get("params", {})
            if not (1.0 <= params.get("speed", 0) <= 18.0) or not (0 <= params.get("angleDeg", -1) <= 360):
                errors.append(f"{lid}: receiver {rr['id']} invalid body launch params")
        else:
            errors.append(f"{lid}: receiver {rr['id']} unknown action {a}")

    for s in sockets.values():
        if not (1.0 <= s["launchSpeed"] <= 18.0) or not (0 <= s["launchAngleDeg"] <= 360):
            errors.append(f"{lid}: socket {s['id']} invalid launch vector")
        if not s["nearPerches"]:
            errors.append(f"{lid}: socket {s['id']} has no near perches")
        for n in s["nearPerches"]:
            if n not in perches:
                errors.append(f"{lid}: socket {s['id']} unknown near perch {n}")
    for c in cradles.values():
        if c["matchesBody"] not in bodies:
            errors.append(f"{lid}: cradle {c['id']} unknown body {c['matchesBody']}")
    for s in siphons.values():
        if s["deactivatedByChannel"] not in CHANNELS:
            errors.append(f"{lid}: siphon {s['id']} bad channel")
        if s["radius"] <= 0:
            errors.append(f"{lid}: siphon {s['id']} radius must be positive")

    for rid in gs["requiredPorts"]:
        if rid not in ports:
            errors.append(f"{lid}: goal references unknown port {rid}")
    for cid in gs["requiredCradles"]:
        if cid not in cradles:
            errors.append(f"{lid}: goal references unknown cradle {cid}")
    for rid in gs["requiredRelays"]:
        if rid not in relays:
            errors.append(f"{lid}: goal references unknown relay {rid}")

    if level["storyBefore"] is not None and beat_ids is not None and level["storyBefore"] not in beat_ids:
        errors.append(f"{lid}: unknown storyBefore {level['storyBefore']}")
    if level["storyAfter"] is not None and beat_ids is not None and level["storyAfter"] not in beat_ids:
        errors.append(f"{lid}: unknown storyAfter {level['storyAfter']}")
    if level["restoration"] is not None:
        if restore_ids is not None and level["restoration"] not in restore_ids:
            errors.append(f"{lid}: unknown restoration {level['restoration']}")
        elif endp is None and level["completion"]["restoration"] != level["restoration"]:
            errors.append(f"{lid}: restoration mismatch with completion")
    comp = level["completion"]
    if comp["character"] is not None and cast_ids is not None and comp["character"] not in cast_ids:
        errors.append(f"{lid}: completion unknown character {comp['character']}")
    if comp["restoration"] is not None and restore_ids is not None and comp["restoration"] not in restore_ids:
        errors.append(f"{lid}: completion unknown restoration {comp['restoration']}")

    # -------------------------------------------------------------- replay
    flight_active = False
    current = start_id
    pogo_at_end = False
    launches = 0
    port_fill = {pid: 0 for pid in ports}
    relays_hit = set()
    channels_active = set()
    body_state = {bid: "resting" for bid in bodies}
    cradle_locked = {cid: False for cid in cradles}
    placed = set()
    gates_open = {gid: g["initiallyOpen"] for gid, g in gates.items()}
    bridges_extended = {bid: b["initiallyExtended"] for bid, b in bridges.items()}
    pads_active = {pid: (p["requiresChannel"] is None) for pid, p in pads.items()}
    siphons_active = {sid: s["initiallyActive"] for sid, s in siphons.items()}
    completed = False
    completed_at = None
    ops = level["canonicalSolution"]

    def goal_complete():
        if not all(port_fill[p] >= ports[p]["requiredCU"] for p in gs["requiredPorts"]):
            return False
        if not all(cradle_locked[c] for c in gs["requiredCradles"]):
            return False
        if not all(r in relays_hit for r in gs["requiredRelays"]):
            return False
        if gs["requirePogoEnd"] and not pogo_at_end:
            return False
        return True

    def activate_channel(ch, where):
        if ch in channels_active:
            return
        channels_active.add(ch)
        for rr in receivers:
            if rr["channel"] != ch:
                continue
            a, t = rr["action"], rr["target"]
            if a == "open_gate":
                gates_open[t] = True
            elif a == "extend_bridge":
                bridges_extended[t] = True
            elif a == "activate_membrane":
                pads_active[t] = True
            elif a == "deactivate_siphon":
                siphons_active[t] = False
            elif a == "launch_body":
                if body_state[t] == "locked":
                    errors.append(f"{lid} {where}: body {t} already locked, cannot launch")
                elif body_state[t] == "flying":
                    errors.append(f"{lid} {where}: body {t} already flying, cannot relaunch")
                else:
                    body_state[t] = "flying"

    for idx, ev in enumerate(ops, start=1):
        where = f"op {idx}"
        a = ev.get("op")
        if completed:
            errors.append(f"{lid} {where}: operation after level completion ({a})")
        if a == "launch":
            if flight_active:
                errors.append(f"{lid} {where}: launch while Pogo is already in flight")
            cu = ev.get("chargeCU", -1)
            ang = ev.get("angleDeg", -1)
            if not (5 <= cu <= 100):
                errors.append(f"{lid} {where}: chargeCU {cu} outside 5..100")
            if not (0 <= ang <= 360):
                errors.append(f"{lid} {where}: angleDeg {ang} outside 0..360")
            launches += 1
            flight_active = True
            pogo_at_end = False
        elif a == "land":
            if not flight_active:
                errors.append(f"{lid} {where}: land without an active flight")
            p = ev.get("perch")
            if p not in perches:
                errors.append(f"{lid} {where}: unknown perch {p}")
            else:
                current = p
            flight_active = False
        elif a == "end_at":
            if not flight_active:
                errors.append(f"{lid} {where}: end_at without an active flight")
            if endp is None:
                errors.append(f"{lid} {where}: end_at but level has no endPerch")
            elif ev.get("perch") != endp["id"]:
                errors.append(f"{lid} {where}: end_at perch {ev.get('perch')} != {endp['id']}")
            current = endp["id"] if endp else current
            flight_active = False
            pogo_at_end = True
        elif a == "transfer":
            if flight_active:
                errors.append(f"{lid} {where}: transfer while Pogo is in flight")
            pid = ev.get("port")
            amt = ev.get("amountCU", -1)
            at = ev.get("at")
            if pid not in ports:
                errors.append(f"{lid} {where}: unknown port {pid}")
                continue
            p = ports[pid]
            if at != current or at not in p["contactPerches"]:
                errors.append(f"{lid} {where}: transfer at {at} invalid for port {pid} (current {current})")
            if not (1 <= amt <= 100):
                errors.append(f"{lid} {where}: transfer amount {amt} outside 1..100")
            remaining = p["requiredCU"] - port_fill[pid]
            if remaining <= 0:
                errors.append(f"{lid} {where}: port {pid} already full")
            elif amt > remaining:
                errors.append(f"{lid} {where}: transfer {amt} exceeds remaining {remaining} for port {pid}")
            else:
                before = port_fill[pid]
                port_fill[pid] += amt
                if before < p["requiredCU"] and port_fill[pid] >= p["requiredCU"]:
                    for act in p["onFill"]:
                        if act.startswith("open_gate:"):
                            gates_open[act.split(":", 1)[1]] = True
        elif a == "place":
            if flight_active:
                errors.append(f"{lid} {where}: place while in flight")
            sid = ev.get("socket")
            at = ev.get("at")
            if sid not in sockets:
                errors.append(f"{lid} {where}: unknown socket {sid}")
                continue
            if sid in placed:
                errors.append(f"{lid} {where}: socket {sid} already filled")
            if at != current or at not in sockets[sid]["nearPerches"]:
                errors.append(f"{lid} {where}: place at {at} not near socket {sid}")
            if len(placed) + 1 > level["setterKits"]:
                errors.append(f"{lid} {where}: placed springs exceed setterKits {level['setterKits']}")
            placed.add(sid)
        elif a == "retrieve":
            sid = ev.get("socket")
            if flight_active:
                errors.append(f"{lid} {where}: retrieve while in flight")
            if sid not in placed:
                errors.append(f"{lid} {where}: socket {sid} is not filled")
            placed.discard(sid)
        elif a == "socket_bounce":
            if not flight_active:
                errors.append(f"{lid} {where}: socket bounce without active flight")
            sid = ev.get("socket")
            if sid not in sockets:
                errors.append(f"{lid} {where}: unknown socket {sid}")
            elif sid not in placed:
                errors.append(f"{lid} {where}: socket {sid} is empty")
        elif a == "pad_bounce":
            if not flight_active:
                errors.append(f"{lid} {where}: pad bounce without active flight")
            pid = ev.get("pad")
            if pid not in pads:
                errors.append(f"{lid} {where}: unknown pad {pid}")
                continue
            if pads[pid]["kind"] not in VALID_PAD_ELASTIC:
                errors.append(f"{lid} {where}: pad {pid} of kind {pads[pid]['kind']} is not elastic")
            if not pads_active[pid]:
                errors.append(f"{lid} {where}: pad {pid} is still dormant (channel not active)")
        elif a == "hit_relay":
            rid = ev.get("relay")
            by = ev.get("by")
            if rid not in relays:
                errors.append(f"{lid} {where}: unknown relay {rid}")
                continue
            if rid in relays_hit:
                errors.append(f"{lid} {where}: relay {rid} already hit")
            if by == "pogo":
                if not flight_active:
                    errors.append(f"{lid} {where}: relay {rid} hit by Pogo without active flight")
            elif isinstance(by, str) and by.startswith("body:"):
                bid = by.split(":", 1)[1]
                if bid not in bodies:
                    errors.append(f"{lid} {where}: relay {rid} hit by unknown body {bid}")
                elif body_state[bid] != "flying":
                    errors.append(f"{lid} {where}: relay {rid} hit by body {bid} that is not flying")
            else:
                errors.append(f"{lid} {where}: relay {rid} has invalid by '{by}'")
            relays_hit.add(rid)
            activate_channel(relays[rid]["channel"], where)
        elif a == "cradle":
            cid = ev.get("cradle")
            bid = ev.get("body")
            if cid not in cradles:
                errors.append(f"{lid} {where}: unknown cradle {cid}")
                continue
            if bid != cradles[cid]["matchesBody"]:
                errors.append(f"{lid} {where}: cradle {cid} does not match body {bid}")
            if cradle_locked[cid]:
                errors.append(f"{lid} {where}: cradle {cid} already locked")
            if body_state.get(bid) != "flying":
                errors.append(f"{lid} {where}: body {bid} is not flying, cannot lock cradle {cid}")
            else:
                body_state[bid] = "locked"
            cradle_locked[cid] = True
        else:
            errors.append(f"{lid} {where}: unknown op '{a}'")

        if goal_complete() and completed_at is None:
            completed_at = idx

    if completed_at is None:
        errors.append(f"{lid}: canonical solution does not complete the goal (ports={port_fill}, cradles={cradle_locked}, relays={sorted(relays_hit)}, pogo_at_end={pogo_at_end})")
    elif completed_at != len(ops):
        errors.append(f"{lid}: goal completed at op {completed_at} but canonical continues to op {len(ops)}")
    if flight_active:
        errors.append(f"{lid}: canonical ends with Pogo still in flight")
    if launches != par:
        errors.append(f"{lid}: parLaunches {par} != canonical launch count {launches}")
    if level["setterKits"] > 2:
        errors.append(f"{lid}: setterKits {level['setterKits']} exceeds design cap 2")

    for note in ("tier", "type", "difficulty"):
        if not level.get(note):
            errors.append(f"{lid}: missing {note}")

    return errors, {
        "id": lid, "launches": launches, "par": par,
        "ports": {k: f"{v}/{ports[k]['requiredCU']}" for k, v in port_fill.items() if ports[k]["requiredCU"] > 0},
        "cradles": sum(1 for v in cradle_locked.values() if v),
        "relays": sorted(relays_hit),
        "channels": sorted(channels_active),
        "siphons_off": sorted(k for k, v in siphons_active.items() if not v),
    }


def verify_all(levels=None):
    levels = levels or LEVELS
    beat_ids = {f"STB-{i:03d}" for i in range(1, 25)}
    restore_ids = set(RESTORE_BY_ID)
    cast_ids = set(CAST_BY_ID)
    all_errors = []
    summary = []
    for lv in levels:
        errs, info = verify_level(lv, beat_ids, restore_ids, cast_ids)
        all_errors.extend(errs)
        summary.append(info)
    return all_errors, summary


if __name__ == "__main__":
    errs, summary = verify_all()
    for e in errs:
        print("ERROR:", e)
    if errs:
        raise SystemExit(1)
    for s in summary:
        print(f"PASS {s['id']}: par {s['launches']}/{s['par']} launches; ports {s['ports']}; cradles {s['cradles']}; relays {s['relays']}; channels {s['channels']}; siphons off {s['siphons_off']}")
    print(f"All {len(summary)} canonical plans pass event-level replay.")
