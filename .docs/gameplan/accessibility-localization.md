# Accessibility and Localization — Springboard Challenge: The Little Thing That Could

Owner of the measurable accessibility and localization rules. Colour tokens and typography live in `screens-and-ui.md` sections 5-6; animation/audio alternatives live in `animation-audio.md`; reward/flash rules live in `reward-map.md`; ethics ownership lives in `references/ethics.md`. Target: **WCAG 2.2 AA** for UI where applicable plus Windows desktop accessibility expectations. Every rule below has a measurable acceptance criterion and a test ID; runtime checks are `HOLD — verification pending` until the Unity build exists.

## 1. Accessibility requirements

| Area | Requirement | Measurement / acceptance | Test |
|---|---|---|---|
| Colour and contrast | Normal text ≥ **4.5:1**; large text (≥24 px or ≥19 px bold at 1080p) and essential UI/icons/borders ≥ **3:1**; colour is never the only signal | Contrast audit over every token pair in §1.1; colourblind simulation pass; every state includes icon, shape, pattern, label or text | `TC-A11Y-001` |
| Colourblind modes | Built-in `AST-UI-038` pattern overlays plus shape/icon labels for every colour-coded gameplay element: five surfaces, three relay channels, three port states, siphon lock, gateway/normal state | Protanopia, deuteranopia, tritanopia simulation: every surface/channel/state remains distinguishable without hue; pattern opacity 55%, cream on deep outline, never colour-fill only | `TC-GP-022`, `TC-A11Y-001` |
| Sound-off play | Whole game (16 levels, tutorials, story, Journal, finale, Settings) completable with all audio muted | Complete full level set muted; every critical cue has a visible/text/icon substitute in `animation-audio.md`; story text is the caption; no solution depends on sound | `TC-A11Y-003` |
| Reduced motion | Settings toggle removes screen shake, zoom/push, hit-stop, slow motion, parallax drift, ambient particles, card rise/lift, button translation/bounce, confetti, bloom sweeps and 3D twirls | Compare every `ANM-*` row with mode ON; all use instant swap or 100 ms cross-fade with outline/icon/text/sound; no disallowed motion; all levels completable | `TC-A11Y-004`, `TC-ANM-001`, `TC-ANM-002`, `TC-ANM-003` |
| Text size | Settings options **100% / 125% / 150%**; all body/UI text scales to at least 150% without clipping, overlap or losing actions | Layout test at each scale on all 17 screens and 6 resolutions; buttons/cards grow or scroll; no hidden control; captions stay inside frames | `TC-A11Y-005`, `TC-UI-006` |
| Screen reader and semantics | Every interactive element has accessible name, role and state; HUD state changes are announced; modal focus is trapped and restored | Windows Narrator pass over Menu, Map, Level Intro, Gameplay HUD, Hint, Pause, Recoil, Solved, Story, Restore, Journal, Settings, Credits, Dreamkeeper, Save Recovery | `TC-A11Y-005` |
| Keyboard and navigation | Full flow and gameplay by keyboard only (and gamepad parity); visible focus; logical focus order; no focus trap except intentional modal trap with Esc/Back exit | Keyboard-only run: splash → menu → map → LVL-01-01..01-03 → pause/hint/settings/Journal → quit; focus ring always visible; Esc/Back closes top overlay first | `TC-A11Y-002`, `TC-INP-002` |
| Pointer / target size | Minimum **48×48 px** clickable target at 1920x1080 (scaled proportionally at other resolutions); primary actions never closer than 16 px; hover/focus states | Measure every interactive bound; no adjacent targets smaller than 48 px; no hover-only action hides an equivalent keyboard/click path | `TC-UI-006`, `TC-A11Y-002` |
| One-hand/mobile reach | **N/A — Windows PC only** (no touch/mobile target at launch); phone one-hand reachability is not applicable | Recorded as N/A; if a mobile port is ever considered, new layout/test rows are required | N/A |
| Haptics toggle | Independent On/Off toggle in Settings, **default OFF**; haptics never the only feedback | Toggle ON triggers mapped `HAP-001..003`; OFF disables all rumble immediately and after restart; every haptic moment has visual + audio feedback | `TC-A11Y-007` |
| High contrast | Optional High Contrast toggle adds `AST-UI-039` 6 px white/deep-teal outlines and stronger panel borders without changing object silhouettes | Visual check in low-light/bright-light; all essential objects/UI separate; no clipping or colour-only reliance | `TC-A11Y-001`, `TC-UI-005` |
| Photosensitivity | **No more than 3 luminance flashes per second**; no full-screen white flash; at most 2 luminance pulses per event, element-local; no strobing | Frame-by-frame 60 FPS capture of Solved, restoration, finale, relay pulse, membrane sequence; luminance meter; flash count ≤3/s; no white full-screen frames | `TC-A11Y-006` |
| Captions and text alternatives | Story lines are captions; every critical audio cue has a visual/text substitute; no meaning carried only by sound; no spoken voice | Review every SFX row's sound-off column; story text identical with sound off; Siphon shows "Siphoned"; port counts and Spark stats are text | `TC-A11Y-003`, `TC-AUD-001` |
| Accessible tutorial | Tutorial follows `mechanics.md` section 6; every prompt has glyph + text + reduced-motion/sound-off variant; skip/replay always available | Run tutorial in standard, sound-off and reduced-motion modes; wrong input gives gentle nudge; Skip works; replay from Settings works without erasing progress | `TC-GP-017`, `TC-PT-001` |
| Pause and exit | Pause/leave safely from every screen without losing major progress; focus loss auto-pauses; quit confirms when an attempt would be discarded | Navigate every screen with Back/Esc/gamepad B and home/quit paths; focus loss pauses/mutes; saved progress preserved after quit | `TC-UI-001`, `TC-UI-002`, `TC-PLAT-003` |
| Motion comfort / aim assistance | Extended Arc Preview option through the first elastic bounce; fine aim modifier 0.5°; no camera shake outside soft 3 px nudge disabled by Reduced Motion | Both aim devices match at same angle; extended preview changes no physics and no Sparks; reduced motion removes nudge | `TC-INP-001`, `TC-INP-005`, `TC-A11Y-004` |

