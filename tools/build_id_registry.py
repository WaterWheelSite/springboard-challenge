"""Generate registers/id-registry.md from every identifier in the Springboard Challenge package."""
from __future__ import annotations
from pathlib import Path
import re
import sys
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(ROOT / "tools"))
from spec_visual import ASSETS, STORE, FONTS  # noqa: E402
from spec_motion import ANIMS, SFX, MUSIC, HAPTICS  # noqa: E402
from spec_world import LEVELS, CAST, BEATS, RESTORATIONS, CHAPTERS, MYSTERY_BOXES  # noqa: E402
from spec_registers import REQUIREMENTS, ASSUMPTIONS, DECISIONS, OPEN_QUESTIONS, RISKS, POLICIES, REUSE_ROWS  # noqa: E402
from spec_qa import TESTS, ETHICS  # noqa: E402
from spec_reward import REWARDS  # noqa: E402

PATTERNS = [
    ("Requirement", r"REQ-\d{3}"),
    ("Assumption", r"ASM-\d{3}"),
    ("Decision", r"DEC-\d{3}"),
    ("Open question", r"OQ-\d{3}"),
    ("Risk", r"RSK-\d{3}"),
    ("Policy", r"POL-\d{3}"),
    ("Deliverable", r"DEL-\d{3}"),
    ("Test case", r"TC-[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    ("Mechanic", r"MECH-\d{3}"),
    ("Control", r"CTRL-\d{2}"),
    ("Object", r"OBJ-\d{3}"),
    ("System", r"SYS-\d{3}"),
    ("Component", r"CMP-\d{3}"),
    ("Simulation parameter", r"PARAM-\d{2}"),
    ("Simulation validation", r"VAL-SIM-\d{2}"),
    ("Screen", r"SCR-[A-Z0-9]+(?:-[A-Z0-9]+)+"),
    ("Level", r"LVL-\d{2}-\d{2}"),
    ("Story beat", r"STB-\d{3}"),
    ("Character", r"CH-\d{2}"),
    ("Chapter", r"CHAP-\d{2}"),
    ("Restoration milestone", r"RST-\d{3}"),
    ("Reward moment", r"DM-\d{3}"),
    ("Ethics audit row", r"ETH-\d{3}"),
    ("Ethics question", r"EQ-\d{2}"),
    ("Unlock", r"UNLOCK-\d{2}"),
    ("Progress counter", r"CNT-\d{2}"),
    ("Journal page", r"JRN-\d{2}"),
    ("Animation", r"ANM-[A-Z0-9]+(?:-[A-Za-z0-9_]+)+"),
    ("SFX", r"SFX-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("Music", r"MUS-\d{3}(?:-[a-z_]+)?"),
    ("Haptic", r"HAP-\d{3}"),
    ("Asset", r"AST-[A-Z0-9]+(?:-[A-Za-z0-9]+)+"),
    ("Store asset", r"STORE-\d{3}"),
    ("Licence", r"LIC-\d{3}"),
    ("Colour token", r"COL-[A-Z0-9]+(?:-[A-Z0-9]+)*"),
    ("Character motif", r"MOTIF-[A-Z]+"),
    ("Prototype placeholder", r"TEMP-ASSET-\d{3}"),
]
COMPILED = [(t, re.compile(r"\b(" + p + r")\b")) for t, p in PATTERNS]


def classify(id_):
    for t, rx in COMPILED:
        if rx.fullmatch(id_):
            return t
    return "Other"


def owning(t):
    return {
        "Requirement": "registers/requirements.md",
        "Assumption": "registers/assumptions.md",
        "Decision": "registers/decision-log.md",
        "Open question": "registers/open-questions.md",
        "Risk": "registers/risk-register.md",
        "Policy": "registers/policy-register.md",
        "Deliverable": "deliverable-manifest.md",
        "Test case": "test-notes.md",
        "Mechanic": "mechanics.md",
        "Control": "mechanics.md",
        "Object": "mechanics.md",
        "System": "technical-plan.md / reuse-register.csv",
        "Component": "technical-plan.md / reuse-register.csv",
        "Simulation parameter": "simulation.md",
        "Simulation validation": "simulation.md",
        "Screen": "screens-and-ui.md",
        "Level": "levels.md",
        "Chapter": "levels.md",
        "Story beat": "narrative.md",
        "Character": "narrative.md",
        "Restoration milestone": "narrative.md",
        "Reward moment": "reward-map.md",
        "Ethics audit row": "ethics-audit.md",
        "Ethics question": "ethics-audit.md",
        "Unlock": "economy.md",
        "Progress counter": "economy.md",
        "Journal page": "economy.md",
        "Animation": "animation-audio.md",
        "SFX": "animation-audio.md",
        "Music": "animation-audio.md",
        "Haptic": "animation-audio.md",
        "Asset": "art-assets.md",
        "Store asset": "release-legal.md",
        "Licence": "release-legal.md",
        "Colour token": "screens-and-ui.md / art-assets.md",
        "Character motif": "animation-audio.md",
        "Prototype placeholder": "test-notes.md",
    }.get(t, "package")


files = []
for p in sorted(DOCS.rglob("*")):
    if p.is_file() and p.suffix in (".md", ".json", ".csv"):
        rel = p.relative_to(DOCS).as_posix()
        if rel in ("registers/id-registry.md", "GAME-DESIGN.md"):
            continue
        files.append((rel, p.read_text(encoding="utf-8", errors="replace")))

found = defaultdict(set)
for rel, txt in files:
    for t, rx in COMPILED:
        for m in rx.finditer(txt):
            id_ = m.group(1).rstrip(".,")
            if any(x in id_ for x in ("*", "<", ">")):
                continue
            found[id_].add(rel)


def add(id_, rel):
    found[id_].add(rel)


for r in REQUIREMENTS: add(r[0], "registers/requirements.md")
for r in ASSUMPTIONS: add(r[0], "registers/assumptions.md")
for r in DECISIONS: add(r[0], "registers/decision-log.md")
for r in OPEN_QUESTIONS: add(r[0], "registers/open-questions.md")
for r in RISKS: add(r[0], "registers/risk-register.md")
for r in POLICIES: add(r[0], "registers/policy-register.md")
for r in REUSE_ROWS: add(r[0], "reuse-register.csv")
for t in TESTS: add(t["id"], "test-notes.md")
for e in ETHICS: add(e[0], "ethics-audit.md")
for r in REWARDS: add(r["id"], "reward-map.md")
for l in LEVELS:
    add(l["id"], "levels.md")
    if l["storyBefore"]: add(l["storyBefore"], "narrative.md")
    if l["storyAfter"]: add(l["storyAfter"], "narrative.md")
    if l["restoration"]: add(l["restoration"], "narrative.md")
for c in CHAPTERS: add(c["id"], "levels.md")
for c in CAST: add(c["id"], "narrative.md")
for b in BEATS: add(b["id"], "narrative.md")
for r in RESTORATIONS: add(r["id"], "narrative.md")
for s in SFX:
    add(s["id"], "animation-audio.md")
    for v in s["variants"]:
        add(s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}", "asset-engine.md")
for m in MUSIC:
    add(m["id"], "animation-audio.md")
    for ln, _ in m["layers"]:
        add(f"{m['id']}-{ln}", "asset-engine.md")
for h in HAPTICS: add(h["id"], "animation-audio.md")
for a in ASSETS:
    add(a["id"], "art-assets.md")
    for v in a["variants"]:
        oid = a["id"] if len(a["variants"]) == 1 else f"{a['id']}-{v}"
        add(oid, "asset-engine.md")
for st in STORE: add(st["id"], "release-legal.md")
for f in FONTS: add(f[0], "art-assets.md")
for a in ANIMS: add(a["id"], "animation-audio.md")
for i in range(1, 21): add(f"SYS-{i:03d}", "technical-plan.md")
for i in range(1, 21): add(f"CMP-{i:03d}", "reuse-register.csv")
for i in range(1, 9): add(f"RST-{i:03d}", "narrative.md")
for i in range(1, 9): add(f"UNLOCK-{i:02d}", "economy.md")
for i in range(1, 5): add(f"CNT-{i:02d}", "economy.md")
for i in range(1, 6): add(f"JRN-{i:02d}", "economy.md")
for i in range(1, 17): add(f"PARAM-{i:02d}", "simulation.md")
for i in range(1, 7): add(f"VAL-SIM-{i:02d}", "simulation.md")
for i in range(1, 19): add(f"OBJ-{i:03d}", "mechanics.md")
for i in range(1, 12): add(f"MECH-{i:03d}", "mechanics.md")
for i in range(1, 11): add(f"CTRL-{i:02d}", "mechanics.md")
for i in range(1, 32): add(f"DEL-{i:03d}", "deliverable-manifest.md")
for i in range(1, 13): add(f"LIC-{i:03d}", "release-legal.md")
for t in ("MOTIF-POGO", "MOTIF-PIP", "MOTIF-SPRIG", "MOTIF-ODO", "MOTIF-FEN"): add(t, "animation-audio.md")

full_valid = {
    "Animation": {a["id"] for a in ANIMS},
    "SFX": {s["id"] for s in SFX} | {s["id"] if len(s["variants"]) == 1 else f"{s['id']}-{v}" for s in SFX for v in s["variants"]},
    "Music": {m["id"] for m in MUSIC} | {f"{m['id']}-{ln}" for m in MUSIC for ln, _ in m["layers"]},
    "Asset": {a["id"] for a in ASSETS} | {a["id"] if len(a["variants"]) == 1 else f"{a['id']}-{v}" for a in ASSETS for v in a["variants"]} | {f[0] for f in FONTS},
    "Store asset": {st["id"] for st in STORE},
    "Haptic": {h["id"] for h in HAPTICS},
}
for id_ in list(found.keys()):
    t = classify(id_)
    if t in full_valid and id_ not in full_valid[t]:
        del found[id_]

ids = []
for id_, refs in found.items():
    t = classify(id_)
    if t == "Other":
        continue
    ids.append((id_, t, refs))
ids.sort(key=lambda x: (x[1], x[0]))
by_type = defaultdict(int)
lines = [
    "# ID Registry", "",
    "Generated by `tools/build_id_registry.py` from every identifier in the package (documents, structured specs, level JSON, asset register and structured design tables). Every entity ID used anywhere in the package is listed with its type, owning file, reference count and status. Status values: `Specified` (defined in the design package), `Planned` (production output or test execution to be created), `Tested` (real evidence exists), `Blocked`. No ID is `Tested` because no Unity build or test execution exists yet; no ID is `Blocked`.", "",
    "| Entity ID | Type | Owning file | Referenced in files | Status |", "|---|---|---|---|---|",
]
for id_, t, refs in ids:
    by_type[t] += 1
    status = "Planned" if t in ("Asset", "Animation", "SFX", "Music", "Store asset", "Prototype placeholder") else "Specified"
    lines.append(f"| `{id_}` | {t} | {owning(t)} | {len(refs)} | {status} |")
lines += ["", "## Counts by type", "", "| Type | Count |", "|---|---|"]
for t in sorted(by_type):
    lines.append(f"| {t} | {by_type[t]} |")
lines.append(f"| **Total** | **{len(ids)}** |")
lines.append("")
(DOCS / "registers").mkdir(parents=True, exist_ok=True)
(DOCS / "registers" / "id-registry.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote id-registry.md: {len(ids)} IDs across {len(by_type)} types")
for k in sorted(by_type):
    print(f"  {k}: {by_type[k]}")
