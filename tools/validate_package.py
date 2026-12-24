#!/usr/bin/env python3
"""Validate the Springboard Challenge design package: files, registers, levels, prompts, IDs, traceability."""
from __future__ import annotations
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_visual import ASSETS, STORE, FONTS  # noqa: E402
from spec_motion import ANIMS, SFX, MUSIC, HAPTICS  # noqa: E402
from spec_world import LEVELS, CAST, BEATS, RESTORATIONS, CHAPTERS, MYSTERY_BOXES, BEAT_BY_ID  # noqa: E402
from spec_registers import REQUIREMENTS, ASSUMPTIONS, DECISIONS, OPEN_QUESTIONS, RISKS, POLICIES, REUSE_ROWS  # noqa: E402
from spec_qa import TESTS, ETHICS  # noqa: E402
from spec_reward import REWARDS, COLOUR_STEPS  # noqa: E402
from verify_level_solutions import verify_level, verify_all  # noqa: E402

errors: list[str] = []
warnings: list[str] = []


def err(msg: str):
    errors.append(msg)


def warn(msg: str):
    warnings.append(msg)


REQUIRED_FILES = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md",
    "levels.md", "narrative.md", "economy.md", "simulation.md", "art-assets.md",
    "animation-audio.md", "technical-plan.md", "accessibility-localization.md",
    "release-legal.md", "implementation-plan.md", "asset-engine.md", "deliverable-manifest.md",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md",
    "registers/decision-log.md", "registers/open-questions.md", "registers/risk-register.md",
    "registers/policy-register.md", "registers/traceability.csv", "data/asset-register.csv",
] + [f"data/levels/{l['id']}.json" for l in LEVELS]
N_A_FILES = ["ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]

for rel in REQUIRED_FILES:
    p = DOCS / rel
    if not p.exists() or p.stat().st_size < 50:
        err(f"missing or empty deliverable: {rel}")
for rel in N_A_FILES:
    if (DOCS / rel).exists():
        err(f"N/A module file should not exist: {rel}")
for rel in ["README.md", ".gitignore", ".github/workflows/validate-package.yml", "tools/validate_package.py", "tools/verify_level_solutions.py", "tools/build_all.py"]:
    p = ROOT / rel
    if not p.exists() or p.stat().st_size < 20:
        err(f"missing or empty repository file: {rel}")


def ids_from_table(rel: str, prefix: str) -> list[str]:
    p = DOCS / rel
    if not p.exists():
        return []
    return re.findall(r"^\|\s*`?(" + prefix + r"[A-Za-z0-9_-]*)`?\s*\|", p.read_text(encoding="utf-8"), re.M)


# ---------------------------------------------------------------- registers
req_ids = ids_from_table("registers/requirements.md", "REQ-")
expected_req = [r[0] for r in REQUIREMENTS]
if req_ids != expected_req or len(set(req_ids)) != len(expected_req):
    err(f"requirements mismatch: got {len(req_ids)} rows, expected {len(expected_req)} in order")
for name, rows, expected in [
    ("ASM", ids_from_table("registers/assumptions.md", "ASM-"), [r[0] for r in ASSUMPTIONS]),
    ("DEC", ids_from_table("registers/decision-log.md", "DEC-"), [r[0] for r in DECISIONS]),
    ("OQ", ids_from_table("registers/open-questions.md", "OQ-"), [r[0] for r in OPEN_QUESTIONS]),
    ("RSK", ids_from_table("registers/risk-register.md", "RSK-"), [r[0] for r in RISKS]),
    ("POL", ids_from_table("registers/policy-register.md", "POL-"), [r[0] for r in POLICIES]),
]:
    if rows != expected or len(set(rows)) != len(expected):
        err(f"{name}: got {len(rows)} rows / {len(set(rows))} unique, expected {len(expected)} in order")
if len(ids_from_table("registers/risk-register.md", "RSK-")) < 10:
    err("risk register has fewer than 10 active risks")

# reuse
with (DOCS / "reuse-register.csv").open(encoding="utf-8") as f:
    reuse_rows = list(csv.DictReader(f))
if len(reuse_rows) != len(REUSE_ROWS):
    err(f"reuse-register.csv rows {len(reuse_rows)} != spec {len(REUSE_ROWS)}")
for row in reuse_rows:
    for k in ("component_id", "name", "status", "evidence", "decision", "rationale", "tests", "limitations"):
        if not row.get(k):
            err(f"reuse row missing {k}: {row.get('component_id')}")
    if row["component_id"] not in {r[0] for r in REUSE_ROWS}:
        err(f"reuse unknown component {row['component_id']}")

# ---------------------------------------------------------------- tests and traceability
tc_rows = ids_from_table("test-notes.md", "TC-")
expected_test_ids = [t["id"] for t in TESTS]
tc_set = set(tc_rows)
if tc_rows != expected_test_ids or len(tc_set) != len(expected_test_ids):
    err(f"test-notes mismatch: got {len(tc_rows)} rows / {len(tc_set)} unique, expected {len(expected_test_ids)}")
trace_path = DOCS / "registers" / "traceability.csv"
trace_reqs, trace_tests, trace_count = set(), set(), 0
if trace_path.exists():
    with trace_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            trace_count += 1
            trace_reqs.add(row["requirement_id"])
            trace_tests.add(row["test_id"])
            if row["requirement_id"] not in req_ids:
                err(f"traceability unknown requirement {row['requirement_id']}")
            if row["test_id"] not in tc_set:
                err(f"traceability references unknown test {row['test_id']} for {row['requirement_id']}")
            for k in ("design_id", "system_id", "component_id", "asset_or_data_id", "evidence"):
                if not row.get(k):
                    err(f"traceability missing {k} for {row['requirement_id']}")
    for r in req_ids:
        if r not in trace_reqs:
            err(f"traceability missing requirement {r}")
    for t in tc_set:
        if t not in trace_tests:
            err(f"traceability does not reference test {t}")
else:
    err("traceability.csv missing")
# every requirement's listed tests exist and are in trace for that req
trace_pairs = set()
if trace_path.exists():
    with trace_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            trace_pairs.add((row["requirement_id"], row["test_id"]))
for r in REQUIREMENTS:
    for t in r[7]:
        if t not in tc_set:
            err(f"REQ {r[0]} references unknown test {t}")
        if (r[0], t) not in trace_pairs:
            err(f"traceability missing pair {r[0]} -> {t}")

# ---------------------------------------------------------------- screens
screen_text = (DOCS / "screens-and-ui.md").read_text(encoding="utf-8")
screen_rows = re.findall(r"^### `(SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+)`", screen_text, re.M)
EXPECTED_SCREENS = ["SCR-SPLASH-01", "SCR-MENU-01", "SCR-MAP-01", "SCR-LEVEL-INTRO-01", "SCR-GAME-01",
                    "SCR-TUTORIAL-01", "SCR-PAUSE-01", "SCR-HINT-01", "SCR-RECOIL-01", "SCR-SOLVED-01",
                    "SCR-STORY-01", "SCR-RESTORE-01", "SCR-JOURNAL-01", "SCR-SETTINGS-01", "SCR-CREDITS-01",
                    "SCR-SAVE-RECOVERY-01", "SCR-DREAMKEEPER-01"]
if sorted(screen_rows) != sorted(EXPECTED_SCREENS) or len(screen_rows) != 17:
    err(f"screens-and-ui: expected 17 screen specs, got {len(screen_rows)}: {screen_rows}")
for scr in EXPECTED_SCREENS:
    start = screen_text.find(f"### `{scr}`")
    if start != -1:
        nxt = screen_text.find("\n### ", start + 5)
        block = screen_text[start:nxt if nxt != -1 else len(screen_text)]
        for field in ("Screen ID", "Purpose", "Requirement IDs", "Preconditions", "Layout", "Elements", "States", "Actions",
                      "Animations in / out", "Sounds", "Back behaviour", "Edge cases", "Accessibility", "Analytics"):
            if f"| {field} |" not in block:
                err(f"{scr} missing field row '{field}'")

# ---------------------------------------------------------------- levels and canonical replay
level_errors, _ = verify_all()
errors.extend(level_errors)
beat_ids = {b["id"] for b in BEATS}
restore_ids = {r["id"] for r in RESTORATIONS}
music_ids = {m["id"] for m in MUSIC}
level_dir = DOCS / "data" / "levels"
json_files = sorted(level_dir.glob("*.json")) if level_dir.exists() else []
if len(json_files) != 16:
    err(f"expected 16 level JSON files, got {len(json_files)}")
json_ids = set()
sample_count = 0
for jf in json_files:
    try:
        lvl = json.loads(jf.read_text(encoding="utf-8"))
    except Exception as e:
        err(f"{jf.name}: invalid JSON: {e}")
        continue
    lid = lvl.get("id", "")
    json_ids.add(lid)
    if jf.name != f"{lid}.json":
        err(f"{jf.name}: filename does not match id {lid}")
    if lvl.get("schema") != "spring-level/1":
        err(f"{lid}: schema must be spring-level/1")
    needed = ["id", "chapter", "index", "titleKey", "title", "tier", "type", "difficulty", "parLaunches", "expectedMinutes",
              "targetFirstTry", "music", "storyBefore", "storyAfter", "restoration", "newElement", "teaching", "summary",
              "goalText", "layout", "layoutNote", "objectsDetail", "solutionText", "psychRationale", "sample", "room", "start",
              "endPerch", "setterKits", "perches", "solids", "pads", "energyPorts", "relays", "relayReceivers", "sockets",
              "bodies", "cradles", "siphons", "gates", "bridges", "goal", "completion", "starRules", "canonicalSolution"]
    for k in needed:
        if k not in lvl:
            err(f"{lid}: missing field {k}")
    if not re.fullmatch(r"LVL-0[1-4]-0[1-4]", lid):
        err(f"{lid}: bad level ID")
    else:
        if lvl.get("chapter") != int(lid[4:6]) or lvl.get("index") != int(lid[7:9]):
            err(f"{lid}: chapter/index mismatch")
    if lvl.get("music") not in music_ids:
        err(f"{lid}: unknown music {lvl.get('music')}")
    for key in ("storyBefore", "storyAfter"):
        v = lvl.get(key)
        if v is not None and v not in beat_ids:
            err(f"{lid}: unknown {key} {v}")
    rv = lvl.get("restoration")
    if rv is not None and rv not in restore_ids:
        err(f"{lid}: unknown restoration {rv}")
    if lvl.get("parLaunches") and lvl["parLaunches"] != sum(1 for e in lvl.get("canonicalSolution", []) if e.get("op") == "launch"):
        err(f"{lid}: parLaunches does not equal canonical launch op count")
    errs, _ = verify_level(lvl)
    errors.extend(f"JSON {e}" for e in errs)
    spec_level = next((l for l in LEVELS if l["id"] == lid), None)
    if spec_level and spec_level["sample"]:
        sample_count += 1
if json_ids != {l["id"] for l in LEVELS}:
    err(f"level JSON IDs mismatch: {sorted(json_ids)}")
if not (5 <= sample_count <= 10) or sample_count != 8:
    err(f"expected exactly 8 sample levels (within Standard 5-10), got {sample_count}")
levels_text = (DOCS / "levels.md").read_text(encoding="utf-8")
for l in LEVELS:
    if f"`{l['id']}`" not in levels_text:
        err(f"levels.md missing level {l['id']}")

# ---------------------------------------------------------------- narrative
narr = (DOCS / "narrative.md").read_text(encoding="utf-8")
if "## 4. Story delivery" in narr and "## 5. Mystery boxes" in narr:
    ds = narr.index("## 4. Story delivery")
    de = narr.index("## 5. Mystery boxes", ds)
    delivery_rows = []
    for line in narr[ds:de].splitlines():
        m = re.match(r"^\|\s*`(STB-\d{3})`\s*\|", line)
        if not m or '"' not in line:
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        quoted = re.findall(r'"([^"]*)"', cols[3]) if len(cols) > 3 else []
        delivery_rows.append((m.group(1), quoted, line))
    if len(delivery_rows) != 24:
        err(f"narrative delivery table: expected 24 beats, got {len(delivery_rows)}")
    seen = set()
    for bid, quoted, line in delivery_rows:
        if bid in seen:
            err(f"duplicate story beat {bid}")
        seen.add(bid)
        if len(quoted) != 2:
            err(f"story beat {bid} has {len(quoted)} quoted lines, expected 2")
        for q in quoted:
            if len(q) > 72:
                err(f"story beat {bid} line over 72 chars ({len(q)}): {q}")
        if "| Yes |" not in line:
            err(f"story beat {bid} not marked skippable Yes")
    if seen != {f"STB-{i:03d}" for i in range(1, 25)}:
        err(f"story beat IDs are not exactly STB-001..STB-024: {sorted(seen)}")
else:
    err("narrative.md missing story delivery or mystery section")
for b in BEATS:
    for k in ("line1", "line2"):
        if len(b[k]) > 72:
            err(f"spec story beat {b['id']} {k} over 72 chars")
        if b[k] not in narr:
            err(f"narrative.md missing exact line for {b['id']} {k}")
for c in CAST:
    if f"`{c['id']}`" not in narr:
        err(f"narrative.md missing cast {c['id']}")
for r in RESTORATIONS:
    if f"`{r['id']}`" not in narr:
        err(f"narrative.md missing restoration {r['id']}")

# ---------------------------------------------------------------- reward map
reward_text = (DOCS / "reward-map.md").read_text(encoding="utf-8")
dm_rows = re.findall(r"^\|\s*`(DM-\d{3})`\s*\|", reward_text, re.M)
if dm_rows != [r["id"] for r in REWARDS] or len(set(dm_rows)) != len(REWARDS):
    err(f"reward-map rows mismatch: got {len(dm_rows)}, expected {len(REWARDS)}")
for r in REWARDS:
    for k in ("moment", "trigger", "expectation", "surprise", "visual", "sound", "haptic", "timing", "frequency", "need", "principle", "evidence", "reduced"):
        if not r.get(k):
            err(f"reward row {r['id']} missing {k}")
    if not (1 <= r["level"] <= 6):
        err(f"reward row {r['id']} level outside 1-6")
    if r["need"] not in ("Competence", "Autonomy", "Relatedness", "Calm", "Curiosity", "Completion"):
        err(f"reward row {r['id']} unexpected need {r['need']}")
if "Colour-combo ladder (6 steps)" not in reward_text:
    err("reward-map missing colour-combo ladder")
for i in range(1, 7):
    if f"| {i} |" not in reward_text:
        err(f"reward-map missing colour step {i}")

# ---------------------------------------------------------------- ethics
ethics_text = (DOCS / "ethics-audit.md").read_text(encoding="utf-8")
eth_rows = ids_from_table("ethics-audit.md", "ETH-")
if eth_rows != [e[0] for e in ETHICS] or len(set(eth_rows)) != len(ETHICS):
    err(f"ethics rows mismatch: got {len(eth_rows)}, expected {len(ETHICS)}")
eqs = {e[2] for e in ETHICS}
for i in range(1, 22):
    if f"EQ-{i:02d}" not in eqs:
        err(f"ethics missing EQ-{i:02d}")
    if f"`EQ-{i:02d}`" not in ethics_text:
        err(f"ethics-audit missing EQ-{i:02d} coverage row")
if "| FIX |" in ethics_text:
    err("ethics-audit contains a FIX row at design stage")
if "PASS" not in ethics_text:
    err("ethics-audit has no PASS rows")

# ---------------------------------------------------------------- art, prompts, animation/audio
font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
visual_output_ids = []
for a in non_font_assets:
    vs = a["variants"] if a["variants"] else ["base"]
    for v in vs:
        visual_output_ids.append(a["id"] if len(vs) == 1 else f"{a['id']}-{v}")
sfx_output_ids = []
for s in SFX:
    for v in s["variants"]:
        sfx_output_ids.append(s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}")
music_output_ids = [f"{m['id']}-{ln}" for m in MUSIC for ln, _ in m["layers"]]
expected_prompt_ids = (visual_output_ids + [a["id"] for a in ANIMS] + sfx_output_ids + music_output_ids
                       + [st["id"] for st in STORE] + [f[0] for f in FONTS])
ae_text = (DOCS / "asset-engine.md").read_text(encoding="utf-8")
ae_ids = re.findall(r"^\|\s*`([A-Za-z0-9_-]+)`\s*\|", ae_text, re.M)
if len(ae_ids) != len(expected_prompt_ids):
    err(f"asset-engine prompt row count {len(ae_ids)} != expected {len(expected_prompt_ids)}")
if set(ae_ids) != set(expected_prompt_ids):
    miss = sorted(set(expected_prompt_ids) - set(ae_ids))
    extra = sorted(set(ae_ids) - set(expected_prompt_ids))
    err(f"asset-engine prompt ID mismatch: missing {len(miss)} {miss[:8]}, extra {len(extra)} {extra[:8]}")
if len(set(ae_ids)) != len(ae_ids):
    err("asset-engine contains duplicate prompt IDs")
if "Missing assets (must be 0) | 0" not in ae_text:
    err("asset-engine missing coverage zero row")
if "Prompt check failures (must be 0) | 0" not in ae_text:
    err("asset-engine missing prompt check zero row")
if "Coverage result: PASS — zero missing prompts." not in ae_text:
    err("asset-engine missing PASS coverage statement")
if any(i.startswith("TEMP-ASSET") for i in ae_ids) or "| `TEMP-ASSET-" in ae_text:
    err("asset-engine must not contain TEMP-ASSET placeholder rows")

anim_text = (DOCS / "animation-audio.md").read_text(encoding="utf-8")
for a in ANIMS:
    if f"`{a['id']}`" not in anim_text:
        err(f"animation-audio missing anim {a['id']}")
for s in SFX:
    if f"`{s['id']}`" not in anim_text:
        err(f"animation-audio missing SFX {s['id']}")
for m in MUSIC:
    if f"`{m['id']}`" not in anim_text:
        err(f"animation-audio missing MUSIC {m['id']}")
for h in HAPTICS:
    if f"`{h['id']}`" not in anim_text:
        err(f"animation-audio missing haptic {h['id']}")
if f"Total animations: **{len(ANIMS)}**" not in anim_text:
    err("animation-audio total animation count mismatch")

# asset register
with (DOCS / "data" / "asset-register.csv").open(encoding="utf-8") as f:
    asset_rows = list(csv.DictReader(f))
if len(asset_rows) != len(non_font_assets) + len(FONTS):
    err(f"asset-register.csv row count {len(asset_rows)} != {len(non_font_assets) + len(FONTS)}")
reg_ids = {r["asset_id"] for r in asset_rows}
expected_reg_ids = {a["id"] for a in non_font_assets} | font_ids
if reg_ids != expected_reg_ids:
    err(f"asset-register IDs mismatch: missing {sorted(expected_reg_ids - reg_ids)[:8]}, extra {sorted(reg_ids - expected_reg_ids)[:8]}")
for r in asset_rows:
    for k in ("asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check", "status"):
        if not r.get(k):
            err(f"asset-register row {r.get('asset_id')} missing {k}")
if "Base asset counts" not in (DOCS / "art-assets.md").read_text(encoding="utf-8"):
    err("art-assets.md missing generated inventory block")

# ---------------------------------------------------------------- ID registry and manifests
id_text = (DOCS / "registers" / "id-registry.md").read_text(encoding="utf-8")
for i in range(1, 21):
    if f"`SYS-{i:03d}`" not in id_text:
        err(f"id-registry missing SYS-{i:03d}")
for i in range(1, 21):
    if f"`CMP-{i:03d}`" not in id_text:
        err(f"id-registry missing CMP-{i:03d}")
for t in TESTS:
    if f"`{t['id']}`" not in id_text:
        err(f"id-registry missing test {t['id']}")
for a in ANIMS:
    if f"`{a['id']}`" not in id_text:
        err(f"id-registry missing anim {a['id']}")
for m in MUSIC:
    if f"`{m['id']}`" not in id_text:
        err(f"id-registry missing music {m['id']}")
for st in STORE:
    if f"`{st['id']}`" not in id_text:
        err(f"id-registry missing store {st['id']}")

manifest_text = (DOCS / "deliverable-manifest.md").read_text(encoding="utf-8")
for rel in ["GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv", "mechanics.md",
            "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md", "narrative.md",
            "economy.md", "simulation.md", "art-assets.md", "animation-audio.md", "technical-plan.md",
            "accessibility-localization.md", "release-legal.md", "implementation-plan.md", "asset-engine.md"]:
    if f"`{rel}`" not in manifest_text:
        err(f"deliverable-manifest missing {rel}")
for deliv in ids_from_table("deliverable-manifest.md", "DEL-"):
    pass

# ---------------------------------------------------------------- forbidden placeholders / text hygiene
BAD_PATTERNS = [r"\bTBD\b", r"\bTODO\b", r"\bFIXME\b"]
for p in list(DOCS.glob("*.md")) + list((DOCS / "registers").glob("*.md")):
    if p.name in ("GAME-DESIGN.md",):
        continue
    txt = p.read_text(encoding="utf-8", errors="replace")
    for pat in BAD_PATTERNS:
        if re.search(pat, txt):
            err(f"{p.relative_to(DOCS)} contains forbidden placeholder '{pat}'")

# coverage result
print(f"Checked package at {DOCS}")
print(f"  requirements={len(REQUIREMENTS)} tests={len(TESTS)} traceability_links={trace_count} reuse_rows={len(reuse_rows)}")
print(f"  levels={len(LEVELS)} samples={sample_count} beats={len(BEATS)} restorations={len(RESTORATIONS)}")
print(f"  screens={len(screen_rows)} reward_rows={len(REWARDS)} ethics_rows={len(ETHICS)}")
print(f"  base_assets={len(non_font_assets)} visual_outputs={len(visual_output_ids)} anims={len(ANIMS)} sfx_outputs={len(sfx_output_ids)} music_stems={len(music_output_ids)} store={len(STORE)} fonts={len(FONTS)}")
print(f"  prompt_rows={len(ae_ids)} expected={len(expected_prompt_ids)}")
if warnings:
    print(f"WARNINGS ({len(warnings)}):")
    for w in warnings:
        print("  WARN:", w)
if errors:
    print(f"VALIDATION FAILED ({len(errors)} errors):")
    for e in errors:
        print("  ERROR:", e)
    raise SystemExit(1)
print("VALIDATION PASSED — package is internally consistent at design level. Runtime/build tests remain HOLD.")
