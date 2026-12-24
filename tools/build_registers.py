"""Build requirement/governance registers, traceability.csv and reuse-register.csv."""
from __future__ import annotations
import csv
from pathlib import Path
from spec_registers import (REQUIREMENTS, ASSUMPTIONS, DECISIONS, OPEN_QUESTIONS, RISKS,
                            POLICIES, TRACE_CONTEXT, REUSE_ROWS)

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
REG = DOCS / "registers"
REG.mkdir(parents=True, exist_ok=True)


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


# requirements.md
lines = ["# Requirements Register", "",
         "Owner of atomic, measurable requirements. Priority definitions live in `references/quality-gates-and-validation.md`; traceability links live in `registers/traceability.csv`. Status is `Specified — verification pending` for every requirement because no build or test execution exists yet.", "",
         "| REQ ID | Statement | Area | Priority (P0-P3) | Source | Acceptance criterion | Verification method | Test IDs | Status |",
         "|---|---|---|---|---|---|---|---|---|"]
for row in REQUIREMENTS:
    rid, stmt, area, prio, source, acc, method, tests = row
    lines.append(f"| `{rid}` | {md(stmt)} | {md(area)} | {prio} | {md(source)} | {md(acc)} | {md(method)} | {', '.join('`' + t + '`' for t in tests)} | Specified — verification pending |")
lines += ["", "## Summary", "", "| Priority | Count |", "|---|---|"]
for p in ("P0", "P1", "P2", "P3"):
    lines.append(f"| {p} | {sum(1 for r in REQUIREMENTS if r[3] == p)} |")
lines.append(f"| **Total** | **{len(REQUIREMENTS)}** |")
lines.append("")
(REG / "requirements.md").write_text("\n".join(lines), encoding="utf-8")

# assumptions.md
lines = ["# Assumptions Register", "",
         "All values labelled `ASM` are starting assumptions to validate or confirm. Changing an assumption requires a Decision Log entry and a recheck of affected requirements and tests.", "",
         "| ASM ID | Assumption / value | Why assumed | Impact if wrong | Validation plan | Status |", "|---|---|---|---|---|---|"]
for row in ASSUMPTIONS:
    lines.append("| `{}` | {} | {} | {} | {} | {} |".format(row[0], md(row[1]), md(row[2]), md(row[3]), md(row[4]), row[5]))
lines += ["", f"Total assumptions: **{len(ASSUMPTIONS)}** (`ASM-001..ASM-{len(ASSUMPTIONS):03d}`).", ""]
(REG / "assumptions.md").write_text("\n".join(lines), encoding="utf-8")

# decision-log.md
lines = ["# Decision Log", "",
         "Approved design decisions. Conflicts are resolved in the order owned by `SKILL.md` (ethics/platform → user facts and evidence → approved decisions → stricter rule); every conflict and resolution is recorded here.", "",
         "| DEC ID | Date | Decision | Alternatives considered | Evidence | Conflict resolved | Affected IDs | Owner |", "|---|---|---|---|---|---|---|---|"]
for row in DECISIONS:
    lines.append("| `{}` | {} | {} | {} | {} | {} | {} | {} |".format(row[0], row[7], md(row[1]), md(row[2]), md(row[3]), md(row[4]), md(row[5]), md(row[6])))
lines += ["", f"Total decisions: **{len(DECISIONS)}** (`DEC-001..DEC-{len(DECISIONS):03d}`).", ""]
(REG / "decision-log.md").write_text("\n".join(lines), encoding="utf-8")

# open-questions.md
lines = ["# Open Questions Register", "",
         "Open questions do not block the design package but must be resolved or explicitly carried before their needed-by milestone. No design-completion blocker is open because all unknown values are recorded as `ASM`.", "",
         "| OQ ID | Question | Why it blocks | Options | Owner | Needed by | Status |", "|---|---|---|---|---|---|---|"]
for row in OPEN_QUESTIONS:
    lines.append("| `{}` | {} | {} | {} | {} | {} | {} |".format(row[0], md(row[1]), md(row[2]), md(row[3]), md(row[4]), md(row[5]), row[6]))
lines += ["", f"Total open questions: **{len(OPEN_QUESTIONS)}** (`OQ-001..OQ-{len(OPEN_QUESTIONS):03d}`).", ""]
(REG / "open-questions.md").write_text("\n".join(lines), encoding="utf-8")

# risk-register.md
lines = ["# Risk Register", "",
         f"Active risks with owners, early-warning signals and mitigations. `RSK-001..RSK-{len(RISKS):03d}` are active at design handoff; none is closed because no build or playtest evidence exists yet.", "",
         "| RSK ID | Risk | Category | Likelihood | Impact | Early warning | Mitigation / response | Owner | Status |", "|---|---|---|---|---|---|---|---|---|"]
for row in RISKS:
    lines.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} |".format(row[0], md(row[1]), md(row[2]), row[3], row[4], md(row[5]), md(row[6]), md(row[7]), row[8]))
lines += ["", f"Total risks: **{len(RISKS)}** (`RSK-001..RSK-{len(RISKS):03d}`); high-impact risks are reviewed at every milestone.", "Risk categories cover design/feel, comprehension, content/physics, technical, production, art/legal, save/data, accessibility, project, platform, performance, audio, QA, market communication and narrative pacing. Ads/economy risks are N/A because neither feature exists.", ""]
(REG / "risk-register.md").write_text("\n".join(lines), encoding="utf-8")

# policy-register.md
lines = ["# Policy Register", "",
         "Platform and legal policy rows. Every platform-specific rule in the package points here. Policies change; `verify current platform policy` at each next-review date and before submission. Source URLs are the reference policy pages recorded for this design package; some Steamworks pages require sign-in and must be rechecked in Steamworks.", "",
         "| POL ID | Platform | Rule | Source URL | Date checked | Conservative value used | Owner | Next review date |", "|---|---|---|---|---|---|---|---|"]
for row in POLICIES:
    lines.append("| `{}` | {} | {} | {} | {} | {} | {} | {} |".format(row[0], md(row[1]), md(row[2]), row[3], row[4], md(row[5]), md(row[6]), row[7]))
lines += ["", f"Total policy rows: **{len(POLICIES)}** (`POL-001..POL-{len(POLICIES):03d}`). No policy source was fetched live with an authenticated session in this design run; each row is marked for re-verification before release.", ""]
(REG / "policy-register.md").write_text("\n".join(lines), encoding="utf-8")

# traceability.csv
trace_path = REG / "traceability.csv"
n = 0
with trace_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id", "asset_or_data_id", "test_id", "status", "evidence"])
    for row in REQUIREMENTS:
        rid, stmt, area, prio, source, acc, method, tests = row
        design, system, component, asset, evidence = TRACE_CONTEXT[rid]
        for t in tests:
            w.writerow(["requirement", rid, rid, design, system, component, asset, t, "Specified - verification pending", evidence])
            n += 1

# reuse-register.csv
reuse_path = DOCS / "reuse-register.csv"
reuse_headers = ["component_id", "name", "category", "status", "version", "evidence", "capability_match", "dimension", "camera", "platform",
                 "api_events", "dependencies", "license_or_source", "integration_effort", "effort_saved", "limitations", "tests", "decision", "rationale"]
with reuse_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(reuse_headers)
    for row in REUSE_ROWS:
        w.writerow(row)

print(f"Wrote registers: {len(REQUIREMENTS)} requirements, {n} traceability links, {len(REUSE_ROWS)} reuse rows")
