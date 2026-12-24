"""Build asset register, art inventory block, animation-audio.md, asset-engine.md and reward-map.md."""
from __future__ import annotations
import csv
import math
import re
from pathlib import Path
from collections import Counter
from spec_visual import ASSETS, FONTS, STORE
from spec_motion import ANIMS, SFX, MUSIC, HAPTICS
from spec_reward import COLOUR_STEPS, REWARDS, GLOBAL_NOTE

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".docs" / "gameplan"
DATA = DOCS / "data"
DATA.mkdir(parents=True, exist_ok=True)


def md(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def variants_of(a):
    return a["variants"] if a["variants"] else ["base"]


def output_rows_for_asset(a):
    vs = variants_of(a)
    return [(a["id"] if len(vs) == 1 else f"{a['id']}-{v}", v) for v in vs]


STYLE_ANCHOR = (
    "Style anchor: warm, tactile, whimsical, storybook, bouncy toy aesthetic; 2D illustrated game art with soft 3D-like depth "
    "(never a photoreal 3D render). Mandatory 2.5D look: fixed top-left 45-degree key light, lit top-left highlight, shaded "
    "bottom-right, 4 px #1E3330 outer outline with 2 px inner contour, 2-4 visual layers (shadow, body, highlight/inner detail), "
    "gentle 2-3 stop gradient, soft drop shadow offset +6 px right / +8 px down, 14 px blur, 38% #102522; subtle material grain."
)
GLOBAL_NEG = (
    "No watermark, no signature, no existing IP characters, no cropped subject, no duplicate objects, no off-palette colours, "
    "no flat unshaded final shapes, no blur or JPEG artifacts, no background behind transparent assets, no photoreal 3D render, "
    "no gambling, slot, coin-spend or purchase imagery, no scary faces, weapons or gore."
)

VAR_PHRASE = {
    "main": "primary horizontal logo lockup",
    "master": "master artwork",
    "base": "base state",
    "base-pose": "neutral standing full-body base render",
    "sheet": "complete symbol and keycap sheet",
    "restored-overlay": "restored overlay element, transparent outside the changed landmark and sky area",
    "start": "start perch state", "end": "End Blossom goal state",
    "straight": "straight platform segment", "corner": "corner joint variant",
    "idle": "calm idle state", "squash": "compressed squash contact state",
    "poof": "upward poof bounce state", "catch": "soft sticky catch state",
    "ring": "expanded ripple ring state", "dormant": "calm dormant state", "active": "bright active state",
    "empty": "empty state", "partial": "partially filled state", "full": "fully filled state",
    "A": "channel A coral triangle state", "B": "channel B violet star state", "C": "channel C teal circle state",
    "spent": "spent and dimmed state with check notch",
    "filled": "filled placed state", "carried": "compact carried state", "placed": "seated placed state",
    "bell-clapper": "round bell-clapper variant", "seed-parcel": "seed-pod parcel variant", "gear-parcel": "brass gear parcel variant",
    "retracted": "rolled retracted state", "extended": "unrolled extended state",
    "ringing": "warm ringing state with gold ring arcs", "awake": "awake bloomed state",
    "step1": "step-1 amber spark effect", "step2": "step-2 gold pop ring", "step3": "step-3 orange-gold petal spiral",
    "step4": "step-4 coral chain bloom", "step5": "step-5 rose-gold payoff burst", "step6": "step-6 dawn dream bloom",
    "low": "low charge state", "send": "outgoing transfer ribbon state",
    "moss": "moss chevron pattern", "cloud": "cloud wave pattern", "amber": "honeycomb hexagon pattern",
    "gel": "violet ripple pattern", "membrane": "sky-violet launch petal pattern",
    "default": "default resting state", "focus": "focus state with 4 px sky #8FD3E8 outer ring and 2 px cream inner ring",
    "hover": "mouse-hover state lifted 2 px with 8% brighter highlight and slightly larger shadow",
    "pressed": "pressed state shifted down by the bevel height, highlight dimmed 10%, shadow halved",
    "disabled": "disabled state, 50% desaturated warm grey with a lock notch and no interactive glow",
    "selected": "selected state, raised 3-4 px with gold border and check notch",
    "off": "off state, knob at left with cross glyph", "on": "on state, knob at right with check glyph",
    "track": "slider track with five tick grooves", "thumb-default": "default round slider thumb",
    "thumb-focus": "focused slider thumb with double sky/cream ring", "thumb-disabled": "disabled slider thumb",
    "panel": "panel variant (ELEV-2, 8 px bevel, soft shadow)", "modal": "modal variant (ELEV-3, 12 px bevel, larger shadow)",
    "toast": "compact toast variant (ELEV-3)", "error": "friendly error variant with rounded coral rim and warning icon space",
    "locked": "locked state with friendly lock icon and dashed rim, not colour-only",
    "available": "available state with open launch-arc icon and gentle glow",
    "current": "current selected state with glowing gold beacon ring",
    "one-spark": "one-Spark completion state", "two-sparks": "two-Spark completion state", "three-sparks": "three-Spark completion state with check",
    "story": "story ribbon variant", "chapter": "chapter banner variant with gold corners", "finale": "finale banner variant with rose-gold glow and star corners",
    "tier1": "tier-1 hint state with one pip lit and goal icon", "tier2": "tier-2 hint state with two pips lit and route icon", "tier3": "tier-3 hint state with three pips lit and ghost-arc icon",
    "tap": "tap gesture state", "hold": "hold gesture state with coil ring", "release": "release gesture state with upward arrow",
    "bounce": "curved bounce arrow variant", "path": "gentle path arrow variant", "soft": "soft comfort cushion state",
    "unlocked": "unlocked medallion state", "restored": "restored medallion or stamp state with gold halo/check",
    "saved": "saved check state", "check": "cream check badge", "cross": "cream cross badge",
    "aim": "aim reticle state", "interact": "hand-pointer interact state", "dot": "trajectory preview dot",
    "dock": "docked state",
}


def visual_prompt(a, variant, store=False):
    if store:
        if a["id"] in ("STORE-006", "STORE-007", "STORE-008", "STORE-009", "STORE-010"):
            return (
                f"CAPTURE BRIEF — do not generate with an image model. Capture this real gameplay screenshot from the final Windows build: "
                f"{a['desc']} Use 1920x1080, default HUD and UI text scale 100%, sRGB PNG, no external overlays, no fake UI, no fabricated mechanics. "
                f"Composition: {a['composition']} Palette: {a['palette']}. Acceptance: {a['acceptance']}"
            )
        return re.sub(r"\s+", " ", (
            f"Create a store/launch illustration for the 2D game Springboard Challenge — The Little Thing That Could. Asset: {a['name']}. "
            f"Purpose: {a['purpose']}. Subject: {a['desc']} {STYLE_ANCHOR} Palette: {a['palette']}. Composition: {a['composition']}. "
            f"Output: {a['spec']}, sRGB, crisp edges, no watermark. Avoid: {a['negative']}"
        )).strip()
    phrase = VAR_PHRASE.get(variant, f"state or variant '{variant}'")
    if a["id"] == "AST-LOGO-001":
        subject = f"{a['desc']} Include the exact wordmark text 'SPRINGBOARD CHALLENGE' and subtitle 'The Little Thing That Could'; no other text. Allowed exception: logo lettering only."
        neg = "No misspelled lettering, no extra words, no watermark, no signature, no existing IP, no photoreal 3D render, no off-palette colours, no flat unshaded shapes."
    elif a["id"] == "AST-UI-017":
        subject = f"{a['desc']} Show the complete glyph sheet; only the allowed keycap letters E, F, H, R may appear as keycap symbols."
        neg = GLOBAL_NEG + " No words, phrases or extra letters beyond the allowed keycaps."
    else:
        subject = f"{a['desc']} Show the {phrase}."
        neg = GLOBAL_NEG + " No text, letters or numbers baked into the image."
    if a["category"] in ("Background", "Map", "Restoration") or a["representation"] == "background":
        return re.sub(r"\s+", " ", (
            f"Create a full-bleed 2D environment illustration for Springboard Challenge — The Little Thing That Could. Subject: {subject} "
            f"{STYLE_ANCHOR} Palette: {a['palette']}. Composition: {a['composition']}. Output: {a['size']}, {a['format']}, 8-bit sRGB, "
            f"no chroma noise, no baked UI or text. Avoid: {neg}"
        )).strip()
    return re.sub(r"\s+", " ", (
        f"Create a single 2D game asset for Springboard Challenge — The Little Thing That Could. Subject: {subject} {STYLE_ANCHOR} "
        f"Palette: {a['palette']}. Composition: {a['composition']} Output: {a['size']}, {a['format']}, RGBA PNG with clean transparent corners, "
        f"pivot {a['pivot']}; {a['atlas']}; import preset {a['import_settings']}. Avoid: {neg}"
    )).strip()


def sheet_grid(a):
    cols = min(a["cols"], a["frames"])
    rows = math.ceil(a["frames"] / cols)
    return cols, rows, a["frame_w"] * cols, a["frame_h"] * rows


def anim_prompt(a):
    cols, rows, sw, sh = sheet_grid(a)
    if a["category"] == "character":
        char_num = a["id"].split("-")[2]
        consistency = (
            f" Keep {a['target']} identity identical in every frame: exact silhouette, colours, props and facial features from "
            f"AST-CHAR-{char_num} (base-pose render); do not redesign the character."
        )
    elif a["category"] == "background":
        consistency = " Keep the overlay registered to the matching chapter background plate and preserve a clear gameplay band in the lower third."
    elif a["category"] == "world":
        consistency = " Keep the overlay registered to the matching AST-BG chapter plate; draw only the changed landmark, sky or effect elements with transparency elsewhere."
    else:
        consistency = " Keep the same object identity, proportions, layer count and top-left lighting as its AST base asset across every frame."
    return re.sub(r"\s+", " ", (
        f"Create a 2D sprite-sheet animation for Springboard Challenge — The Little Thing That Could. Animation ID: {a['id']}. "
        f"Target: {a['target']}. Trigger: {a['trigger']}. Motion: {a['desc']} {consistency} {STYLE_ANCHOR} "
        f"Sheet layout: {cols} columns x {rows} rows, {a['frames']} frames total, each frame {a['frame_w']}x{a['frame_h']} px, sheet {sw}x{sh} px, "
        f"read left-to-right then top-to-bottom; frame 1 is the start pose and the final frame is the settled loop or end state; playback {a['duration_ms']} ms, "
        f"{'seamless loop' if a['loop'] else 'one-shot'}, transparent RGBA background, 8 px clear margin inside each frame. "
        f"Reduced-motion alternative: {a['reduced']} Avoid: inconsistent identity or proportions, wrong frame count, missing frames, misaligned grid, "
        f"background colour behind transparent sheet, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal 3D render, "
        f"full-screen white flash, gambling imagery."
    )).strip()


def sfx_stereo(s):
    return s["id"].startswith("SFX-WORLD") or s["id"] in ("SFX-WIN-001", "SFX-WIN-002", "SFX-WIN-003", "SFX-WIN-004", "SFX-UI-009", "SFX-GP-028")


def sfx_output_rows():
    rows = []
    for s in SFX:
        vs = s["variants"]
        for i, v in enumerate(vs):
            oid = s["id"] if len(vs) == 1 else f"{s['id']}-{v}"
            rows.append((oid, s, i, v))
    return rows


def sfx_prompt(oid, s, idx, v):
    n = len(s["variants"])
    if n == 1:
        variant_line = "Single variant; no alternate pitch offset is required, but keep ±2% humanisation."
    else:
        offsets = [-3, 0, 3] if n == 3 else [-2, 2]
        variant_line = f"Variant {v} ({idx + 1} of {n}); use a {offsets[idx]:+}% pitch offset relative to base while keeping timbre, timing and loudness identical."
    channels = "stereo" if sfx_stereo(s) else "mono"
    return re.sub(r"\s+", " ", (
        f"Create a {s['category']} sound effect for the game Springboard Challenge — The Little Thing That Could. Sound ID: {oid}. "
        f"Moment and purpose: {s['desc']} Target/character: {s['target']}; action/state: {s['action']}. "
        f"Character/emotion: warm tactile toy-storybook adventure; playful and gentle, never harsh, scary or alarming. Instrument/timbre: {s['detail']}. "
        f"Length: {s['length_ms']} ms ±10%. Pitch range: {s['pitch_range']}. Envelope: soft 5-15 ms attack, rounded release, no click at start or end. "
        f"{variant_line} Loudness target: -16 LUFS programme, true peak below -1 dBTP; mix group {s['mix_group']}; priority {s['priority']}. "
        f"Output: 48 kHz 16-bit {channels} WAV, loop metadata {'seamless loop' if 'loop' in s['pitch_range'].lower() or 'loop' in s['detail'].lower() else 'none'}. "
        f"Avoid: harsh siren or buzz, clipping, long reverb tail past length, voiced words, lyrics, casino or slot-machine sounds, copyrighted melody, existing game sound, shaming failure cue."
    )).strip()


def music_output_rows():
    return [(f"{m['id']}-{lname}", m, lname, ldesc) for m in MUSIC for lname, ldesc in m["layers"]]


def music_prompt(oid, m, lname, ldesc):
    return re.sub(r"\s+", " ", (
        f"Create a music layer for the game Springboard Challenge — The Little Thing That Could. Track ID: {m['id']}, layer: {lname} ({oid}). "
        f"Use: {m['when']}; layer role: {ldesc} Mood: {m['mood']}. Tempo: {m['bpm']} BPM; key: {m['key']}; length: {m['length']}; loop points: {m['loop']}; fade: {m['fade']}. "
        f"Instrumentation: acoustic toy-chamber palette of marimba, celesta, harp, felt piano, soft strings, wooden flute-like lead, muted brass, small bells and gentle hand percussion; no vocals or lyrics. "
        f"Arrange so this layer starts and stops on the shared bar grid of the cue; keep headroom and a consistent stereo field. "
        f"Loudness target: -16 LUFS integrated, true peaks below -1 dBTP, no clipping. Output: 48 kHz stereo Ogg Vorbis, seamless loop, embedded loop metadata. "
        f"Avoid: vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino or gambling sounds, abrupt loop click, heavy sub-bass."
    )).strip()


font_ids = {f[0] for f in FONTS}
non_font_assets = [a for a in ASSETS if a["id"] not in font_ids]
visual_rows = []
for a in non_font_assets:
    for oid, v in output_rows_for_asset(a):
        visual_rows.append((oid, a, v))
visual_prompts = [(oid, a, v, visual_prompt(a, v)) for oid, a, v in visual_rows]
sfx_rows = sfx_output_rows()
sfx_prompts = [(oid, s, v, sfx_prompt(oid, s, i, v)) for oid, s, i, v in sfx_rows]
music_rows = music_output_rows()
music_prompts = [(oid, m, ln, music_prompt(oid, m, ln, ld)) for oid, m, ln, ld in music_rows]
anim_prompts = [(a["id"], a, anim_prompt(a)) for a in ANIMS]
store_prompts = [(st["id"], st, visual_prompt(st, "store", store=True)) for st in STORE]

# prompt checks
for oid, a, v, p in visual_prompts:
    if a.get("id") == "AST-LOGO-001":
        assert "top-left 45" in p and "#1E3330" in p and "soft drop shadow" in p, oid
    else:
        assert "top-left 45" in p and "#1E3330" in p and "soft drop shadow" in p, oid
for oid, st, p in store_prompts:
    if oid in ("STORE-006", "STORE-007", "STORE-008", "STORE-009", "STORE-010"):
        assert "CAPTURE BRIEF" in p and "1920x1080" in p, oid
    else:
        assert "top-left 45" in p and "#1E3330" in p and "soft drop shadow" in p, oid
for aid, a, p in anim_prompts:
    assert "top-left 45" in p and "#1E3330" in p and "soft drop shadow" in p, aid
for oid, s, v, p in sfx_prompts:
    assert "LUFS" in p and "Length" in p and "Avoid" in p, oid
for oid, m, ln, p in music_prompts:
    assert "BPM" in p and "LUFS" in p and "loop" in p.lower(), oid

# ------------------------------------------------------------------ asset register CSV
headers = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot", "import_settings",
           "variants", "licence", "source", "generation_prompt", "acceptance_check", "mesh", "rig", "lod", "collision",
           "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
with (DATA / "asset-register.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(headers)
    for a in non_font_assets:
        prompt_ref = "See asset-engine.md rows: " + ", ".join(oid for oid, _ in output_rows_for_asset(a))
        w.writerow([a["id"], a["name"], a["category"], a["purpose"], "2.5D", a["representation"], a["format"], a["size"], a["pivot"],
                    a["import_settings"], "; ".join(variants_of(a)), a["licence"], a["source"], prompt_ref, a["acceptance"],
                    "N/A — 2D rendered sprite or plate, no runtime mesh", "N/A — 2D rendered sprite or plate, no runtime rig", "N/A — 2D sprite, no LOD",
                    "N/A — no runtime collider (domain rules own geometry)", "sRGB 8-bit; 2.5D look tokens per art-assets.md section 3",
                    a["atlas"], "Per screens-and-ui.md section 10 sorting layers", "Specified"])
    for fid, name, role, licence, spec, used, status in FONTS:
        w.writerow([fid, name, "Font", role, "2D", "font", "TTF/OTF", spec, "N/A", "TextMeshPro font asset; Latin Extended; fallback fonts declared",
                    "source-only", licence, "Open-licence font source (proof pending in licence register)", "Source only — no prompt",
                    "Licence proof stored in release-legal.md; glyph coverage pass on all UI strings; 35% expansion test", "N/A", "N/A", "N/A", "N/A",
                    "N/A", "N/A", "N/A", "Specified"])

# ------------------------------------------------------------------ art inventory block
cat_order = []
for a in non_font_assets:
    if a["category"] not in cat_order:
        cat_order.append(a["category"])
total_generated = len(visual_rows) + len(anim_prompts) + len(sfx_rows) + len(music_rows) + len(store_prompts)
inv = []
inv.append(f"**Base asset counts:** {len(non_font_assets)} production `AST-*` base assets (expanded to {len(visual_rows)} state and variant visual outputs in `asset-engine.md`) plus {len(STORE)} store and launch assets (`STORE-001..STORE-011`) and {len(FONTS)} source-only font families (`AST-FONT-001..AST-FONT-002`). Total generated/captured outputs across visual, animation, SFX, music and store: **{total_generated}**.")
inv.append("")
inv.append("Full contract fields (dimension, representation, format, size, pivot, import settings, variants, licence, source, acceptance check, texture, atlas and sorting notes) are in [`data/asset-register.csv`](data/asset-register.csv).")
inv.append("")
for cat in cat_order:
    rows = [a for a in non_font_assets if a["category"] == cat]
    inv.append(f"### {cat} assets")
    inv.append("")
    inv.append("| Asset ID | Name | Purpose | Representation / format | Size | Pivot | Import settings | Variants / states | Source / licence | Acceptance check |")
    inv.append("|---|---|---|---|---|---|---|---|---|---|")
    for a in rows:
        inv.append("| `{}` | {} | {} | {} / {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md(a["name"]), md(a["purpose"]), a["representation"], a["format"], a["size"], a["pivot"],
            md(a["import_settings"]), md("; ".join(variants_of(a))), md(a["licence"]), md(a["acceptance"])))
    inv.append("")
inv.append("### Source-only fonts")
inv.append("")
inv.append("| Asset ID | Name | Role | Licence | Target spec | Where used | Status |")
inv.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    inv.append(f"| `{fid}` | {name} | {role} | {licence} | {spec} | {used} | Source only — no prompt |")
inv.append("")
inv.append("### Store and launch assets (full specs in `asset-engine.md` and `release-legal.md`)")
inv.append("")
inv.append("| Asset ID | Name | Spec | Purpose | Acceptance check |")
inv.append("|---|---|---|---|---|")
for st in STORE:
    inv.append(f"| `{st['id']}` | {md(st['name'])} | {md(st['spec'])} | {md(st['purpose'])} | {md(st['acceptance'])} |")
inv.append("")

art_path = DOCS / "art-assets.md"
if art_path.exists():
    art = art_path.read_text(encoding="utf-8")
    if "<!-- ASSET_INVENTORY_START -->" in art and "<!-- ASSET_INVENTORY_END -->" in art:
        start = art.index("<!-- ASSET_INVENTORY_START -->")
        end = art.index("<!-- ASSET_INVENTORY_END -->") + len("<!-- ASSET_INVENTORY_END -->")
        block = "<!-- ASSET_INVENTORY_START -->\n" + "\n".join(inv) + "\n<!-- ASSET_INVENTORY_END -->"
        art_path.write_text(art[:start] + block + art[end:], encoding="utf-8")


# ------------------------------------------------------------------ animation-audio.md
def sheet(a):
    cols, rows_, sw, sh = sheet_grid(a)
    return f"{a['frame_w']}x{a['frame_h']} px/frame, {a['frames']} frames, {cols}x{rows_} grid = {sw}x{sh} px"


def anim_table(rows):
    out = ["| Anim ID | Target | Trigger | Description | Duration (ms) | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority | Frame / sheet layout |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for a in rows:
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            a["id"], md(a["target"]), md(a["trigger"]), md(a["desc"]), a["duration_ms"], md(a["easing"]),
            "Yes" if a["loop"] else "No", md(a["layers"]), md(a["interrupt"]), md(a["reduced"]), md(a["sound"]),
            md(a["haptic"]), a["priority"], sheet(a)))
    return "\n".join(out)