### 1.1 Colour and contrast audit

Measured with WCAG relative luminance (see `screens-and-ui.md` section 5 for all tokens):

| Pair | Ratio | Requirement | Result |
|---|---|---|---|
| `COL-TEXT-PRIMARY` `#1E3330` on `COL-SURFACE` `#F7E8CB` | 11.05:1 | ≥4.5 normal text | PASS |
| `COL-TEXT-SECONDARY` `#4B5B55` on `COL-SURFACE` `#F7E8CB` | 5.93:1 | ≥4.5 normal text | PASS |
| `COL-TEXT-ON-DARK` `#FFF3DF` on `COL-BG-DEEP` `#163A3B` | 11.24:1 | ≥4.5 normal text | PASS |
| `COL-TEXT-ON-DARK` `#FFF3DF` on `COL-BG-MID` `#245557` | 7.62:1 | ≥4.5 normal text | PASS |
| Ink `#1E3330` on primary default `#FF8C6E` | 5.87:1 | ≥4.5 button text | PASS |
| Ink on primary hover `#FFA084` | 6.75:1 | ≥4.5 | PASS |
| Ink on primary pressed `#F07A5C` | 4.86:1 | ≥4.5 | PASS |
| Cream `#FFF3DF` on secondary `#2A7168` | 5.23:1 | ≥4.5 | PASS |
| Cream on secondary hover `#2D786E` | 4.76:1 | ≥4.5 | PASS |
| Cream on secondary pressed `#1F5A53` | 7.23:1 | ≥4.5 | PASS |
| Ink `#1E3330` on accent `#F2A93B` | 6.69:1 | ≥4.5 | PASS |
| Cream `#FFF3DF` on error `#B8433A` | 4.90:1 | ≥4.5 | PASS |
| Ink on disabled `#D7CFC0` | 8.64:1 | ≥4.5 (disabled text remains readable; lock notch also shows state) | PASS |
| Cream on success `#1F7A56` | 4.81:1 | ≥4.5 | PASS |
| Ink on warning `#D9822B` | 4.57:1 | ≥4.5 | PASS |
| `COL-FOCUS-OUTER` `#0E3B3D` on `#F7E8CB` | 10.14:1 | ≥3 non-text focus indicator on light surfaces | PASS |
| `COL-FOCUS-INNER` `#FFD166` on `#163A3B` | 8.55:1 | ≥3 non-text focus indicator on dark surfaces | PASS |
| Ink on selected gold `#FFD166` | 9.27:1 | ≥4.5 | PASS |
| Ink on `COL-SURFACE-ALT` `#EAD6AF` | 9.38:1 | ≥4.5 | PASS |