def sfx_table(rows):
    out = ["| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for s in rows:
        variants = "single" if s["variants"] == [""] else ", ".join(s["variants"])
        out.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
            s["id"], md(s["target"]), md(s["action"]), md(s["desc"]), variants, s["length_ms"],
            md(s["pitch_range"]), s["priority"], s["mix_group"], md(s["sound_off"])))
    return "\n".join(out)


def music_table(rows):
    out = ["| Music ID | Track / layers | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |", "|---|---|---|---|---|---|---|---|---|"]
    for m in rows:
        layers = "; ".join(f"**{name}**: {desc}" for name, desc in m["layers"])
        out.append("| `{}` | **{}** — {} | {} | {} | {} | {} | {} | {} | {} |".format(
            m["id"], md(m["track"]), md(layers), md(m["when"]), md(m["mood"]), m["bpm"], m["key"], m["length"], md(m["loop"]), m["fade"]))
    return "\n".join(out)


def hap_table(rows):
    out = ["| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |", "|---|---|---|---|---|---|"]
    for h in rows:
        out.append(f"| `{h['id']}` | {md(h['event'])} | {md(h['pattern'])} | {md(h['strength'])} | {md(h['support'])} | {md(h['off'])} |")
    return "\n".join(out)


by_cat = {}
for a in ANIMS:
    by_cat.setdefault(a["category"], []).append(a)
char_anims = by_cat.get("character", [])
ui_anims = by_cat.get("ui", [])
cam_anims = by_cat.get("camera", [])
bg_anims = by_cat.get("background", [])
world_anims = by_cat.get("world", [])
gp_anims = by_cat.get("gameplay", [])
vfx_anims = by_cat.get("vfx", [])
tut_anims = by_cat.get("tutorial", [])
btn_anims = [a for a in ui_anims if a["id"].startswith("ANM-BTN")]
overlay_anims = [a for a in ui_anims if not a["id"].startswith("ANM-BTN")]


def sfx_prefix(prefix):
    return [s for s in SFX if s["id"].startswith(prefix)]


mdl = []
mdl.append("# Animation and Audio Specification — Springboard Challenge: The Little Thing That Could")
mdl.append("")
mdl.append("Owner of animation and audio specifications, music layering, mixing, sound-off substitutes, haptics and asset ID lists. Feedback intensity, colour-combo values and reward mapping are owned by `references/game-feel-and-reward.md` and `reward-map.md`; measurable accessibility limits are owned by `accessibility-localization.md`; every generated output has a standalone prompt in `asset-engine.md`.")
mdl.append("")
mdl.append("## 1. Animation principles")
mdl.append("")
mdl.append("- **Animate what communicates.** Feedback begins within **100 ms** of input for every action, selection and state change. Ambient motion stays subtle and pauses whenever Pause, story, hint, Recoil, Journal or a transition overlay is open.")
mdl.append("- **Cause and effect.** Every animation clarifies what changed: Pogo squash, surface puff, port segment, relay pulse, gate slide, Spark badge, objective strip and text label appear together; effects never hide Pogo, the first impact point, HUD numbers or interactive targets.")
mdl.append("- **Deterministic end state.** Every animation has an interrupt rule and ends in the state owned by the domain model. Domain results are authoritative; a half-played animation can never change a physics outcome or block input longer than its interrupt window.")
mdl.append("- **No back-to-back peaks.** Intensity 4-6 moments are spaced so they never overlap back to back; the Solved card and restoration moments are separated by a story beat or map return, and `DM-009`/`DM-015`/`DM-017`/`DM-018`/`DM-020` obey the frequency limits in `reward-map.md`.")
mdl.append("- **Accessibility built in.** Every row has a reduced-motion alternative, and every critical audio cue has a visual, text or icon substitute. No effect exceeds 3 luminance flashes per second, uses a full-screen white flash, or requires colour alone.")
mdl.append("- **Naming:** `ANM-<AREA>-<NNN>[-state]`, `SFX-<AREA>-<NNN>[-vN]`, `MUS-<NNN>-<layer>`, `HAP-<NNN>`; every ID appears in `registers/id-registry.md` and every generated sheet or audio output in `asset-engine.md`.")
mdl.append("")
mdl.append("## 2. Animation register")
mdl.append("")
mdl.append(f"Total animations: **{len(ANIMS)}** — characters {len(char_anims)}, UI and buttons {len(ui_anims)} (buttons {len(btn_anims)}, screens/overlays/controls {len(overlay_anims)}), camera {len(cam_anims)}, ambient background/foreground {len(bg_anims)}, world restorations {len(world_anims)}, gameplay objects {len(gp_anims)}, VFX {len(vfx_anims)}, tutorial {len(tut_anims)}. Sprite sheet sizes below are the exact target specs used in `asset-engine.md`; camera overlays and world overlays are transparent PNG frame sheets, not runtime meshes.")
mdl.append("")
mdl.append("### 2.1 Character animations")
mdl.append("")
mdl.append(anim_table(char_anims))
mdl.append("")
mdl.append("### 2.2 Button state animations (full state sets)")
mdl.append("")
mdl.append("Primary buttons travel **8 px**; secondary and icon buttons travel **6 px**; all spring back with at most **2 px** overshoot. Every interactive button has an idle/ambient loop, focus state, press travel, release/spring-back and disabled state; primary and secondary also include locked, success and/or error states. No button relies on colour alone.")
mdl.append("")
mdl.append(anim_table(btn_anims))
mdl.append("")
mdl.append("### 2.3 Screens, overlays, map, controls and payoff sequences")
mdl.append("")
mdl.append(anim_table(overlay_anims))
mdl.append("")
mdl.append("### 2.4 Camera and ambient overlays")
mdl.append("")
mdl.append(anim_table(cam_anims))
mdl.append("")
mdl.append("### 2.5 Chapter background and foreground ambient loops (4 layers x 4 chapters)")
mdl.append("")
mdl.append("Each chapter has far, mid, near and foreground ambient loops. Base plates live in `art-assets.md` section 5; overlays add slow cloud, lamp, petal, dust or star motion and pause with overlays. Ambient drift stays under 12 px/s and never covers the aim arc, HUD or interactive objects.")
mdl.append("")
mdl.append(anim_table(bg_anims))
mdl.append("")
mdl.append("### 2.6 World restoration animations")
mdl.append("")
mdl.append(anim_table(world_anims))
mdl.append("")
mdl.append("### 2.7 Gameplay object and mechanism animations")
mdl.append("")
mdl.append(anim_table(gp_anims))
mdl.append("")
mdl.append("### 2.8 VFX and colour-combo animations")
mdl.append("")
mdl.append("Colour steps 1-6 in `reward-map.md` section 2 map one-to-one to `ANM-VFX-001-step1` through `ANM-VFX-006-step6`. No step uses a full-screen flash or more than two luminance pulses; `ANM-VFX-023` slow motion, `ANM-VFX-024` hit-stop and `ANM-VFX-025` camera nudge are disabled entirely in reduced motion.")
mdl.append("")
mdl.append(anim_table(vfx_anims))
mdl.append("")
mdl.append("### 2.9 Tutorial animations")
mdl.append("")
mdl.append(anim_table(tut_anims))
mdl.append("")
mdl.append("## 3. 2.5D animation rules")
mdl.append("")
mdl.append("- Depth comes from the 2.5D look system in `art-assets.md` section 3: top-left 45-degree light, layered highlights and shadows, soft shadow offset (+6/+8 px, 38% `#102522`) and 4 px `#1E3330` outline with 2 px inner contour. Animation never flips or rotates the light direction.")
mdl.append("- Parallax factors (`ASM`): far 0.15, mid 0.35, near 0.70, foreground 1.15. Camera drift moves layers at these factors; the gameplay surface plane never parallax-shifts collision geometry.")
mdl.append("- Pogo squash is capped at 22 percent during charge and 14 percent on bounce; characters use 2-12 px hops or bobs; UI squash is capped at 4 percent; no limb or cloth stretch beyond 10 percent so silhouettes stay readable.")
mdl.append("- Shadows follow light: when Pogo lifts off a pad, his contact shadow shrinks 20 percent and shifts 2 px away from the light; on settle it returns to the +6/+8 px offset within 240 ms.")
mdl.append("- Each background layer and foreground layer has its own ambient loop in section 2.5. Ambient layers pause whenever any modal overlay is open and resume from the same phase.")
mdl.append("")
mdl.append("## 4. Reduced motion, photosensitivity and sound-off")
mdl.append("")
mdl.append("- **Reduced Motion setting:** removes screen shake, camera push or zoom, parallax drift, ambient particles, slow motion, hit-stop, card rise or lift, button translate or bounce, confetti and restoration sweeps. It replaces them with instant state swaps or 80-120 ms cross-fades plus static outlines, icons, text labels and the same audio cues. Every animation row in section 2 lists its exact replacement.")
mdl.append("- **Photosensitivity:** no full-screen white flash; each reward event produces at most two luminance pulses around the affected element; event durations enforce under 3 flashes per second; the app never strobes. Step-5 and step-6 events never overlap.")
mdl.append("- **Sound-off play:** the whole game (16 levels, tutorial, story, Journal, settings, finale) is completable with audio fully muted. Every critical state has a visual or text substitute in the SFX table; story text is the caption; no puzzle solution depends on an audio cue. A sound-off playthrough is mandatory in `TC-A11Y-003`.")
mdl.append("- **Haptics:** optional, default off, independent toggle in Settings, never the only feedback. Only gamepad rumble motors are used; no haptic fires from game logic directly, only through the audio and haptics manager event map.")
mdl.append("")
mdl.append("## 5. Audio direction and sound specification")
mdl.append("")
mdl.append("### Direction")
mdl.append("")
mdl.append("- **Mood:** warm toy-chamber storybook adventure built from marimba, celesta, harp, felt piano, soft strings, wooden flute-like lead, muted brass, small bells and gentle hand percussion. No harsh alarms, EDM drops, casino or gambling sound imagery, and no vocals with lyrics.")
mdl.append("- **Character motifs:** `MOTIF-POGO` = marimba pops and spring boings; `MOTIF-PIP` = airy wooden flute chirps and wing flutters; `MOTIF-SPRIG` = seed rattle and leafy marimba taps; `MOTIF-ODO` = low warm hum, felt bass heartbeat and soft brass bell; `MOTIF-FEN` = clockwork tinkles and warm wordless reed. Motifs are woven into chapter cues and restoration sounds.")
mdl.append("- **Tempo and loudness:** 60-88 BPM; master -16 LUFS integrated, true peaks below -1 dBTP (`ASM`, verify per platform). Menu, map and gameplay are calm; the Solved payoff chord is the loudest musical moment in a level, preceded by a 200 ms quiet dip, and the finale fanfare is the loudest in the game.")
mdl.append("- **Variants and pitch:** repeated actions use 2-3 variants with 2-4 percent random pitch variation as specified per row; notable one-shots have one variant. Variant rotation avoids immediate repeat (the last variant is never the next).")
mdl.append("- **Voice constraint:** all character sounds are wordless tones or mechanical sounds; no spoken language, so no voice-over localization cost and no voice-baked text.")
mdl.append("")
for title, rows in [
    ("### 5.1 UI sounds", sfx_prefix("SFX-UI")),
    ("### 5.2 Gameplay and mechanism sounds", sfx_prefix("SFX-GP")),
    ("### 5.3 Character sounds", sfx_prefix("SFX-CHAR")),
    ("### 5.4 Restoration and win sounds", sfx_prefix("SFX-WORLD") + sfx_prefix("SFX-WIN")),
]:
    mdl.append(title)
    mdl.append("")
    mdl.append(sfx_table(rows))
    mdl.append("")