- **Double focus ring rule:** every focus ring uses both a 3 px `#0E3B3D` outer keyline and a 3 px `#FFD166` inner ring (asset `AST-016`; `AST-UI-016`). Because at least one ring is ≥3:1 against every light or dark surface, focus is always visible without colour alone.
- **Essential non-text contrast:** raw coral `#F26B4E` on cream is only 2.48:1, so coral is never used as the sole small icon/border on cream; essential icons/borders use ink, deep teal, `COL-ERROR` (4.45:1 on cream) or carry a dark outline + shape. All gameplay objects have 4 px `#1E3330` outlines and pattern backups.
- **Colourblind simulation:** protanopia/deuteranopia reduce red-green separation, so Relay A vs B vs C rely on triangle vs star vs circle **and** labels; moss vs amber vs gel vs membrane rely on chevron, honeycomb, ripple and launch-chevron patterns plus distinct silhouettes; no channel/state is hue-only.

## 2. Settings and accessibility profiles

`SCR-SETTINGS-01` exposes, live-applied and persisted in `save_v1.json`:

- **Audio:** Master, Music, SFX sliders (0-100, defaults 80/70/80); independent sliders; sound-off = any slider at 0 or OS mute; game remains fully playable.
- **Display:** Fullscreen, Resolution preset, VSync; all layouts reflow without losing actions.
- **Controls:** Aim sensitivity 0.5-2.0 (default 1.0; mouse aim direct pointer, keyboard/gamepad multiplied); control reference glyphs; no remapping UI at launch (`N/A — fixed keyboard/gamepad map documented in mechanics.md section 2; future remapping would need its own test row`).
- **Accessibility:** Text scale 100/125/150; Reduced Motion (default OFF); Extended Arc Preview (default OFF; accessible to all, no Spark effect); High Contrast (default OFF); Colourblind Patterns (default ON); Haptics (default OFF); captions always ON for story.
- **Progress:** Replay Tutorial; Reset Save (two-step confirm); Credits; read-only language note "English (launch)" and local-only privacy notice.

Settings are not gameplay difficulty options; no difficulty selector exists (one fair handcrafted curve with free hints/assists). Settings changes never reset progress, except Reset Save which requires explicit confirmation and touches no other data.

## 3. Sound-off path (by category)

| Category | Visual/text substitute with sound off | Test evidence |
|---|---|---|
| Charge/launch | Pogo squash/stretch, charge meter + numeric CU/pips, full-charge gold frame pulse, launch streak, trajectory preview | `TC-A11Y-003`, `TC-UI-003` |
| Surfaces | Distinct pattern, squash/poof/ripple animation, impact puff VFX, readable surface name in tutorial/legend | `TC-GP-022`, `TC-A11Y-003` |
| Energy Port | Segmented ring fills, numeric `x/y CU` text on inspect/prompt, check-medallion at full, linked target pulse | `TC-UI-003`, `TC-A11Y-003` |
| Relay Channel | Shape + colour badge (triangle/star/circle), pulse ring, link lines to receivers, spent check notch | `TC-GP-009/010`, `TC-GP-022` |
| Siphon Root | Lock icon + "Siphoned" text beside charge meter, wisps, root relaxes on off | `TC-GP-012`, `TC-UI-003` |
| Cradle/Dream Launch | Cradle check-seal, golden arc line, arrival bloom overlay, caption | `TC-GP-011/013` |
| Recoil/Solved | Recoil cushion icon + Retry focus + reason text; Solved card stats/Spark badges + "Progress saved" | `TC-GP-016`, `TC-A11Y-003` |
| Story | Two-line captions are the story; portraits/speaker names visible; no voice-only content | `TC-GP-019`, `TC-A11Y-003` |
| Save recovery | Plain-language modal + preserved-data text + safe focus; no audio-only code | `TC-SAVE-001`, `TC-A11Y-003` |

**Sound-off acceptance:** a full playthrough from New Journey through `LVL-04-04` and `STB-024` is completable with every audio output muted; no puzzle action requires audio; all critical cues have visual/text/icon substitutes.

## 4. Reduced-motion path

When Reduced Motion is ON, the following are removed/replaced across every row of `animation-audio.md`:

| Removed / simplified | Replacement |
|---|---|
| Screen shake `ANM-VFX-025-camera-shake-soft`, slow motion `ANM-VFX-023-slowmo-payoff`, hit-stop `ANM-VFX-024-hitstop-soft` | Disabled; state change shown by static outline/colour card/text; time remains 1.0× |
| Camera aim inset `ANM-CAM-001-aim-focus`, intro push `ANM-CAM-002`, parallax drift `ANM-CAM-003` | Static full frame; aim preview/reticle still updates; pause/resume exact |
| All 16 ambient loops `ANM-AMB-*` | Base plates static; overlays hidden; no motion |
| Button hover lift/press travel/release overshoot, focus ring pulse, card/panel/toast rise, menu emblem float, map marker hop/path draw, credits auto-scroll | Instant state swap or 100 ms cross-fade; focus ring static; manual scroll only; `ANM-UI-023` static |