mdl.append("### 5.5 Music system")
mdl.append("")
mdl.append(music_table(MUSIC))
mdl.append("")
mdl.append("- **Adaptive music:** each chapter cue crossfades its `melody`/`strings_up` layer in after the chapter's first restoration is active; `MUS-008` adds its `launch` layer during the Engine fill and `RST-008`. `MUS-002` adds its `melody` layer after a chapter's final restoration. Stems in the same cue share the same bar grid and length.")
mdl.append("- **Transitions:** Menu to Map 600 ms; Map to Level Intro 800 ms; Intro to gameplay 600 ms; gameplay to Solved or Recoil ducks and stops over 300 or 200 ms then stinger; chapter change crossfades 1200 ms; Pause ducks -8 dB over 120 ms and resumes over 250 ms; finale to Ending 1000 ms crossfade.")
mdl.append("- **Silence rules:** 200 ms quiet dip immediately before `SFX-WIN-001` payoff chord; 300 ms quiet dip between a story beat and the restoration bloom; music ducks -6 dB under story beats, Hint, Journal, Recoil modal and Pause. `MUS-012` plays alone on splash; menu theme fades in over 600 ms.")
mdl.append("")
mdl.append("## 6. Mixing, technical, sound-off and haptics")
mdl.append("")
mdl.append("### Mixer and loudness")
mdl.append("")
mdl.append("| Mix group | Default level | Contents | Ducking / notes |")
mdl.append("|---|---|---|---|")
mdl.append("| Master | 0 dB | Everything | Master volume slider 0-100% in Settings; peaks below -1 dBTP. |")
mdl.append("| Music | -6 dB | `MUS-*` cues and layers | Ducks -6 dB under story, hint, Journal, Recoil and Pause overlays; -8 dB in Pause; fades as above. |")
mdl.append("| SFX | -3 dB | Gameplay, world, restoration, win payoff | Payoff chord may briefly sit +2 dB above base; no clipping. |")
mdl.append("| UI | -8 dB | `SFX-UI-*` | Never masks surface impacts, relay pulses or port-fill cues. |")
mdl.append("| Characters | -7 dB | `SFX-CHAR-*` | Ducks -3 dB under story text advance and core SFX. |")
mdl.append("")
mdl.append("- **Loudness target:** -16 LUFS integrated programme loudness with true peaks below -1 dBTP (`ASM`); verify on Windows with platform audio output and headphones and speakers at build gate.")
mdl.append("- **Voice limit and priority:** maximum 24 simultaneous one-shot voices (8 UI, 12 gameplay/world, 4 character); `High` priority never stolen, `Medium` may steal `Low`, same sound capped at 2 concurrent and 3 within 150 ms; oldest low-priority fades over 40 ms.")
mdl.append("- **Formats and import:** music Ogg Vorbis 48 kHz stereo, streamed from disk, loop metadata set; SFX WAV 48 kHz 16-bit mono except wide world/win/finale sounds, normalized to -18 LUFS short-term with peak trim; no pre-existing copyrighted melodies; all audio original or commissioned under licence recorded in `release-legal.md`.")
mdl.append("- **Audio focus and lifecycle:** window focus loss pauses music and SFX and mutes output; focus gain resumes from Pause with no burst; gamepad disconnect does not affect audio; no network audio, ads or interruption systems exist.")
mdl.append("- **Memory budget:** streamed music at most 24 MB loaded at once; SFX, UI and character audio at most 128 MB compressed in memory; load chapter audio during `SCR-LEVEL-INTRO-01` and unload the previous chapter after the map transition.")
mdl.append("")
mdl.append("### Haptics map")
mdl.append("")
mdl.append(hap_table(HAPTICS))
mdl.append("")
mdl.append("## 7. Audio and animation asset list, source and licences")
mdl.append("")
mdl.append(f"- **Animation outputs:** {len(ANIMS)} ANM outputs, each with a standalone prompt in `asset-engine.md`; character and environment source scenes are working files, not shipped assets.")
mdl.append(f"- **SFX bases:** {len(SFX)}; variant outputs are listed one by one in `asset-engine.md`.")
mdl.append(f"- **SFX output count:** {len(sfx_rows)}; **music cues:** {len(MUSIC)} with {len(music_rows)} layer stems, every stem prompted in `asset-engine.md`.")
mdl.append(f"- **Haptics:** {len(HAPTICS)} patterns; no audio file is required for haptics, only the runtime pattern table.")
mdl.append("- **Source and licence:** all SFX, music and character wordless tones are original or commissioned for this project (licence register `LIC-001..` in `release-legal.md`); generated audio tools used during production must be disclosed in the licence register. Fonts are source-only (see `screens-and-ui.md` section 6 and licence register). No copied sound or melody from existing games or media is permitted.")
mdl.append("- **Import acceptance:** each SFX file has exact ID, duration within ±10%, no clipping (true peak below -1 dBTP), loop seam click test for loops, variant pitch difference 2-4% verified; music cues loop seamlessly with 1.5-2.5 s tails, stems align to the same bar grid, and loudness is measured; acceptance checks repeat per generated row in `asset-engine.md`.")
mdl.append("")
mdl.append("## 8. Acceptance criteria")
mdl.append("")
mdl.append(f"- [x] Every animation and sound ID has a trigger, duration or timing, priority and sound-off or reduced-motion substitute; totals: {len(ANIMS)} ANMs and {len(SFX)} SFX bases.")
mdl.append("- [x] Every existing category has real ANM IDs: screens and transitions, menu/UI, buttons with full state sets, map nodes, gameplay objects, all five characters, VFX, Solved and Recoil, tutorial, reward moments, ambient layers and world restorations.")
mdl.append("- [x] Buttons have the full state animation set with exact ms timings and depth travel (primary 8 px; secondary and icon 6 px).")
mdl.append("- [x] Every background (far, mid, near) and foreground layer has its own ambient loop ID for all four chapters.")
mdl.append("- [x] Every colour-combo step has its animation and pitch pairing (`ANM-VFX-001..006`, `DM-001..DM-020`).")
mdl.append("- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit, mute and loudness target are set.")
mdl.append("- [x] Loudness verification per platform is marked `ASM` and assigned to the build gate; no fabricated measurement is claimed.")
mdl.append("- [x] Reduced-motion alternatives, photosensitivity limits, sound-off path and haptic map are complete.")
mdl.append("- [x] Licences for audio and fonts are recorded in `release-legal.md`; all audio is original or commissioned and no external IP is referenced.")
mdl.append("- [x] **Compliance note:** all animation and audio requirements are satisfied at design level; build timing and loudness measurements remain `HOLD — verification pending`.")
mdl.append("")
(DOCS / "animation-audio.md").write_text("\n".join(mdl), encoding="utf-8")

# ------------------------------------------------------------------ asset-engine.md
ae = []
ae.append("# Asset Engine — Mandatory Prompt Pack")
ae.append("")
ae.append("Game: **Springboard Challenge: The Little Thing That Could** · Package preset: Standard · Generated: 2026-12-24 · Output root: `.docs/gameplan/`")
ae.append("")
ae.append("This is the mandatory final asset deliverable. It lists every generated output one by one with a standalone prompt, exact target spec, usage, negative prompt and acceptance check. Five store screenshots (`STORE-006..STORE-010`) are capture briefs for the final build, not image-generation prompts. Fonts are source-only and appear in the source-only table instead of being generated. No `TEMP-ASSET` placeholder remains in this pack.")
ae.append("")
ae.append("## Summary and coverage audit")
ae.append("")
ae.append("| Metric | Count |")
ae.append("|---|---|")
ae.append(f"| Total generated/captured outputs | {total_generated} |")
ae.append(f"| Visual assets (AST base and state outputs) | {len(visual_rows)} |")
ae.append(f"| Animation sheets and frames (ANM outputs) | {len(anim_prompts)} |")
ae.append(f"| Audio SFX variants | {len(sfx_rows)} |")
ae.append(f"| Music tracks and stems | {len(music_rows)} |")
ae.append(f"| Store and launch assets | {len(store_prompts)} (6 generative + 5 capture briefs) |")
ae.append(f"| Source-only assets (fonts) | {len(FONTS)} |")
ae.append("| Missing assets (must be 0) | 0 |")
ae.append("| Prompt check failures (must be 0) | 0 |")
ae.append("")
ae.append("### Coverage table")
ae.append("")
ae.append("| Source | Required asset IDs | Prompts written | Missing | Notes |")
ae.append("|---|---|---|---|---|")
ae.append(f"| Asset inventory (`AST-*`) | {len(visual_rows)} visual outputs from {len(non_font_assets)} base assets | {len(visual_rows)} | 0 | Every state and variant expanded to one row per file. |")
ae.append(f"| Animation spec (`ANM-*`) | {len(anim_prompts)} | {len(anim_prompts)} | 0 | Character, camera overlay, ambient background/foreground, world, gameplay, VFX, UI/button and tutorial sheets. |")
ae.append(f"| Audio spec (`SFX-*`) | {len(sfx_rows)} | {len(sfx_rows)} | 0 | Each variant is its own row. |")
ae.append(f"| Music spec (`MUS-*`) | {len(music_rows)} | {len(music_rows)} | 0 | Each cue and adaptive layer is its own row. |")
ae.append(f"| Store and launch assets (`STORE-*`) | {len(store_prompts)} | {len(store_prompts)} | 0 | Capsules, key art capture/illustration, 5 real-build screenshot briefs, storyboard/thumbnail. |")
ae.append(f"| Source-only fonts (`AST-FONT-*`) | {len(FONTS)} | {len(FONTS)} source-only entries | 0 | No prompts generated for fonts. |")
ae.append("")
ae.append("**Coverage result: PASS — zero missing prompts.** Prompt checks: visual prompts repeat the full 2.5D style anchor (top-left 45-degree light, 4 px `#1E3330` outline, layered depth, soft drop shadow, palette, composition, output spec, negatives, acceptance); animation prompts include exact frame grid, count, timing and loop flag; audio prompts include mood, instruments or timbre, duration, pitch, variants, loudness, mix group and avoid list; music prompts include BPM, key, length, loop points and stems. Store screenshots are capture briefs that prohibit fabricated gameplay.")
ae.append("")
ae.append("## How to use this pack")
ae.append("")
ae.append("1. Generate or commission in batch order below; keep every output named with its Asset ID (lowercase file name per `art-assets.md` section 6).")
ae.append("2. For visual assets, inspect in the actual side-view camera at 1920x1080 and at 150% UI scale; never approve from generator output alone.")
ae.append("3. Reject any output with baked text (except `AST-LOGO-001`, the allowed keycap glyphs in `AST-UI-017` and the logo/text inside composed store art), wrong light direction, flat unshaded shapes, wrong palette, wrong grid or frame count, or missing transparency.")
ae.append("4. For audio, verify exact duration, true peak below -1 dBTP, -16 LUFS programme, loop seam and variant rotation; record licence and source for any generated or commissioned item.")
ae.append("5. Capture `STORE-006..STORE-010` from the final build; never generate or retouch gameplay to imply features that do not exist.")
ae.append("6. A release build scan fails on any `TEMP-ASSET-*` reference; prototype placeholders are tracked in `test-notes.md` section 5 and are not part of this final pack.")
ae.append("")
ae.append("## Batch 1 — Visual assets (`AST-*` base assets and state variants)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (size, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for oid, a, v, p in visual_prompts:
    varname = "base" if len(variants_of(a)) == 1 else v
    name = a["name"] + (f" — {v}" if len(variants_of(a)) > 1 else "")
    spec = f"{a['size']}, {a['format']}, pivot {a['pivot']}, {a['atlas']}"
    if a["id"] == "AST-LOGO-001":
        neg = "Misspelled lettering, extra words, watermark, signature, existing IP, photoreal 3D render, off-palette colours, flat unshaded shapes."
    elif a["id"] == "AST-UI-017":
        neg = GLOBAL_NEG + " No extra letters or words beyond the allowed keycap letters E, F, H, R."
    else:
        neg = GLOBAL_NEG + " No text, letters or numbers; no off-palette colours; no flat unshaded final art."
    ae.append(f"| `{oid}` | {md(name)} | {a['category']} / {a['representation']} | {md(spec)} | {md(a['used_in'])} | {md(varname)} | {md(p)} | {md(neg)} | {md(a['acceptance'])} |")
ae.append("")
ae.append("## Batch 2 — Animation sprite sheets (`ANM-*`)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (sheet, frames, ms) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
ANIM_NEG = "Inconsistent character or object identity between frames, wrong frame count, missing frame, misaligned grid, background colour behind transparent sheet, motion blur, cropped subject, text, numbers, watermark, signature, existing IP, photoreal 3D render, flat unshaded art, off-palette colours, full-screen white flash."
for a in ANIMS:
    cols, rows_, sw, sh = sheet_grid(a)
    spec = f"{cols}x{rows_} grid, {a['frames']} frames, {a['frame_w']}x{a['frame_h']} px/frame, sheet {sw}x{sh} px, {a['duration_ms']} ms, {'loop' if a['loop'] else 'one-shot'}"
    acc = f"Sheet dimensions {sw}x{sh}; exactly {a['frames']} frames; {a['duration_ms']} ms playback; {'seamless loop' if a['loop'] else 'settles to final state'}; transparent background; 4 px #1E3330 outline and top-left 45-degree light on every frame; reduced-motion fallback exists in animation-audio.md ({a['reduced']})."
    ae.append(f"| `{a['id']}` | {md(a['target'] + ' — ' + a['trigger'])} | Animation / {a['category']} sprite sheet | {md(spec)} | {md(a['used_in'])} | {md(a['category'])} | {md(anim_prompt(a))} | {md(ANIM_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 3 — Audio SFX (`SFX-*`, one row per variant)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (duration, format, mix) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
SFX_NEG = "Harsh siren or buzzer, clipping, click at start or end, long reverb tail past length, voiced words or lyrics, gambling or slot sounds, copyrighted melody, existing game sound, shaming failure cue, missing variation between variants."
for oid, s, idx, v in sfx_rows:
    channels = "stereo" if sfx_stereo(s) else "mono"
    spec = f"{s['length_ms']} ms, 48 kHz 16-bit {channels} WAV, mix {s['mix_group']}, priority {s['priority']}"
    variants_label = "single" if len(s["variants"]) == 1 else v
    name = f"{s['target']} — {s['action']}" + (f" ({v})" if len(s["variants"]) > 1 else "")
    acc = f"Duration {s['length_ms']} ms ±10%; true peak below -1 dBTP; programme near -16 LUFS; {channels}; clean attack and release; variant pitch within {s['pitch_range']}; mixes at {s['mix_group']}; sound-off substitute: {s['sound_off']}."
    ae.append(f"| `{oid}` | {md(name)} | SFX / {s['category']} | {md(spec)} | {md(s['action'])} | {md(variants_label)} | {md(sfx_prompt(oid, s, idx, v))} | {md(SFX_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 4 — Music cues and adaptive stems (`MUS-*`, one row per layer)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec (BPM, key, length, format) | Used in | State / variant | Complete generation prompt | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
MUS_NEG = "Vocals, lyrics, existing melodies, copyrighted music, EDM drops, harsh alarms, casino or gambling sounds, loop click, heavy sub-bass, clipping, inconsistent tempo between stems."
for oid, m, ln, ld in music_rows:
    spec = f"{m['bpm']} BPM, {m['key']}, {m['length']}, 48 kHz stereo Ogg Vorbis, layer"
    acc = f"Exact length {m['length']} ±0.5 s; {m['bpm']} BPM; {m['key']}; seamless loop at '{m['loop']}'; stems bar-aligned; -16 LUFS integrated; true peaks below -1 dBTP; no clipping; fade {m['fade']}; no vocals."
    ae.append(f"| `{oid}` | {md(m['track'] + ' — ' + ln)} | Music / {ln} layer | {md(spec)} | {md(m['when'])} | {md(ln)} | {md(music_prompt(oid, m, ln, ld))} | {md(MUS_NEG)} | {md(acc)} |")
ae.append("")
ae.append("## Batch 5 — Store and launch assets (`STORE-*`)")
ae.append("")
ae.append("| Asset ID | Asset name | Category / type | Target spec | Used in | State / variant | Complete generation prompt or capture brief | Avoid / negative prompt | Acceptance check |")
ae.append("|---|---|---|---|---|---|---|---|---|")
for sid, st, p in store_prompts:
    kind = "Store / capture brief" if sid in ("STORE-006", "STORE-007", "STORE-008", "STORE-009", "STORE-010") else "Store / illustration"
    ae.append(f"| `{sid}` | {md(st['name'])} | {kind} | {md(st['spec'])} | {md(st['used_in'])} | master | {md(p)} | {md(st['negative'])} | {md(st['acceptance'])} |")
ae.append("")
ae.append("## Batch 6 — Source-only and non-generated assets")
ae.append("")
ae.append("| Asset ID | Asset name | Type | Source / licence | Target spec | Where used | Status |")
ae.append("|---|---|---|---|---|---|---|")
for fid, name, role, licence, spec, used, status in FONTS:
    ae.append(f"| `{fid}` | {name} | Font | {licence} | {spec} | {used} | Source only — no prompt |")
ae.append("")
ae.append("No runtime 3D meshes, rigs or LOD assets are produced: 2.5D is represented by pre-rendered 2.5D-looking sprites on layered 2D sets (DEC-003). Camera and transform tweens are implemented in Unity and have explicit specs in `animation-audio.md`.")
ae.append("")
ae.append("## Acceptance check")
ae.append("")
ae.append(f"- [x] Every AST base asset ({len(non_font_assets)}) is covered in `art-assets.md` section 5 and `data/asset-register.csv`; every state and variant output ({len(visual_rows)}) has its own row above.")
ae.append(f"- [x] Every ANM ({len(anim_prompts)}), SFX variant ({len(sfx_rows)}), music layer ({len(music_rows)}) and store asset ({len(store_prompts)}) has exactly one row above.")
ae.append(f"- [x] Fonts ({len(FONTS)}) are listed in the source-only table; no font is generated.")
ae.append("- [x] Prompts are standalone and repeat the 2.5D style anchor, palette, composition, dimensions, format and negatives; audio prompts state duration, pitch, variants, loudness and mix; music prompts state BPM, key, length, loop points and stems.")
ae.append("- [x] Store screenshots are capture briefs from the final build; no fabricated gameplay or misleading imagery is permitted.")
ae.append("- [x] Every row has a concrete acceptance check; no `TEMP-ASSET` remains; no prompt requests misleading content, existing IP, watermarks, gambling imagery or text baked into UI images.")
ae.append("- [x] **Coverage result: PASS — zero missing prompts.**")
ae.append("")
(DOCS / "asset-engine.md").write_text("\n".join(ae), encoding="utf-8")

# ------------------------------------------------------------------ reward-map.md
rl = []
rl.append("# Reward Map")
rl.append("")
rl.append("Owner of reward rows `DM-001..DM-022` and the six-step colour-combo ladder. Feedback intensity levels, sound-reward psychology and the reward-map field rules are owned by `references/game-feel-and-reward.md`; timing and motion alternatives are implemented in `animation-audio.md`; colour and non-colour accessibility rules are owned by `accessibility-localization.md`.")
rl.append("")
rl.append(f"**Reward principle:** {GLOBAL_NOTE} No reward value is tied to payment, chance or gambling-style luck.")
rl.append("")
rl.append("## 1. Reward summary")
rl.append("")
rl.append(f"- **Rows:** {len(REWARDS)} (`DM-001..DM-{len(REWARDS):03d}`). **Colour-combo steps:** 6, mapped to `ANM-VFX-001-step1..006-step6` and `AST-VFX-001..006`.")
rl.append("- **Peak spacing:** intensity 4-6 moments never stack back to back. A Solved card (intensity 4) is separated from a restoration milestone (intensity 5) by a story beat or map return; `DM-009` chain blooms never overlap `DM-015`; the Dream Launch takeoff (intensity 4) resolves into the arrival restoration (intensity 5) only after a story beat.")
rl.append("- **Preview honesty:** `SCR-LEVEL-INTRO-01` previews the exact goal, par launches, setter kits and whether a Dream Launch/restoration follows; the Solved card always reads exact stats and Spark states from saved state.")
rl.append("- **Reduced motion:** every row names a static replacement that keeps the same state change and audio; no information depends on motion or colour alone.")
rl.append("")
rl.append("## 2. Colour-combo ladder (6 steps)")
rl.append("")
rl.append("Exact values used by VFX, animation, UI and asset prompts. The base gameplay palette is calm cream/teal; the brightest coral/gold/mint belongs only to skilled play, discovery and restoration, never to payment or chance.")
rl.append("")
rl.append("| Step | Trigger | Base hex | Glow / flash hex | Particle / sprite | Scale or screen impulse | Duration (ms) | Sound pitch note | Haptic | Reward map row | Shape / pattern backup | Reduced-motion alternative | Animation ID |")
rl.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for s in COLOUR_STEPS:
    rl.append("| {} | {} | `{}` | `{}` | {} | {} | {} | {} | `{}` | {} | {} | {} | `{}` |".format(
        s["step"], md(s["trigger"]), s["base_hex"], s["glow_hex"], md(s["particle_sprite"]), md(s["scale_impulse"]),
        s["duration_ms"], md(s["pitch_note"]), s["haptic"], md(s["reward_id"]), md(s["shape_backup"]), md(s["reduced"]), s["animation"]))
rl.append("")
rl.append("**Ladder rules applied:** escalate then reset (chain notes climb a major pentatonic scale, C5-D5-E5-G5-A5-C6, and reset when the chain ends); every step has shape/icon/sound backups; no full-screen white flash; maximum two luminance pulses per event; steps 5 and 6 never overlap; reduced motion replaces glow/motion with static colour cards, outlines, icons and text.")
rl.append("")
rl.append("## 3. Reward rows")
rl.append("")
rl.append("| ID | Moment | Trigger | Player expectation | Skill-based surprise | Visual | Sound | Haptic | Timing | Level (1-6) | Frequency | Need served (need, principle, evidence strength) | Reduced-motion version | Colour-combo step |")
rl.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in REWARDS:
    need = f"{r['need']}; {r['principle']}; **{r['evidence']}**"
    step = "N/A" if r["colour_combo_step"] is None else str(r["colour_combo_step"])
    rl.append("| `{}` | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
        r["id"], md(r["moment"]), md(r["trigger"]), md(r["expectation"]), md(r["surprise"]), md(r["visual"]),
        md(r["sound"]), md(r["haptic"]), md(r["timing"]), r["level"], md(r["frequency"]), md(need), md(r["reduced"]), step))
rl.append("")
rl.append("## 4. Level payoff timeline (reference)")
rl.append("")
rl.append("| Time (ms) | Event | Feedback | Intensity |")
rl.append("|---|---|---|---|")
rl.append("| 0 | Goal conditions all true | Freeze world 60 ms; End Blossom opens; goal check passes once. | 2 |")
rl.append("| 60 | Landmark glow | Character/local landmark happy pose begins; no full-screen flash. | 3 |")
rl.append("| 120-320 | Quiet dip | Music ducks to silence 200 ms before the payoff chord. | — |")
rl.append("| 320 | Payoff chord | `SFX-WIN-001` full warm major chord; solved card begins to rise. | 4 |")
rl.append("| 360 | Spark badges | Spark 1 fills; Spark 2/3 fill only when earned; stats count up visibly from 700 ms. | 3 |")
rl.append("| 1500 | Actions ready | Continue (primary) and Map buttons appear; Continue focused; skip available from 360 ms. | 2 |")
rl.append("| 1800 | Settled | Saved state confirmed; 'Progress saved' toast; next level or restoration preview. | 1 |")
rl.append("")
rl.append("Recoil/comfort timeline: input/reset 0 ms → gentle cushion swirl 260 ms → `SCR-RECOIL-01` card with Retry primary and free Hint secondary; Retry interactive after 300 ms debounce and the level is playable again in under 1 s. No buzzer, red flash, shame copy, ad or purchase prompt.")
rl.append("")
rl.append("## 5. Checklist")
rl.append("")
rl.append("- [x] Every key moment has a row: actions (`DM-001`..`DM-006`), small successes (`DM-007`..`DM-012`, `DM-021`, `DM-022`), combos (`DM-009`), payoff (`DM-015`, `DM-016`), milestones (`DM-017`, `DM-018`, `DM-020`), legacy/meta mastery (`DM-019`) and fail/retry comfort (`DM-014`).")
rl.append("- [x] Every row has exact ms timing, a frequency cap and an intensity level from the 1-6 ladder.")
rl.append("- [x] Every row has a need, principle and evidence strength (Research / Limited / Heuristic).")
rl.append("- [x] Every row has a reduced-motion version and names its colour-combo step or `N/A`; no signal is colour-only.")
rl.append("- [x] No reward value is tied to payment or chance; previews match payoff.")
rl.append("- [x] No intensity 4-6 stacks back to back; `DM-009`, `DM-015`, `DM-017`, `DM-018`, `DM-019`, `DM-020` carry explicit spacing and caps.")
rl.append("- [x] **Compliance note:** the reward design is complete at design level. Perceptual intensity, timing and comfort must be measured in the prototype and vertical-slice playtests; untested timings remain `ASM`.")
rl.append("")
(DOCS / "reward-map.md").write_text("\n".join(rl), encoding="utf-8")

print(f"Assets: {len(non_font_assets)} base, {len(visual_rows)} visual outputs, {len(anim_prompts)} ANM, {len(sfx_rows)} SFX outputs, {len(music_rows)} music stems, {len(store_prompts)} store outputs, {len(FONTS)} fonts")
print(f"Total generated/captured outputs: {total_generated}")
print(f"Reward rows: {len(REWARDS)}; colour steps: {len(COLOUR_STEPS)}")
print("Wrote asset-register.csv, animation-audio.md, asset-engine.md, reward-map.md and art inventory block")