**Motion-safe replacement:** instant state swap or ≤100 ms cross-fade, preserving outline/icon/text/sound; gameplay state is never hidden. **Acceptance:** every `ANM-*` row has a reduced-motion alternative; no row lacks one; `TC-A11Y-004` completes levels with Reduced Motion ON.

## 5. Photosensitivity and captions

- No full-screen white flash in any effect; reward bursts are element-local (medallion, port, landmark, object) and use at most two luminance pulses; all step 5/6 events last 900-3600 ms and never overlap; max 3 flashes/s enforced by design and checked frame-by-frame at 60 FPS (`TC-A11Y-006`).
- Captions: story beats are always captioned text (`STB-*`); no audio-only dialogue; cutscenes have skip; tutorial prompts are text + glyph; critical gameplay cues (Siphon, port, relay, Spark) always show text/icon; no lyric/voice track exists.
- Subtitles/captions cannot be turned off for story meaning (they are the dialogue); all other UI text uses TMP with high contrast/readable size.

## 6. Localization

- **Launch language set:** **English (en)** only at launch (`ASM-004`); why: small-team Standard scope; no other language named by the user. Architecture is key-based and ready for later languages; the Settings → Progress tab shows the read-only note "Language: English (launch)".
- **String keys:** every visible string uses a unique key: `ui.*` for UI/HUD/buttons/tooltips, `level.<id>.title/goal/teaching`, `tutorial.<level>.<step>`, `hint.<level>.<tier>`, `story.stb_<nnn>.l1/l2`, `char.<id>.name` and `char.<id>.journal`, `restoration.<id>.caption/body`, `journal.*`, `settings.*`, `credits.*`, `licence.*`. Story text lives at most as data in `tools/spec_world.py` and generated JSON/Markdown, never baked into images.
- **Fonts:** `AST-FONT-001` Fredoka (display) and `AST-FONT-002` Nunito Sans (body), SIL OFL 1.1 (licence proof pending `OQ-007`), Latin Extended coverage for English plus punctuation/arrows; fallback Segoe UI/Arial declared in TMP; no missing-glyph boxes; no text baked in art except `AST-LOGO-001` wordmark and allowed keycap glyphs in `AST-UI-017`.
- **Expansion rule:** allow **30-40%** text expansion for body and button text; layouts tested with a fake-long German-style locale at ~140% expansion (`TC-LOC-001`) at 100% and 150% text. Buttons wrap to 2 lines and grow vertically; panels/cards scroll rather than clip; HUD objective text wraps/truncates with accessible full label.
- **RTL:** `N/A — no RTL language in the English-only launch`; text containers and icon order are direction-agnostic so a future RTL language can mirror Canvas and swap directional arrows without layout rewrite.
- **Formatting:** integers and counts via keyed formats (`{count} launches`, `{n}/{max} CU`, `Sparks {n}/48`); no currency, date or time-of-day display in gameplay; dates only in credits/save debug (local-neutral ISO), no locale-sensitive number separators in physics/HUD values.
- **Workflow:** extract keys from a single CSV/TMP table → lint for missing/duplicate keys → pseudo-localization (140% expansion and accented glyphs) → in-context QA on all 17 screens at 6 resolutions → store metadata localization if future languages are added. No translation service is integrated at launch.
- **Content check:** English copy reviewed for age-appropriate, warm, non-shaming tone (`TC-NAR-002`); any future language requires the same tone and age check before release.

## 7. Acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and a corresponding test in `test-notes.md`.
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-003/004`).
- [x] Colourblind variants, high-contrast option and photosensitivity review are specified and tested (`TC-GP-022`, `TC-A11Y-001/006`).
- [x] Keyboard-only full flow and screen-reader labels/state announcements are specified (`TC-A11Y-002/005`).
- [x] Launch language (English), fonts, expansion rule, RTL plan (N/A) and string-key workflow are specified.
- [x] No story/UI text is baked into images except the logo wordmark and keycap glyphs.
- [x] Settings contain independent sound, music, haptics and reduced-motion toggles, plus text scale, high contrast, colourblind patterns and extended preview.
- [x] Target sizes (48×48 px), focus order and one-hand N/A (Windows PC only) are recorded and validated by tests/measurements.
- [x] **Compliance note:** accessibility and localization design is complete at design level. Narrator, layout, contrast, photosensitivity and font licence verification remain `HOLD — verification pending` until the Unity build and playtest exist.
