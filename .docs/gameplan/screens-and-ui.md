# Screens and UI — Springboard Challenge: The Little Thing That Could

Owner of screen map, navigation, popups, UI design tokens, component states, layout matrix, icon inventory and Unity scene/prefab plan. Visual depth and the 2.5D look system are owned by `art-assets.md` section 3; motion and sound specs by `animation-audio.md`; measurable accessibility/localization rules by `accessibility-localization.md`. No telemetry or analytics events exist (`REQ-024`); every Analytics row is `N/A — no telemetry`.

## 1. Screen map and flow

### Screen inventory (17 screens and overlays)

| Screen ID | Name | Type | Entry path | Purpose |
|---|---|---|---|---|
| `SCR-SPLASH-01` | Splash / Boot | Screen | App launch | Brand, short stinger, load check; skippable after 0.6 s. |
| `SCR-MENU-01` | Main Menu | Screen | Splash completes; return from Map/Credits/Settings | Continue/New Journey, Dream Map, Settings, Quit. |
| `SCR-MAP-01` | Dream Map | Screen | Continue/New Journey; Back from Level Intro/Journal/Solved | Choose chapter/level, inspect Sparks/unlocks, open Journal. |
| `SCR-LEVEL-INTRO-01` | Level Intro card | Modal card | Select level node on Dream Map | Preview exact goal, par, kits, controls and upcoming Dream Launch/restoration. |
| `SCR-GAME-01` | Gameplay HUD | Screen | Begin from Level Intro; Retry from Recoil | Play a level, read HUD, aim, charge, transfer, place, open Pause/Hint. |
| `SCR-TUTORIAL-01` | Tutorial overlay | Non-blocking overlay | First entry to tutorial levels when tutorial flags incomplete | Teach one idea with glyph, hand/arrow and Skip. |
| `SCR-PAUSE-01` | Pause overlay | Modal | Esc/Start/HUD Pause or focus loss | Resume, Reset, Hint, Settings, Journal, Quit with confirmation. |
| `SCR-HINT-01` | Hint panel | Modal panel | HUD Hint / H key / D-pad Up | Show free three-tier hint from canonical data; never auto-apply. |
| `SCR-RECOIL-01` | Recoil card | Modal card | Out-of-bounds, stuck, manual Reset, unrecoverable parcel | Calm recovery: Retry primary, free Hint, Map; keeps all saved progress. |
| `SCR-SOLVED-01` | Solved / Spark card | Modal result | Goal conditions complete and saved | Exact Sparks, stats, progress saved, Continue/Replay/Map. |
| `SCR-STORY-01` | Story beat overlay | Modal cine-overlay | Level closes or entry triggers a beat | Two-line skippable dialogue with portraits. |
| `SCR-RESTORE-01` | Restoration overlay | Modal cine-overlay | Mapped level closes after story beat | Visible world restoration and caption over 1.8-3.6 s; skippable. |
| `SCR-JOURNAL-01` | Dream Journal | Screen | Map Journal button; Solved card Journal; Pause | Characters (5 pages), Story replay (24 beats), Restorations (8 stamps), Dreamkeeper shortcut. |
| `SCR-SETTINGS-01` | Settings | Screen | Main Menu; Pause | Audio, Display, Controls, Accessibility, Progress; live apply. |
| `SCR-CREDITS-01` | Credits | Screen | Settings → Credits; post-ending prompt | Credits and licence list with Back. |
| `SCR-SAVE-RECOVERY-01` | Save Recovery / friendly error | Modal | Save corrupt/backup used/write failed/future version | Plain-language recovery: Retry Save, Use Backup, Start Fresh (confirm); no raw codes. |
| `SCR-DREAMKEEPER-01` | Dreamkeeper | Screen / panel | Journal badge area (locked or earned) | Truthful 48-Spark meta summary and restored-world keepsake; no new content gate. |

### Conditional / N/A screens

| Common screen | Status | Reason |
|---|---|---|
| Shop / Store | N/A — no purchase system | Premium one-time purchase; no IAP, cosmetics, boosters or currency (`DEC-011`). |
| Daily Reward / Daily Puzzle | N/A — no daily loop | Finite story adventure; no timers or daily obligations (`DEC-016`). |
| Language selector | N/A — English only at launch | Key-based string tables are ready for later languages; Settings → Progress displays "Language: English (launch)" as read-only text (`ASM-004`). |
| Privacy / Consent / Consent Management | N/A — no data collection | No ads, analytics, accounts or personal data; a plain-language local-only privacy notice is readable in Settings/Release docs (`REQ-024`). |
| Rate prompt | N/A — no store-rating prompt | Not requested; no prompt will be added without a DEC and platform check. |
| Ad offer / Rewarded ad | N/A — no ads | Monetization module NOT APPLICABLE (`DEC-011`). |
| Purchase / Restore | N/A — no IAP | No purchases or restores exist; no parent gate is needed. |
| Notification Settings | N/A — no notifications | No notification permission, scheduling or deep links exist. |
| Ending Choice | N/A — single warm ending | `STB-024` closes the one ending; no choice screen or ranked ending exists. |
| Online / Offline error | Replaced by `SCR-SAVE-RECOVERY-01` | Single-player offline product; only local save errors exist, shown in friendly plain language. |

### Navigation flow

```mermaid
flowchart TD
  SPLASH["SCR-SPLASH-01"] --> MENU["SCR-MENU-01"]
  MENU -->|Continue / New Journey| MAP["SCR-MAP-01"]
  MENU -->|New Journey, no save| INTRO0["SCR-LEVEL-INTRO-01 (LVL-01-01)"]
  MENU -->|Settings| SET["SCR-SETTINGS-01"]
  SET -->|Credits| CRED["SCR-CREDITS-01"]
  CRED --> SET
  MAP -->|Select level| INTRO["SCR-LEVEL-INTRO-01"]
  MAP -->|Journal| JRN["SCR-JOURNAL-01"]
  JRN -->|Dreamkeeper badge| DK["SCR-DREAMKEEPER-01"]
  INTRO -->|Begin| GAME["SCR-GAME-01"]
  GAME <-->|Tutorial prompts| TUT["SCR-TUTORIAL-01"]
  GAME <-->|Pause / focus loss| PAUSE["SCR-PAUSE-01"]
  GAME <-->|Hint| HINT["SCR-HINT-01"]
  PAUSE <-->|Hint| HINT
  PAUSE <-->|Settings| SET
  PAUSE -->|Journal| JRN
  GAME -->|Out of bounds / stuck / Reset| RECOIL["SCR-RECOIL-01"]
  RECOIL -->|Retry| GAME
  RECOIL -->|Hint| HINT
  RECOIL -->|Map| MAP
  GAME -->|Goal complete| SOLVED["SCR-SOLVED-01"]
  SOLVED -->|Continue: story beat| STORY["SCR-STORY-01"]
  STORY -->|Restoration follows| RESTORE["SCR-RESTORE-01"]
  RESTORE -->|Continue| MAP
  SOLVED -->|Continue: no story| MAP
  SOLVED -->|Replay| GAME
  SOLVED -->|Map| MAP
  SOLVED -->|Journal| JRN
  GAME <-->|Entry/exit beats| STORY
  STORY -->|Linked restoration| RESTORE
  RESTORE -->|Continue| MAP
  SET -->|Back| MENU
  SET -->|Reset save / write error| RECOVERY["SCR-SAVE-RECOVERY-01"]
  GAME -.->|Save failure| RECOVERY
  SOLVED -.->|Save failure| RECOVERY
  MAP -.->|Load failure| RECOVERY
```

**Navigation rules:** Back/Esc/B closes the top overlay first, then returns to the parent screen. In gameplay, Back opens Pause and never instantly discards progress. Confirmation is required before discarding an active attempt, resetting the save, or quitting with unresolved data. Deep links do not exist. No purchase, consent or ad path exists; no parent gate is needed. 300 ms debounce applies to every navigation/confirm button; double-click/press fires once.

## 2. Screen specifications

### `SCR-SPLASH-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-SPLASH-01` |
| Purpose | Brand the game, play one short stinger and verify local boot/save availability before the menu. |
| Requirement IDs | `REQ-019`, `REQ-020`, `REQ-021`, `REQ-025` |
| Preconditions | App launched; no modal save recovery pending. |
| Layout | Full-bleed `AST-SPLASH-001`; logo `AST-LOGO-001` centred upper-middle at 640x210 logical; loading spinner `AST-UI-015` centred below; caption at bottom-centre 48 px from bottom; Skip hint appears after 0.6 s at bottom-right. |
| Elements | `AST-SPLASH-001`, `AST-LOGO-001`, `AST-UI-015`, text key `ui.splash.loading` ("Waking the springs…"), `ui.splash.skip` ("Press any key to skip"). |
| States | Loading (spinner on, Skip hidden for 0.6 s); ready (auto-advance); skip requested (fade to menu); save-recovery-needed (open menu then recovery modal, never block boot silently). |
| Actions | Any key/click after 0.6 s skips to `SCR-MENU-01`; no other action. Navigation debounce 300 ms. |
| Animations in / out | In: `ANM-UI-001-screen-fade-in`, `ANM-UI-022-loading-spinner-loop`; out: `ANM-UI-002-screen-fade-out` (skippable, instant in reduced motion). |
| Sounds | `MUS-012` First Bounce sting; `SFX-UI-009` fade; no voiced audio. |
| Back behaviour | Back does nothing on splash; after 0.6 s any key advances. |
| Edge cases | Slow disk keeps spinner until boot check finishes (no fake timeout); missing/corrupt save routes to Menu with `SCR-SAVE-RECOVERY-01`; window focus loss pauses spinner readability without crash; no network call. |
| Accessibility | Reduced motion: static emblem + three-dot spinner, instant cut to menu; sound-off: all loading text visible; 150% text caption stays inside safe area; no flashing; focus not needed until menu. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-MENU-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-MENU-01` |
| Purpose | Continue the journey or start new, reach the Dream Map, Settings or Quit. |
| Requirement IDs | `REQ-019`, `REQ-020`, `REQ-021`, `REQ-035`, `REQ-023` |
| Preconditions | Splash complete or return to menu. |
| Layout | Background `AST-SPLASH-001` with soft teal vignette; logo `AST-LOGO-001` top-left 96 px margin; menu emblem `AST-CHAR-001` with `ANM-UI-028-title-float` right-centre; 4 primary buttons in a vertical column lower-left (width 520 px, height 88 px, 24 px gap): Continue/New Journey, Dream Map, Settings, Quit; footer version/credits line bottom-right. |
| Elements | `AST-UI-001` primary button (Continue/New Journey), `AST-UI-002` secondary buttons (Dream Map, Settings, Quit), `AST-LOGO-001`, `AST-CHAR-001`, `AST-UI-016` focus ring, text keys `ui.menu.continue/new_journey/map/settings/quit/version`. |
| States | New save: primary label "New Journey"; saved: "Continue — Chapter X · Level Y"; Dream Map disabled on new save with lock notch and tooltip "Complete or start a level first" (or leads to Level Intro for L01 when New Journey chosen); double-click debounced. |
| Actions | Continue/New Journey → `SCR-MAP-01` or `SCR-LEVEL-INTRO-01` (never overwrites existing save without confirm); Dream Map → `SCR-MAP-01`; Settings → `SCR-SETTINGS-01`; Quit → generic Quit Confirm → desktop; Credits available from Settings. |
| Animations in / out | `ANM-UI-001-screen-fade-in`, `ANM-UI-030-menu-button-stagger`, `ANM-UI-028-title-float` loop, button state anims; out `ANM-UI-002-screen-fade-out`; reduced motion static emblem and instant buttons. |
| Sounds | `MUS-001` Little Things Rise; `SFX-UI-001` confirm, `SFX-UI-002` back, `SFX-UI-010` locked, `SFX-UI-009` fade. |
| Back behaviour | Esc/B opens Quit confirmation ("Leave Bounceria? Progress is saved automatically."); Stay is default focus. |
| Edge cases | Rapid double-click fires once; no save disables Continue→"New Journey" and Map until start; long localized text wraps in button without clipping; focus loss does not alter menu; save file missing shows recovery after entering map. |
| Accessibility | Initial focus on Continue/New Journey; logical Tab/D-pad order top→bottom; 48 px minimum targets; focus ring deep-teal+gold; sound-off unaffected; 150% text expands buttons; reduced motion no float/stagger. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-MAP-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-MAP-01` |
| Purpose | Choose the next level or revisit completed levels; show truthful progress, unlocks and restored world state. |
| Requirement IDs | `REQ-015`, `REQ-019`, `REQ-020`, `REQ-021`, `REQ-036` |
| Preconditions | At least a save slot (new or existing); 4 chapters in `CHAP-01..CHAP-04`. |
| Layout | Top bar: Back icon, chapter tabs `CHAP-01..CHAP-04` (tab row), Journal button right, Spark total `x/48`; main scenic area uses `AST-MAP-000..004` backdrop swapped by selected chapter; 4 level medallions `AST-UI-009` arranged along the gold path with title labels and 3-Spark badges; bottom strip shows selected level summary (title, 3 Sparks, best launches, next unlock note) and "Open Level" primary button + Journal shortcut. |
| Elements | `AST-MAP-000..004`, `AST-UI-004` tabs, `AST-UI-009` level nodes, `AST-UI-021` Spark badges, `AST-UI-010` chapter banner, `AST-UI-001/002` buttons, `AST-UI-037` back icon, `AST-UI-016` focus ring, text keys `ui.map.*`, `level.*.title`. |
| States | Locked chapter/level (lock notch + condition tooltip); available (open launch-arc icon, gold ring); current (beacon ring); completed 1/2/3 Sparks (badges + check); selected (raised card); restored backdrop after chapter final restoration; all-complete state offers Journal/Dreamkeeper. |
| Actions | Select chapter tab; focus/select node (mouse/arrow/D-pad); Open Level → `SCR-LEVEL-INTRO-01`; Back → `SCR-MENU-01`; Journal → `SCR-JOURNAL-01`; locked node shows condition tooltip and plays `SFX-UI-010` (no purchase prompt). |
| Animations in / out | `ANM-UI-001-screen-fade-in`, `ANM-UI-018-map-path-draw`, `ANM-UI-019-map-node-unlock`, `ANM-UI-020-chapter-banner-unfurl`, `ANM-UI-035-map-avatar-move`, `ANM-UI-036-new-chapter-reveal`, `ANM-AMB-*` map ambience paused appropriately; reduced motion static path/nodes. |
| Sounds | `MUS-002` Threads of Tomorrow; `SFX-UI-004` card/node, `SFX-UI-008` tab, `SFX-UI-010` locked, `SFX-UI-002` back. |
| Back behaviour | Esc/B returns to `SCR-MENU-01`; if a tooltip is open, closes tooltip first. |
| Edge cases | First launch: only `LVL-01-01` available, other chapters locked with condition "Complete Chapter 1"; level replay does not relock later levels; completed worse replay never lowers best Sparks; long text at 150% wraps in bottom strip; rapid node clicks debounce 300 ms; restored backdrop loads after RST-001/004/006/008. |
| Accessibility | Node focus order left-to-right within chapter, then tabs/Journal/Back; each node label announces level title, completion, Sparks x/3 and state; locked state has icon and text; no colour-only; reduced motion instant; sound-off no loss. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-LEVEL-INTRO-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-LEVEL-INTRO-01` |
| Purpose | Preview the exact goal and constraints before entering the room, so the player can plan without surprises. |
| Requirement IDs | `REQ-017`, `REQ-019`, `REQ-020`, `REQ-021` |
| Preconditions | Level selected on Dream Map and unlocked. |
| Layout | Centred modal card 1180x820 px on dimmed map/room backdrop; chapter banner top; level title; left column: goal text (from `goalText`), par launches, setter kits, Spark criteria, "This level introduces" line; right column: preview still or level landmark art, controls glyph row for active device, tags for Dream Launch/restoration if any; bottom actions: Begin (primary), Back, Journal. |
| Elements | `AST-UI-007-modal`, `AST-UI-010` banner, `AST-UI-017` glyph sheet, `AST-UI-021` Spark badges, `AST-UI-022` kit icon, `AST-UI-001/002`, `AST-UI-037`, text keys `level.<id>.title`, `level.<id>.goal`, `ui.intro.*`. |
| States | First visit (Begin + Back); replay (shows best Sparks + "Replay"); story/restoration preview tag when mapped; loading (spinner while addressables load, Begin disabled until ready). |
| Actions | Begin → `SCR-GAME-01`; Back → `SCR-MAP-01`; Journal → `SCR-JOURNAL-01`; display-only previews; 300 ms debounce. |
| Animations in / out | `ANM-UI-007-card-open`, `ANM-CAM-002-level-intro-push`, `ANM-UI-008-card-close`; reduced motion instant card and static art. |
| Sounds | `MUS-003..006` chapter cue fades in softly under 600 ms; `SFX-UI-004` card open, `SFX-UI-001` Begin, `SFX-UI-002` Back. |
| Back behaviour | Esc/B returns to `SCR-MAP-01`; returning restores selected node focus. |
| Edge cases | No Dream Launch/restoration -> tag omitted, not placeholder; long goal text wraps inside card at 150%; level asset load failure shows friendly Save/Content Recovery message (no raw code); repeated Begin presses debounced. |
| Accessibility | Full goal text read before Begin; no text baked in art; all glyphs reflect active input; focus starts on Begin; 48 px; sound-off fine; reduced motion no camera push. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-GAME-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-GAME-01` |
| Purpose | The playfield and HUD for aiming, charging, launching, transferring, placing, reading world state and opening overlays. |
| Requirement IDs | `REQ-001..REQ-014`, `REQ-019..REQ-022`, `REQ-025`, `REQ-026` |
| Preconditions | Level data loaded and validated; tutorial flags decide `SCR-TUTORIAL-01` visibility. |
| Layout | Full-screen playfield 1920x1080 logical: four environment plates (`AST-BG-C*-FAR/MID/NEAR/FG`), gameplay layer centred on 22.0x12.4 m room at PPU 100; HUD safe margin 48 px: top-left level title + objective strip `AST-UI-024` (max width 640), top-right Pause (`AST-UI-035`), Hint (`AST-UI-036`), Reset icon; bottom-left charge meter frame `AST-UI-018` 384x160 with fill `AST-UI-019`, 10 stored pips `AST-UI-020`, kit icons `AST-UI-022`; aim reticle `AST-UI-025` and preview dots `AST-UI-026` in world; contextual prompt pill above Pogo/port/socket (`E Transfer`, `F Place/Retrieve`) when applicable; world-space port rings `AST-UI-023`, relay symbols, cradle check seals and link-line pulses. |
| Elements | All `AST-GP-*` level objects via level data; `AST-CHAR-001` Pogo; `AST-UI-018..027`, `AST-UI-034..037`; `AST-UI-038` pattern overlays; `AST-UI-039` high-contrast overlay; `AST-UI-040` cursor; glyphs for active device. |
| States | `READY` (aim, prompts), `CHARGING` (meter/pips fill, squash), Siphon lock ("Siphoned" text + lock icon), `FLIGHT` (streak/trail, no charge input), Transfer latch/prompt disabled, Socket empty/filled, Port empty/partial/full, Relay armed/spent, Gate closed/open, Bridge retracted/extended, Membrane dormant/active, Cradle empty/locked, Dream Launch scripted, `PAUSED` (overlay), `RECOIL`/`SOLVED` (cards over dimmed playfield). |
| Actions | All `CTRL-01..10`: aim, hold/release Compress, Cancel, Transfer, Place/Retrieve, fine aim, Hint, Reset hold, Pause, UI navigation. Port/Socket/Hint/Pause/Reset HUD buttons clickable; no purchase/ad/shop button exists. |
| Animations in / out | In: `ANM-UI-001-screen-fade-in`, `ANM-CAM-001-aim-focus`, `ANM-AMB-*` loops, `ANM-CAM-003-parallax-drift`; Out: `ANM-UI-002-screen-fade-out`/overlay anims; world object animations per `animation-audio.md` section 2.7; no animation blocks gameplay >120 ms. |
| Sounds | Chapter cue `MUS-003..006`/`MUS-008`; gameplay `SFX-GP-*`, character `SFX-CHAR-*`, HUD `SFX-UI-*`; music ducks on overlays; sound-off substitutes in every row. |
| Back behaviour | Esc/Start opens `SCR-PAUSE-01`; Back never discards the attempt without confirmation. Focus loss auto-pauses and mutes. |
| Edge cases | Rapid input during flight ignored; Reset held 250 ms; transfer/place rejected with reason; auto-Recoil when out of bounds/stuck; required parcel lost -> Recoil offer + objective hint; pause during charge preserves CU; app focus loss; 150% text keeps HUD inside safe margin; 21:9 keeps playfield and HUD within 16:9 safe frame. |
| Accessibility | HUD uses icons + numbers + text; charge meter has numeric CU option (always shown at ≥100% text or high contrast); siphon lock has icon+text; channels have shapes; reduced motion disables parallax/particles/shake/slow-mo; sound-off full substitutes; keyboard/gamepad focus for HUD; cursor changes; no colour-only signal. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-TUTORIAL-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-TUTORIAL-01` |
| Purpose | Teach the current idea with a short non-blocking card while play continues. |
| Requirement IDs | `REQ-013`, `REQ-021`, `REQ-022` |
| Preconditions | Tutorial not complete or Replay Tutorial enabled; current level has matching prompt in `mechanics.md` section 6. |
| Layout | Top-centre card 760x132 px at y=48 px, clear of HUD; left: active-device glyph `AST-UI-017`; middle: one-line prompt text (max 2 lines at 150%); right: small Skip button; below card optional hand/arrow highlight anchored to target object; step dots at card bottom. |
| Elements | `AST-UI-007-toast`, `AST-UI-017` glyphs, `AST-UI-028` hand, `AST-UI-029` arrows, `AST-UI-002` Skip, `AST-UI-015` step dots, text keys `tutorial.<level>.<step>`, `ui.tutorial.skip`. |
| States | Hidden; active step; step complete; skipped; wrong-input nudge (`ANM-TUT-005-wrong-input-nudge`); tutorial complete. |
| Actions | Prompts advance automatically when their task condition is met or via a "Next" click when the step is informational; Skip hides all tutorial visuals and sets `tutorialSkipped`; no purchase/ad path. |
| Animations in / out | `ANM-UI-005-toast-in`, `ANM-TUT-001..006`, `ANM-UI-006-toast-out`; reduced motion static hand/ring + text. |
| Sounds | `SFX-UI-003` hint/prompt pulse, `SFX-UI-014` gentle nudge, `SFX-UI-004` step complete; no voice. |
| Back behaviour | Esc/Start opens Pause (pause first); Skip is a normal focusable button (Tab/D-pad + Enter/A), not Esc. |
| Edge cases | Prompt never blocks input; step condition already satisfied before prompt shows -> mark complete in 0 ms; 150% text grows card downward but keeps input clear; tutorial replay never resets progress; wrong input never punishes. |
| Accessibility | Text + glyph + animation/reduced static; sound-off full; captions always; focus order stays on gameplay unless Skip intentionally focused; high contrast supported. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-PAUSE-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-PAUSE-01` |
| Purpose | Pause safely, resume, reset, get a hint, open settings/Journal or quit with confirmation. |
| Requirement IDs | `REQ-012`, `REQ-014`, `REQ-019`, `REQ-021` |
| Preconditions | In gameplay (READY, CHARGING, FLIGHT) via Esc/Start/HUD or focus loss. |
| Layout | Dimmed playfield to 45% deep teal; centred panel 640x760 px, title "Paused"; current level name + current launches/Resets read-only; vertical buttons: Resume (primary), Reset Attempt, Hint, Settings, Journal, Quit to Map, Quit to Desktop; Esc hint at bottom. |
| Elements | `AST-UI-007-modal`, `AST-UI-001/002/003`, `AST-UI-016`, glyph `AST-UI-017`, icons `AST-UI-035..037`, text keys `ui.pause.*`. |
| States | Attempt unchanged (Quit to Map immediate or light confirm); attempt changed (Quit/Reset shows confirm "Current attempt will restart"); focus-loss pause shows "Paused — window lost focus"; Resume focused. |
| Actions | Resume → previous state; Reset Attempt → confirm → `SCR-RECOIL-01`; Hint → `SCR-HINT-01`; Settings → `SCR-SETTINGS-01`; Journal → `SCR-JOURNAL-01`; Quit → confirm → Map/Desktop; 300 ms debounce. |
| Animations in / out | `ANM-UI-012-pause-in`, `ANM-UI-003-panel-open`, `ANM-UI-004-panel-close`; reduced motion static dim/panel. |
| Sounds | `SFX-UI-012` pause open/close; music ducks −8 dB over 120 ms; `SFX-UI-001/002`. |
| Back behaviour | Esc/B resumes and returns to exact previous gameplay state; never discards by accident. |
| Edge cases | Pause during CHARGING preserves stored CU and charge input state without auto-release; Pause during FLIGHT freezes exact position/velocity; focus loss pauses and mutes; focus gain stays paused until Resume; repeated Esc debounced. |
| Accessibility | Focus trapped in panel, starts Resume; 48 px targets; 150% text scrolls within panel if needed; reduced static; sound-off fine; focus restored to gameplay on Resume. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-HINT-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-HINT-01` |
| Purpose | Offer a free, tiered clue from canonical level data without auto-solving. |
| Requirement IDs | `REQ-014`, `REQ-016`, `REQ-021` |
| Preconditions | In gameplay or Pause; canonicalSolution exists for level. |
| Layout | Right-side panel 620x560 px or centred modal when opened from Pause; header "Hint" + tier pills `AST-UI-027` (1/2/3); body text (Tier 1/2/3 from `HintService`); optional ghost-arc preview drawn in playfield for Tier 3 (2.5 s) or target ring; buttons: Next Tier, Reset (shown when hint recommends reset), Close; hint counter shows "Free · Unlimited". |
| Elements | `AST-UI-007-panel`, `AST-UI-027`, `AST-UI-029`, `AST-UI-036`, `AST-UI-001/002`, text keys `ui.hint.*`, `hint.<level>.<tier>`. |
| States | Tier 1; Tier 2; Tier 3 ghost/transfer highlight; no-hint fallback "This level has no canonical next step from your current state — Reset to line up the route"; reset-recommended; closed. |
| Actions | Next Tier advances 1→2→3 (does not wrap; button disabled at 3); Reset triggers Reset Attempt confirm/RECOIL; Close returns to gameplay/Pause; ghost preview never applies inputs. |
| Animations in / out | `ANM-UI-013-hint-open`, `ANM-UI-034-hint-tier-change`, `ANM-TUT-004-arrow-bounce`, `ANM-UI-004-panel-close`; reduced motion static text/target ring/ghost still. |
| Sounds | `SFX-UI-003` hint open/tier, `SFX-UI-002` close, `SFX-UI-001` reset; no voice. |
| Back behaviour | Esc/B closes panel and restores focus to gameplay/Hint button; if opened from Recoil card, returns to Recoil card. |
| Edge cases | Opened during flight -> panel waits to show until Pogo settles (input not blocked? Pause-like wait? Simpler: Hint during flight opens Pause? We define: pressing Hint in flight queues a toast "Hint ready when Pogo lands" and opens panel only when READY; if player Pauses, Hint opens from Pause). Rapid Next presses debounce 250 ms; hints never consume anything. |
| Accessibility | Readable at 150% text with scroll; tier pills have numeric labels; ghost arc thick/dashed plus text angle/CU; sound-off; reduced motion ghost static. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-RECOIL-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-RECOIL-01` |
| Purpose | Calmly reset the current attempt after Pogo leaves bounds, gets stuck, a required body is lost, or the player chooses Reset. |
| Requirement IDs | `REQ-012`, `REQ-014`, `REQ-019`, `REQ-020`, `REQ-021` |
| Preconditions | Recoil trigger fired in gameplay, or manual Reset confirmed. |
| Layout | Dimmed playfield 45%; centred card 760x600 px: `AST-UI-030` cushion icon top-centre; headline "Off the path — ready to spring again?"; specific reason line (e.g., "The parcel slipped away — Retry brings it home."); stat line "Attempt: X launches · Y Resets"; free Hint offer line appears after 3 Resets once per visit ("Need a nudge? Open a free hint"); buttons: Retry (primary, focused), Free Hint (secondary), Map (tertiary); small text "Progress saved" check icon if prior progress exists. |
| Elements | `AST-UI-007-modal`, `AST-UI-030`, `AST-UI-032` save check, `AST-UI-001/002`, `AST-UI-036`, text keys `ui.recoil.*`. |
| States | Auto-recall reason; stuck reason; lost-body reason; manual reset; assist-offer visible (once per visit); retrying (fade out); map confirmation not needed (attempt already reset). |
| Actions | Retry → rebuild attempt and return to `SCR-GAME-01` READY (debounced 300 ms; playable <1 s); Free Hint → `SCR-HINT-01`; Map → `SCR-MAP-01`; no purchase/ad path. |
| Animations in / out | `ANM-UI-014-recoil-in` cushion swirl, `ANM-UI-003-panel-open`, `ANM-UI-004-panel-close`; reduced motion static cushion/card and Retry focus. |
| Sounds | `SFX-GP-030` gentle inward swirl + cushioned pop; `SFX-UI-003` hint, `SFX-UI-001/002` buttons; never a buzzer or sad trombone. |
| Back behaviour | Esc/B == Retry (primary) because the attempt has already been reset; it never sends the player to a fail screen. |
| Edge cases | Rapid Retry presses fire once; if hint offer already shown this visit, it does not repeat; if Recoil and goal complete on same tick, Recoil card never shows; map quit keeps all saved progress; 150% text scrolls card. |
| Accessibility | Focus starts Retry; 48 px targets; no red flash, no flashing, no colour-only; icon + text; reduced motion static; sound-off full; screen-reader reads reason and primary action. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-SOLVED-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-SOLVED-01` |
| Purpose | Confirm completion, show exact Sparks/stats, save progress and offer the next step or clean stop. |
| Requirement IDs | `REQ-011`, `REQ-018`, `REQ-019`, `REQ-020`, `REQ-021`, `REQ-036` |
| Preconditions | Goal conditions become true; completion beats Recoil; level saved or save pending. |
| Layout | Playfield remains visible softly dimmed 25%; centred card 960x760 px: `AST-UI-010` finale/chapter ribbon; "Level complete — <title>"; 3 Spark badges `AST-UI-021` in a row; stat rows: "Player launches: X (par Y)", "Resets: R", "Auto-recalls: A"; "Progress saved" toast/check `AST-UI-032`; story/restoration preview line if linked ("A story beat and the Waking Bell await"); buttons: Continue (primary; label changes to "See what changed" when a Dream Launch/restoration follows), Replay, Map, Journal; small "Skip animation" hint during first 1.5 s. |
| Elements | `AST-UI-007-panel`/card, `AST-UI-021`, `AST-UI-032`, `AST-UI-010`, `AST-UI-001/002`, `AST-UI-016`, `AST-UI-017`, text keys `ui.solved.*`, `level.*.title`. |
| States | Animating solved sequence; settled; saving (Continue disabled + "Saving…" until write succeeds or fails); save failed -> `SCR-SAVE-RECOVERY-01`; first clear vs replay (Replay instead of Continue? Continue still next; Replay always shown); story/restoration linked; all 16 complete -> Continue goes Dreamkeeper/Journal prompt. |
| Actions | Continue → story beat (`SCR-STORY-01`), restoration (`SCR-RESTORE-01`), or `SCR-MAP-01`; Replay → `SCR-GAME-01` fresh entry; Map → `SCR-MAP-01`; Journal → `SCR-JOURNAL-01`; Skip animation jumps to settled card; 300 ms debounce. |
| Animations in / out | `ANM-UI-015-solved-sequence` (timeline in `reward-map.md` section 4), `ANM-VFX-005-step5` element-local, Spark fills `ANM-UI-025..027`, `ANM-UI-021-save-check-pulse`; reduced motion static card/stats immediately, no count-up/petals/slow-mo/nudge. |
| Sounds | `SFX-WIN-001` preceded by 200 ms quiet dip; `SFX-UI-011` Spark/count ticks, `SFX-UI-004` save toast, `SFX-UI-001/002` buttons; chapter stinger next if applicable. |
| Back behaviour | Esc/B goes to `SCR-MAP-01` after save; if save is still pending/failed, Back is disabled until saved or recovery resolves. |
| Edge cases | Double Continue fires once; goal on same tick as Recoil shows Solved only; worse replay keeps best Sparks; save write failure keeps card with friendly error + Retry Save; skip before 360 ms still saves; long title/localized text at 150% scrolls inside card. |
| Accessibility | Spark badges have numeric text and check shape; stats readable as text; reduced motion static; sound-off full; focus starts Continue after save; 48 px; no colour-only; screen-reader announces "Level complete, X Sparks, progress saved". |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-STORY-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-STORY-01` |
| Purpose | Tell a two-line, skippable story beat with portraits and captions without blocking for long. |
| Requirement IDs | `REQ-017`, `REQ-019`, `REQ-021`, `REQ-026` |
| Preconditions | Level before/after beat or story trigger; beat data exists (`STB-001..STB-024`). |
| Layout | World dimmed 35% with soft vignette; bottom dialogue frame `AST-UI-011` 1280x260 px 48 px from bottom; portrait `AST-PORTRAIT-001..005` in frame `AST-UI-012` at left (or right for second speaker) 360x432 px; speaker name plate top-left of frame; two caption lines; two progress dots; top-right Skip button; top-left optional Journal button disabled during beat? Keep beat minimal: Advance + Skip only. |
| Elements | `AST-UI-011`, `AST-UI-012`, `AST-PORTRAIT-001..005`, `AST-UI-001/002`, `AST-UI-028/029` optional hand/arrow not used, text keys `story.stb_<nnn>.l1/.l2`, `char.<id>.name`, `ui.story.skip`, `ui.story.advance`. |
| States | Line 1 shown; line 2 shown; advancing (350 ms debounce); skipped; first-seen vs replayed from Journal (same layout, "Replay" tag). |
| Actions | Advance (click/Enter/Space/A) reveals line 2 or closes beat; Skip (click or focus+Enter/A; Esc/B also skips) closes immediately; 350 ms debounce; no purchase/ad path. |
| Animations in / out | `ANM-UI-009-story-in`, `ANM-UI-010-story-out`, character happy/hopeful/soft poses as specified in narrative.md; reduced motion instant portrait+text. |
| Sounds | `SFX-UI-005` line advance, `SFX-UI-013` skip, character motif on line 2 (`SFX-CHAR-007-happy`, `SFX-CHAR-010-happy`, `SFX-CHAR-013-heart`); music ducks −6 dB. |
| Back behaviour | Esc/B skips the beat (marks seen, never blocks progress); no confirmation needed. |
| Edge cases | Long lines up to 72 chars at 150% text wrap to 3 visual lines inside frame; missing portrait falls back to silhouette? No fallback placeholder in final build; all 5 portraits exist; skipped beats remain replayable from Journal; rapid clicks advance once per 350 ms. |
| Accessibility | Text captions are the content; sound-off identical; reduced motion no slide; focus on Advance/Skip; screen-reader reads speaker and both lines; no text baked in art; 48 px targets. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-RESTORE-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-RESTORE-01` |
| Purpose | Show a visible world restoration milestone and mark it saved. |
| Requirement IDs | `REQ-017`, `REQ-018`, `REQ-019`, `REQ-021`, `REQ-026` |
| Preconditions | Mapped level closes and its story beat (if any) has ended; `RST-001..RST-008` mapped. |
| Layout | Full-screen chapter plate with restoration overlay `AST-WORLD-001..008` cross-fading in; 8% cream letterbox bars (not black); bottom-left caption card 900x140 px: restoration caption + location line; `AST-UI-041` Restored stamp top-right; Skip button top-right below stamp; progress line "Restoring <place>…" with saved check when complete; after animation a single Continue button appears (auto-advance optional disabled for reading comfort). |
| Elements | `AST-WORLD-001..008`, `AST-UI-041`, `AST-UI-032`, `AST-UI-010`, `AST-UI-001/002`, text keys `restoration.<id>.caption`, `restoration.<id>.body`, `ui.restore.skip/continue`. |
| States | Playing (1.8-3.6 s depending on RST); skipped; complete (Continue shown); saved indicator; reduced-motion before/after swap. |
| Actions | Skip (click/focus+Enter/A/Esc/B) snaps to final overlay; Continue → next story beat if any or `SCR-MAP-01`; no purchase/ad path. |
| Animations in / out | `ANM-UI-011-restoration-letterbox`, `ANM-WORLD-001..008`, `ANM-VFX-006-step6` element-local, `ANM-UI-021-save-check-pulse`; reduced motion static before/after overlay + caption + stamp, no petals/sweep/halo. |
| Sounds | `SFX-WORLD-001..008` unique bloom preceded by 300 ms quiet dip; `SFX-WIN-004` on RST-008; music layer lifts; no voice. |
| Back behaviour | Esc/B triggers Skip to final overlay; a second Esc/B on complete returns to `SCR-MAP-01` (or next beat if one remains—continuity rule: story beats before restoration, so after RST always Map/Continue). |
| Edge cases | State saved before animation starts; app quit mid-animation restores restored state and replays nothing on next launch (map shows restored); Skip at any time; rapid Continue debounced; 150% caption wraps in card; no skip on locked state. |
| Accessibility | Caption + stamp + check provide non-visual state; reduced motion static swap; sound-off full; Skip/Continue keyboard reachable; focus starts Skip during animation and Continue after; no flash >3/s. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-JOURNAL-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-JOURNAL-01` |
| Purpose | Preserve characters, story beats and restorations as replayable keepsakes and reflect truthful progress. |
| Requirement IDs | `REQ-017`, `REQ-019`, `REQ-021`, `REQ-036` |
| Preconditions | Reachable from Map, Pause, Solved; new save has 0/5 pages unlocked but page placeholders visible without spoilers. |
| Layout | Top bar: Back, title "Dream Journal", Spark total `x/48`, Dreamkeeper badge button `AST-UI-042`; 3 tabs (`Characters`, `Story`, `Restorations`); left column list of 5 cast medallions `AST-UI-031` or 24 beats grouped by chapter or 8 restoration stamps; right side `AST-UI-013` book page 960x720 px with portrait `AST-PORTRAIT-*`, name, want/change text (unlocked) and "Not met yet" lock state (locked); footer button "Replay beat" on Story tab when a beat is selected. |
| Elements | `AST-UI-004` tabs, `AST-UI-031`, `AST-UI-042`, `AST-UI-013`, `AST-UI-012`, `AST-PORTRAIT-001..005`, `AST-UI-041`, `AST-UI-001/002/003`, text keys `journal.*`, `char.*`, `story.stb_*`, `restoration.*`. |
| States | Locked page (no spoilers, lock icon + "Meet this friend in Chapter X"); unlocked page; restored page (gold halo/star badge); Story beat seen/unseen; Restorations locked/restored; Dreamkeeper locked/earned; page-turn. |
| Actions | Switch tab; select page/beat/restoration; Replay beat → `SCR-STORY-01` (no state penalty); Dreamkeeper → `SCR-DREAMKEEPER-01`; Back → parent (Map/Pause/Solved); 300 ms debounce. |
| Animations in / out | `ANM-UI-016-journal-page-turn`, `ANM-UI-017-tab-switch`, `ANM-UI-003/004`; reduced motion instant page/tab. |
| Sounds | `MUS-007` Pages of Small Wishes; `SFX-UI-008` page/tab, `SFX-UI-004` card, `SFX-UI-010` locked, `SFX-UI-002` back. |
| Back behaviour | Esc/B closes top page if any, else returns to parent (Map/Menu/Solved/Pause) and restores focus. |
| Edge cases | Unseen story beat shows title and "Not seen yet" with no spoiler lines (Replay disabled until seen); locked page hides story; 24 beats list scrolls with keyboard/wheel; 150% text scrolls inside page; rapid tab switches land on last tab. |
| Accessibility | Focus order tabs → list → page actions → Back; locked/unlocked announced; Spark count truthful; no colour-only; reduced static; sound-off full; 48 px targets. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-SETTINGS-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-SETTINGS-01` |
| Purpose | Apply audio, display, controls and accessibility settings live and manage tutorial/save/credits. |
| Requirement IDs | `REQ-018`, `REQ-019`, `REQ-020`, `REQ-021`, `REQ-022` |
| Preconditions | Reachable from Main Menu or Pause. |
| Layout | Header: Back, title "Settings"; 5 tabs: Audio, Display, Controls, Accessibility, Progress; content panel 1180x720 px with rows (label left, control right, helper text below); footer: Reset Defaults secondary, Back primary? Back is header icon; footer shows build version. |
| Elements | `AST-UI-004` tabs, `AST-UI-005` toggles, `AST-UI-006` sliders, `AST-UI-008` card groups, `AST-UI-001/002/003`, `AST-UI-016`, `AST-UI-037`, `AST-UI-033` friendly warning, glyph sheet `AST-UI-017`, text keys `settings.*`. |
| States | Default; changed (applies live; save debounced 250 ms); reset-confirm; audio test playing; disabled control (e.g., haptics when no gamepad detected: still toggleable but shows "Connect a gamepad to feel pulses"; not a gating failure); tutorial replay on/off; reset-save confirm. |
| Actions | **Audio:** Master, Music, SFX sliders 0-100 (defaults 80/70/80), Test SFX button. **Display:** Fullscreen toggle, resolution selector (windowed presets), VSync toggle. **Controls:** aim sensitivity slider 0.5-2.0 (default 1.0), control reference glyphs, note "Mouse aim is direct; keyboard/gamepad use sensitivity". **Accessibility:** text scale 100/125/150%, Reduced Motion, Extended Arc Preview, High Contrast, Colourblind Patterns (default ON), Haptics (default OFF), captions always on. **Progress:** Replay Tutorial, Reset Save (confirm), Credits → `SCR-CREDITS-01`, read-only "Language: English (launch)" and local-only privacy note. Reset Defaults restores all defaults except save progress; Back saves immediately. |
| Animations in / out | `ANM-UI-001-screen-fade-in`, `ANM-UI-017-tab-switch`, toggle/slider/button state anims; reduced motion instant. |
| Sounds | `MUS-001` quiet bed (or continue current menu bed); `SFX-UI-006` toggle, `SFX-UI-007` slider, `SFX-UI-008` tab, `SFX-UI-001/002`, `SFX-UI-010` disabled/locked. |
| Back behaviour | Esc/B saves current settings and returns to parent (Menu or Pause); reset-save confirm has Cancel as default focus. |
| Edge cases | Rapid slider changes debounce save; storage failure triggers `SCR-SAVE-RECOVERY-01`; Haptics toggle with no gamepad persists preference and shows helper; changing text scale while overlay open reflows safely; no raw config files exposed; no network calls. |
| Accessibility | All controls labelled, focus visible, 48 px targets, toggles have On/Off text + check/cross icon; sliders show numeric values; 150% text scrolls panel; keyboard full; screen-reader roles; reduced motion respected; no colour-only. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-CREDITS-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-CREDITS-01` |
| Purpose | Credit the team, tools and licences with a quiet close. |
| Requirement IDs | `REQ-020`, `REQ-021`, `REQ-023`, `REQ-033` |
| Preconditions | Reached from Settings → Progress or post-ending prompt. |
| Layout | Warm deep-teal background with `AST-SPLASH-001` at 25% opacity; centred scroll column 1080 px wide: logo, "A game about small pushes", team roles, fonts (Fredoka, Nunito Sans under SIL OFL 1.1), tools/libraries, special thanks; Back button fixed bottom-right; no external links or QR codes. |
| Elements | `AST-LOGO-001`, `AST-UI-002` Back, `AST-UI-007-panel` optional, text keys `credits.*`, `licence.*`. |
| States | Scrolling auto (60 s loop); manual scroll/skip; reached end; holding on licence section via input; reduced motion static page. |
| Actions | Scroll up/down/wheel/stick, PageUp/PageDown; Back → parent; licence text selectable/copyable? Keep as text, no URL launch; 300 ms debounce. |
| Animations in / out | `ANM-UI-001-screen-fade-in`, `ANM-UI-037-credits-scroll`; reduced motion static scrollable page; no flashing. |
| Sounds | `MUS-010` Thank You, Little Spring; `SFX-UI-009` fade, `SFX-UI-002` back. |
| Back behaviour | Esc/B returns to Settings or post-ending prompt; scroll position resets next open. |
| Edge cases | Auto-scroll stops on focus/hover/button focus; long licence lines wrap; 150% text uses manual scroll; no network/external links; credits complete even if no ending seen. |
| Accessibility | Focus on Back; manual scroll keyboard/gamepad; text not baked into images; reduced motion static; sound-off fine; screen-reader reads credits in order. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-SAVE-RECOVERY-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-SAVE-RECOVERY-01` |
| Purpose | Recover from save read/write problems or future-version saves in plain, calm language without data loss or raw errors. |
| Requirement IDs | `REQ-018`, `REQ-019`, `REQ-021`, `REQ-024` |
| Preconditions | SaveService reports corrupt primary, backup used, write failed, read-only/full storage, future schema version, or snapshot hash mismatch. |
| Layout | Centred modal 840x600 px on dimmed current screen; friendly warning icon `AST-UI-033`; headline varies by case; short explanation (2-3 lines max) + what was preserved; buttons depend on case: Retry Save (primary), Use Backup Save, Start Fresh (destructive, requires second confirmation), Continue Without Saving where safe; small "No data is sent anywhere" privacy line; no raw error code shown to player (code logged locally only). |
| Elements | `AST-UI-007-modal`, `AST-UI-033`, `AST-UI-032`, `AST-UI-034`, `AST-UI-001/002`, text keys `ui.recovery.*`. |
| States | Primary corrupt -> backup recovered (informational, Continue primary); write failed (Retry primary, Continue without saving secondary); storage full/read-only (Retry primary, help text); future version (Start Fresh only after explicit confirm, old file copied aside not overwritten); snapshot mismatch (Continue from level start / Map). |
| Actions | Retry Save; Use Backup; Start Fresh (two-step confirm with Cancel default); Continue (when safe); no purchase/ad/external link; 300 ms debounce. |
| Animations in / out | `ANM-UI-003-panel-open`, `ANM-UI-004-panel-close`, `ANM-UI-005-toast-in` on successful recovery; reduced motion static. |
| Sounds | `SFX-UI-015` soft friendly warning, `SFX-UI-004` recovery success, `SFX-UI-001/002`; no alarm. |
| Back behaviour | Esc/B acts as the safe non-destructive default (Continue if safe, else Retry Save with focus); never closes into data loss. |
| Edge cases | Corrupt primary + corrupt backup -> only Start Fresh after explicit confirm; storage full repeatedly -> offer Continue Without Saving; future version never overwritten; path not exposed in UI; app killed mid-recovery repeats safe procedure on relaunch. |
| Accessibility | Plain language, no jargon/codes; focus on safe primary; 48 px targets; 150% text scrolls; screen-reader announces what was preserved; no flashing/red siren; sound-off fine. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

### `SCR-DREAMKEEPER-01`

| Field | Content |
|---|---|
| Screen ID | `SCR-DREAMKEEPER-01` |
| Purpose | Show a truthful long-term mastery keepsake for the 48-Spark / 5-page / 8-restoration journey without gating content. |
| Requirement IDs | `REQ-015`, `REQ-020`, `REQ-021`, `REQ-036` |
| Preconditions | Reached from Journal badge area; state computed from save (locked or earned). |
| Layout | Full-screen `AST-BG-C4-FAR`/restored backdrop softly dimmed; centred panel 1080x820 px: `AST-UI-042` medallion large (locked dashed or earned gold ring), title "Dreamkeeper"; truthful summary "Sparks 47/48", "Journal pages 5/5", "Restorations 8/8"; 4 chapter rows with Spark counts x/12; restored-world montage strip `AST-WORLD-001..008` (earned only, otherwise silhouette placeholders); warm caption; Back button; no new level or currency. |
| Elements | `AST-UI-042`, `AST-UI-021`, `AST-UI-031`, `AST-UI-041`, `AST-WORLD-001..008`, `AST-UI-007-panel`, `AST-UI-002`, text keys `ui.dreamkeeper.*`. |
| States | Locked (shows exact remaining count and which chapters have missing Sparks, no pressure copy); earned (gold medallion, all restored montage, `ANM-UI-029-dreamkeeper-reveal` on first view, replayable button); first-earned vs revisited (no auto replay on revisit unless "Play again" chosen). |
| Actions | Back → `SCR-JOURNAL-01`; optional "Play badge reveal" when earned; no purchase/ad/new-content claim; 300 ms debounce. |
| Animations in / out | `ANM-UI-029-dreamkeeper-reveal`, `ANM-VFX-006-step6`, `ANM-UI-003/004`; reduced motion static earned badge and montage. |
| Sounds | `SFX-WIN-003` on first earn/reveal; `MUS-002` or `MUS-009` quiet bed; `SFX-UI-002` back. |
| Back behaviour | Esc/B returns to `SCR-JOURNAL-01`. |
| Edge cases | Fixture 47/48 shows locked with truthful count; 48/48 earned; worse replay never lowers best; montage overlays only for actually seen restorations; 150% text scrolls panel. |
| Accessibility | Counts as text, not colour; badge locked/earned has icon+label; reduced motion static; sound-off full; focus Back; screen-reader reads summary; 48 px. |
| Analytics | N/A — no telemetry event exists (`REQ-024`). |

## 3. System UI rules

- **Main menu:** four primary actions maximum (Continue/New Journey, Dream Map, Settings, Quit); Continue is the largest and focused; no store/purchase/daily entry; next step shown by Continue label "Chapter X · Level Y"; Credits reachable from Settings.
- **Back/navigation:** Back closes the top popup first, then returns parent; gameplay Back opens Pause; never instantly loses progress; focus always returns to the invoker.
- **Rapid taps:** all navigation/confirm buttons debounce **300 ms**; idempotent; double-click fires once; HUD Hint debounce 250 ms; Transfer/Place latch 350 ms; Reset hold 250 ms; story advance 350 ms.
- **Lifecycle:** focus loss auto-pauses gameplay, ducks/mutes audio, and requires Resume; saves use READY snapshot; return from focus loss never auto-launches; window resize reflows HUD; no network lifecycle exists.
- **Popup rules:** no rate prompt, consent, parent gate, ad offer, purchase or notification exists. Offline/error is `SCR-SAVE-RECOVERY-01` with plain language and safe default focus. Toasts never block input, auto-dismiss 1800 ms, announce via screen reader; tooltips explain every locked/disabled reason.
- **Stopping point:** `SCR-SOLVED-01` and `SCR-RESTORE-01` always show a clear Continue/Map/Back path; quitting from Pause asks confirmation only when an attempt/tutorial/unsaved state would change.

## 4. Visual identity and 2.5D look

The UI shares the world's **Warm · Tactile · Whimsical · Storybook · Bouncy** identity and the six word-pictures in `art-assets.md` section 1. Every panel, button, card, popup, icon and HUD widget uses the mandatory 2.5D look system in `art-assets.md` section 3: fixed top-left 45° light, 4 px `#1E3330` outline, layered shadow/body/highlight, 2-3 stop gradients, soft drop shadows (+6/+8 px, 14 px blur, 38% `#102522` for ELEV-0; scaled per elevation) and no flat unshaded final rectangles. Each elevation has one unvarying bevel/shadow token; screens never redefine them.

## 5. Colour tokens

| Token | Hex | Use | Measured contrast / notes |
|---|---|---|---|
| `COL-BG-DEEP` | `#163A3B` | Deep backdrop, dark HUD, splash/menu vignette | Cream `#FFF3DF` on it = **11.24:1**; gold `#FFD166` on it = **8.55:1**. |
| `COL-BG-MID` | `#245557` | Chapter/map backdrop mid-tone | Cream on it = **7.62:1**. |
| `COL-SURFACE` | `#F7E8CB` | Panels, cards, dialogue boxes, HUD pills | Ink `#1E3330` on it = **11.05:1**; secondary `#4B5B55` = **5.93:1**. |
| `COL-SURFACE-ALT` | `#EAD6AF` | Alternate rows, selected-adjacent panels | Ink on it = **9.38:1**. |
| `COL-TEXT-PRIMARY` | `#1E3330` | Primary text and icons on light surfaces | 11.05:1 on `COL-SURFACE`. |
| `COL-TEXT-SECONDARY` | `#4B5B55` | Captions, helper text, disabled explanations | 5.93:1 on `COL-SURFACE` (passes 4.5:1). |
| `COL-TEXT-ON-DARK` | `#FFF3DF` | Text/icons on deep teal and dark buttons | 11.24:1 on `COL-BG-DEEP`; 7.62:1 on `COL-BG-MID`. |
| `COL-PRIMARY` | `#FF8C6E` | Primary action button default fill | Ink text = **5.87:1**; light coral, not used for normal text on cream. |
| `COL-PRIMARY-HOVER` | `#FFA084` | Primary hover fill | Ink text = **6.75:1**. |
| `COL-PRIMARY-PRESSED` | `#F07A5C` | Primary pressed fill (travels 8 px) | Ink text = **4.86:1**. |
| `COL-SECONDARY` | `#2A7168` | Secondary action fill, selected tabs | Cream text = **5.23:1**. |
| `COL-SECONDARY-HOVER` | `#2D786E` | Secondary hover | Cream text = **4.76:1**. |
| `COL-SECONDARY-PRESSED` | `#1F5A53` | Secondary pressed (travels 6 px) | Cream text = **7.23:1**. |
| `COL-ACCENT` | `#F2A93B` | Focus-adjacent highlight, warning pills, Spark accents | Ink text = **6.69:1**; large decorative gold, never small normal text on cream. |
| `COL-SUCCESS` | `#1F7A56` | Success pill/background for completion and saved confirmations | Cream text on it = **4.81:1**; always paired with check icon + text. |
| `COL-WARNING` | `#D9822B` | Friendly warning pill/background | Ink text on it = **4.57:1**; always paired with warning icon + text. |
| `COL-ERROR` | `#B8433A` | Error border/icon, cross badges | Cream text on it = **4.90:1**; on `COL-SURFACE` = **4.45:1** (ok for large/essential >=3:1). |
| `COL-DISABLED` | `#D7CFC0` | Disabled controls | Ink text = **8.64:1**; state also uses lock notch/desaturation, not colour alone. |
| `COL-FOCUS-OUTER` | `#0E3B3D` | Outer keyline of focus ring (3 px) | On `COL-SURFACE` = **10.14:1**. |
| `COL-FOCUS-INNER` | `#FFD166` | Inner ring of focus ring (3 px) | On `COL-BG-DEEP` = **8.55:1**; double ring always gives ≥3:1 against light and dark. |
| `COL-SELECTED` | `#FFD166` | Selected card/tab underline, gold border with check notch | Ink text on gold = **9.27:1**; paired with check/raised state. |
| `COL-SURFACE-PATTERN` | `#FFF3DF` at 55% | Colourblind pattern overlays `AST-UI-038`, high-contrast `AST-UI-039` | Cream/ink patterns always add shape, not colour fill. |

**Gameplay colour-plus-shape tokens:** Bounce Moss `#5FB26F` + cream chevrons; Cloud Puff `#FFF3DF`/`#8FD3E8` + cloud-wave + up-arrow; Still Amber `#F2A93B` + honeycomb + anchor; Resonant Gel `#A27BD8` + ripple bands + double-arrow; Dream Membrane dormant dashed + closed eye / active `#A27BD8`+`#8FD3E8` + open-eye + launch chevrons; Channel A coral `#F26B4E` + triangle; Channel B violet `#A27BD8` + star; Channel C teal `#2F7D73` + circle; Siphon `#5B4A8A` + lock icon + "Siphoned" text; Ports `#F2A93B` + segmented ring + numeric count; Cradle `#FFD166` + check-seal. Reward hit colours are owned by `reward-map.md`; base palette stays calm so steps 4-6 stand out.

**State colours:** focus uses the double ring above; selected uses gold border + raised 3 px + check notch; pressed uses `COL-PRIMARY-PRESSED`/`COL-SECONDARY-PRESSED` + bevel travel; disabled uses `COL-DISABLED` + lock notch; hover lifts 2 px and brightens 8% + name; no state relies on colour alone.

## 6. Typography

| Role | Family | Licence | Weights | Fallback | Use |
|---|---|---|---|---|---|
| Display | **Fredoka** (`AST-FONT-001`) | SIL Open Font License 1.1 (proof pending, `OQ-007`) | 500, 600, 700 | Trebuchet MS, Verdana, sans-serif | Titles, chapter banners, buttons, level names, numbers where large |
| Body | **Nunito Sans** (`AST-FONT-002`) | SIL Open Font License 1.1 (proof pending, `OQ-007`) | 400, 600, 700 | Segoe UI, Arial, sans-serif | Story lines, captions, helper text, HUD labels, settings, credits |

| Style | Family / weight | Size / line height at 1920x1080 (px) | Case / tracking | Notes |
|---|---|---|---|---|
| Display XL | Fredoka 700 | 72 / 82 | Title Case, +0 | Splash/menu subtitle, chapter title |
| H1 | Fredoka 700 | 52 / 62 | Title Case, +0 | Screen titles |
| H2 | Fredoka 600 | 38 / 46 | Title Case, +0 | Section/card headings |
| H3 | Fredoka 600 | 30 / 38 | Title Case, +0 | Subheadings, selected level title |
| Body Large | Nunito Sans 600 | 28 / 38 | Sentence case, +0 | Story lines, main goals |
| Body | Nunito Sans 400 | 24 / 34 | Sentence case, +0 | HUD labels, helper copy, settings rows |
| Caption | Nunito Sans 600 | 20 / 28 | Sentence case, +1% | Captions, badges, tooltips, version line |
| Button | Fredoka 600 | 26 / 32 | Title Case, +1% | Text buttons; wrap to max 2 lines and grow height |
| Number / stat | Fredoka 700 | 32 / 38 | Tabular numerals, +0 | Launches, CU, Spark counts, fill numbers |

- **Depth on type:** display headings use a soft +3/+4 px, 0 blur, 30% `#102522` drop shadow (no heavy outline); body/caption text has no shadow or outline. Text is always a runtime TMP object using localization keys; never baked into art except the logo wordmark.
- **Minimum text:** no interactive or story text below Caption 20 px at 1080p (≈13.3 px at 1280x720); essential labels remain ≥150% scalable. At 150% text scale, all styles multiply by 1.5; buttons/cards grow or scroll, never hide actions.
- **Text expansion:** all buttons/cards allow 40% expansion for later languages; story frames at 72-char English lines wrap to 3 visual lines at 150% without leaving the frame.
- **Glyph coverage:** English (`en`) Latin + punctuation/arrows covered by both fonts; fallback Segoe UI covers missing glyphs; no RTL at launch; layout containers are direction-agnostic so future RTL can mirror by Canvas flip. No text baked into images.
- **Formatting:** counts are plain integers with localized labels (`Launches: 2`, `0/100 CU`, `x/48`), no currency; plural keys (`1 launch` / `2 launches`) use the keyed plural table.

## 7. Layout and resolution

- **Reference resolution:** 1920x1080 landscape. CanvasScaler: Scale With Screen Size, reference 1920x1080, Match 0.5. Safe area root margin 48 px at 1080p (32 px at 720p via scale); HUD inside 16:9 safe frame even on ultrawide. Gameplay room uses fixed orthographic size 6.2 m (12.4 m tall), camera centred on 16:9 playfield; extra 21:9 width shows background layers only; extra 16:10 height shows background only.
- **Spacing scale:** 8 px base; allowed tokens 4, 8, 12, 16, 24, 32, 48, 64 px. Component gaps 16/24; panel padding 32/48; HUD safe margin 48; button inner padding 24 horizontal, 16 vertical.
- **Supported aspect range:** 16:9 (1280x720, 1600x900, 1920x1080, 2560x1440), 16:10 (1920x1200), 21:9 (2560x1080). Minimum window 1280x720; 4:3/portrait/mobile are not supported at launch (N/A — Windows PC landscape only).
- **Layout test matrix:** 1280x720, 1600x900, 1920x1080, 2560x1440, 1920x1200, 2560x1080; each at text scale 100%, 125%, 150%; plus fake-long German at 140% at 1920x1080. Expected: no overlap, clipping, hidden actions or off-screen focus; HUD stays inside safe area; buttons keep labels.

## 8. Components

| Component | Dimensions / depth token | States | Animation IDs | Sound IDs |
|---|---|---|---|---|
| Primary button | 520x88 min (grows with text), 9-slice, ELEV-1, bevel 8 px | default, hover, focus, pressed, disabled, locked, success, error | `ANM-BTN-001-*` | `SFX-UI-001`, hover `SFX-GP-001`, locked `SFX-UI-010`, error `SFX-UI-015` |
| Secondary button | 520x80 min, ELEV-1, bevel 6 px | default, hover, focus, pressed, disabled, error | `ANM-BTN-002-*` | `SFX-UI-001/010/015` |
| Icon button | 64x64 (48x48 min hit area), ELEV-1, bevel 6 px | default, hover, focus, pressed, disabled | `ANM-BTN-003-*` | `SFX-UI-001/010` |
| Toggle switch | 96x48, ELEV-1, track+knob | off, on, focus, disabled | `ANM-UI-031/032-toggle-*` | `SFX-UI-006` |
| Slider | track 420x24, thumb 40x40 | default, dragging, focus, disabled | `ANM-UI-033-slider-thumb-drag` | `SFX-UI-007` |
| Tab | 220x64, ELEV-1, bottom lip 4 px | default, focus, selected, disabled? (no disabled tabs at launch) | `ANM-UI-017-tab-switch` | `SFX-UI-008` |
| Card | 640x480 / 960x720, ELEV-1, bevel 6 px | default, selected, error, locked (children) | `ANM-UI-007/008-card-*` | `SFX-UI-004` |
| Panel / Modal | 1180x820 panel; 960x760 modal, ELEV-2/3, bevel 8/12 px | open, closed, loading (children) | `ANM-UI-003/004-panel-*`, `ANM-UI-012` | `SFX-UI-004/012` |
| Toast | 480x72, ELEV-3, bevel 8 px | in, hover-paused, out | `ANM-UI-005/006-toast-*` | `SFX-UI-004` |
| Charge meter | 384x160 frame + fill + 10 pips, ELEV-1 | 0-100 CU, siphon-locked, full | `ANM-UI-024-charge-meter-fill` | `SFX-GP-002/003` |
| Spark badge | 64x64 / 128x128 medallion | empty, 1, 2, 3 | `ANM-UI-025..027-spark-badge-fill-*` | `SFX-UI-011` |
| Port ring | 64-128 px world-space ring | empty, partial, full | `ANM-GP-015/016` | `SFX-GP-018/019` |
| Level node | 160x160 medallion, ELEV-1 | locked, available, current, 1/2/3 Sparks | `ANM-UI-019-map-node-unlock`, `ANM-UI-035` | `SFX-UI-004/010` |
| Badge / chip | 128x48 pill (kit icon, Spark count) | default, empty, full | state swap | `SFX-UI-004` |
| Tooltip | 320-480x96, ELEV-3 | hidden, shown, pinned on focus | `ANM-UI-005-toast-in`-style fade | `SFX-UI-003` |
| List item | 520x64, ELEV-1 when selected | default, focus, selected, locked | tab/list highlight swap | `SFX-UI-004/008` |
| Loading spinner | 64x64 emblem | spinning, reduced static | `ANM-UI-022-loading-spinner-loop` | `SFX-UI-009` |
| Scroll view | viewport with 8 px fade edges, scrollbar 12 px | scrollable, at-end | list scroll bounce 180 ms | `SFX-UI-007` (tick) |
| Confirm dialog | 760x420 modal, ELEV-3 | default, destructive-confirm, cancel-focused | `ANM-UI-003/004` | `SFX-UI-001/002/015` |
| Focus ring | 9-slice 3 px `#0E3B3D` + 3 px `#FFD166`, ELEV-0 overlay | focused, pulse (motion on), static (reduced) | `ANM-UI-023-focus-ring-pulse` | None |

Every component state has shape/icon/text change besides colour; pressed buttons travel exactly their bevel height; focus ring is always visible on keyboard/gamepad; disabled/locked components explain why via tooltip.

## 9. Icon and asset inventory (UI)

The full asset contracts, sizes, pivots, import settings and acceptance checks are in `art-assets.md` section 5 and `data/asset-register.csv`; every state/variant prompt is in `asset-engine.md`. UI summary:

| Asset ID | Name | Type | Size (px) | States / frames | Format | Atlas | Notes |
|---|---|---|---|---|---|---|---|
| `AST-UI-001..003` | Primary / secondary / icon buttons | 9-slice UI | 512x160 / 512x160 / 128x128 | 5 / 5 / 5 states | PNG alpha | UI atlas | Bevel 8 / 6 / 6 px; 48 px 9-slice edges |
| `AST-UI-004..006` | Tab / toggle / slider | UI | 384x112 / 192x96 / 512x64 | 3 / 3 / 4 states | PNG alpha | UI atlas | Non-colour check/cross/ticks |
| `AST-UI-007..014` | Panels, modal, toast, card, banner, dialogue, portrait, Journal page, tooltip | 9-slice/frames | 512-1280 px wide | 1-3 states each | PNG alpha | UI atlas (frames) | ELEV-1..3 shadows; 9-slice borders |
| `AST-UI-015..017` | Spinner, focus ring, glyph sheet | UI/icon | 128 / 256 / 1024x512 | 1 / 1 / sheet | PNG alpha | Standalone/UI atlas | Only allowed keycap letters E,F,H,R |
| `AST-UI-018..027` | Charge meter, fill, pips, Spark, kit, port ring, objective strip, aim reticle, preview dot, hint tier | HUD | 32-640 px | 1-5 states each | PNG alpha | HUD atlas | Numeric/text labels from runtime keys |
| `AST-UI-028..034` | Tutorial hand/arrow, recoil cushion, Journal medallion, save check, friendly warning, check/cross | Icon/UI | 128-256 px | 1-3 states | PNG alpha | UI atlas | Shapes + icons, no baked text |
| `AST-UI-035..037` | Pause / Hint / Back icons | Icon | 128x128 | 3 states each | PNG alpha | HUD atlas | 6 px bevel travel |
| `AST-UI-038..042` | Colourblind patterns, high-contrast overlay, cursor set, restored stamp, Dreamkeeper badge | Overlay/icon | 64-256 px | 8 / 1 / 3 / 1 / 2 states | PNG alpha | UI atlas/standalone | Patterns cream transparent; cursor 3 frames |
| `AST-FONT-001..002` | Fredoka, Nunito Sans | Font (source-only) | TTF/OTF + TMP SDF | weights as §6 | Font | N/A | OFL 1.1; proof pending |

**Naming:** `ast_ui_<name>_<variant>.png`, `ast_font_<name>.ttf`, `anm_ui_<name>_<state>_sheet.png`, `ast_gp_<name>_<variant>.png`. **Atlas plan:** max four 2048×2048 UI atlases (menu/map, HUD, Journal/settings, icons), 4 px padding, no mipmaps, 9-slice sprites separated. **Compression/import:** BC7/High Quality, sRGB, alpha on; UI PPU 100 Bilinear; fonts dynamic TMP SDF. **Placeholder policy:** `TEMP-ASSET-001..010` tracked in `test-notes.md` section 5; zero placeholders in release or `asset-engine.md`.

## 10. Unity scene and prefab plan

### Scenes and loading

| Scene | Purpose | Load strategy | Contents |
|---|---|---|---|
| `Boot` | Splash, boot checks, service init | Loaded first, never unloaded | `BootController`, `SaveService` bootstrap, `SettingsAccessibilityService`, `AudioHapticsManager`, `UIManager` root, `SCR-SPLASH-01` |
| `MainMenu` | `SCR-MENU-01`, `SCR-SETTINGS-01`, `SCR-CREDITS-01` | Additive after Boot | Menu canvas, background, menu emblem; Settings/Credits overlays prefabs |
| `DreamMap` | `SCR-MAP-01`, `SCR-LEVEL-INTRO-01`, `SCR-JOURNAL-01`, `SCR-DREAMKEEPER-01` | Additive; unloads Level | Map canvas, chapter backdrops via Addressables, Journal/Dreamkeeper panels |
| `Level` | `SCR-GAME-01`, tutorial/hint/pause/recoil/solved/story/restore overlays | Additive; loads level data + chapter assets via Addressables | `SpringCore2D` host, `LevelView`, `CameraRig`, HUD canvas, overlay canvas, pooled VFX |
| `PersistenceOverlay` | `SCR-SAVE-RECOVERY-01`, global toasts | Always loaded under `Boot` | Global modal canvas (sorting 400) |

- **Load thresholds:** show `SCR-SPLASH-01`/intro spinner during any load over 150 ms; unload previous chapter's background/audio after transition; never load more than current chapter + one neighbour.
- **Canvas structure:** `BootCanvas` screen-space overlay sorting 100; `HUDCanvas` overlay sorting 200 with `SafeAreaRoot` (48 px effective margin); `OverlayCanvas` overlay sorting 300 (Pause/Hint/Recoil/Solved/Story/Restore/Tutorial); `GlobalCanvas` sorting 400 (Save Recovery, toasts). All `CanvasScaler` Scale With Screen Size 1920x1080 match 0.5. UI raycasts blocked by modal overlay's `GraphicRaycaster` + `InputBlocking` layer; gameplay input disabled while modal open.
- **Sorting layers:** `BG_Far` (-300), `BG_Mid` (-200), `BG_Near` (-100), `Gameplay` (0), `Gameplay_FX` (50), `Foreground` (100), `UI_HUD` (200), `UI_Overlay` (300), `UI_Global` (400). Within gameplay, stable sort by entity layer then entity ID.
- **Animation hierarchy:** background far/mid/near/foreground each `ParallaxLayer` with factor 0.15/0.35/0.70/1.15 and ambient Animator; gameplay root has `LevelView` children sorted; VFX pooled under `Gameplay_FX`; UI animators driven by state + tween components (press travel exact).

### Prefabs

| Prefab ID | Owner | Contents |
|---|---|---|
| `PREFAB-BOOT-01` | Tech/UI | BootController, splash canvas, loading spinner, SaveService bootstrap |
| `PREFAB-HUD-01` | UI | HUDCanvas, SafeAreaRoot, ObjectiveStrip, TopBar (Pause/Hint/Reset), ChargeMeter, KitIcons, PromptPill, ToastAnchor |
| `PREFAB-POGO-01` | Gameplay/Presentation | Pogo sprite layers, animation controller, shadow, trail, VFX anchors |
| `PREFAB-PARcel-01` | Gameplay/Presentation | Body sprite variants (clapper/seed/gear), trail, shadow |
| `PREFAB-PAD-01` | Gameplay/Presentation | Surface sprite variants, pattern overlay, squash/poof/ripple anim, contact anchor |
| `PREFAB-PORT-01` | Gameplay/Presentation | Port glass/rim sprite variants, segmented fill ring, label anchor |
| `PREFAB-RELAY-01` | Gameplay/Presentation | Relay switch (A/B/C shapes), pulse VFX, spent state |
| `PREFAB-SOCKET-01` | Gameplay/Presentation | Socket mount + Pocket Spring visual + arrow |
| `PREFAB-CRADLE-01` | Gameplay/Presentation | Cradle cup + check-seal + spark VFX |
| `PREFAB-SIPHON-01` | Gameplay/Presentation | Root visual, wisps VFX, lock-state HUD anchor |
| `PREFAB-GATE-01` | Gameplay/Presentation | Gate leaf slide anim, lock/check badge |
| `PREFAB-OVERLAY-01` | UI | Panel/modal prefab base with ELEV-3 depth, focus trap, backdrop |
| `PREFAB-BUTTON-01` | UI | Primary/secondary/icon button with state animator and exact bevel travel |
| `PREFAB-STORY-01` | Narrative/UI | Story frame, portrait frames, caption text, Skip |
| `PREFAB-RESTORE-01` | Narrative/UI | Letterbox, overlay layer, caption, stamp, Skip/Continue |
| `PREFAB-LEVELVIEW-01` | Gameplay/Presentation | Instantiates room from LevelDefinition, layers, pooled VFX, camera hooks |

### Folder structure

```text
Assets/
  Scripts/Domain/            SpringCore2D, Energy/Relay/Siphon/Spark rules (no Unity UI references)
  Scripts/Application/       LevelSession, HintService, StoryDirector, ProgressionService, SaveService adapters
  Scripts/Presentation/      SkyLayerCameraRig, UIManager, AudioHapticsManager, Screen controllers
  Scripts/Infrastructure/    InputIntentRouter, SaveFileStore, SettingsStore
  Scripts/Editor/            LevelImporter, ContentValidator, BuildWindows, StripDebugCheck
  Prefabs/UI/                PREFAB-* UI prefabs
  Prefabs/Gameplay/          PREFAB-POGO/PAD/PORT/RELAY/SOCKET/CRADLE/SIPHON/GATE
  Scenes/                    Boot, MainMenu, DreamMap, Level, PersistenceOverlay
  Art/Backgrounds/C1..C4/    far/mid/near/fg + restoration overlays
  Art/Gameplay/              pads, perches, ports, relays, sockets, bodies, cradles, siphons, gates, landmarks
  Art/Characters/            Pogo + Pip + Sprig + Odo + Fen sheets/portraits
  Art/UI/                    atlases + standalone 9-slice + fonts (TMP)
  Art/VFX/                   combo steps, impact puffs, streaks, dream petals
  Audio/SFX/ UI/ Music/      WAV/Ogg per animation-audio.md
  Data/Levels/               LevelDefinition ScriptableObjects exported to spring-level/1
  Data/Strings/              en.csv keyed string table
  Localization/              keyed table and font fallback assets
  Tests/EditMode/            SpringCore2D, rules, save, Spark, hints
  Tests/PlayMode/            level flow, replay driver, UI smoke, accessibility toggles
  Addressables/              chapter groups (backgrounds, audio, level data, VFX atlases)
  ThirdParty/                only licensed packages recorded in licence register
```

## 11. UI acceptance criteria

- [x] Every screen, popup and overlay has an ID, purpose, layout, elements, states, actions, animations, sounds, back behaviour, edge cases, accessibility and Analytics (`N/A — no telemetry`).
- [x] Every interactive element references an asset ID, component token or typography token.
- [x] Every component has default/pressed/disabled/focused/selected/loading/error states where relevant.
- [x] The 2.5D look is applied consistently through `art-assets.md` section 3; no flat unshaded final rectangles.
- [x] Every background, foreground, character, button and object state has real `ANM` IDs in `animation-audio.md`.
- [x] The six-step colour combo is wired to Spark badges, Solved card and restoration UI via `ANM-UI-025..027`, `ANM-VFX-001..006` and `reward-map.md`.
- [x] All layouts pass the resolution/text matrix without overlap or clipping (design check; runtime test `TC-UI-006` is HOLD).
- [x] Text remains readable at 150% without losing actions.
- [x] No colour-only information and no unsafe flashing.
- [x] All sounds, animations and (absent) analytics use real IDs or explicit N/A.
- [x] First-launch overlays have no ads/purchases/consent prompts; premium model verified.
- [x] Back, debounce, focus loss and pause rules are specified and tested (runtime HOLD).
- [x] **Compliance note:** UI specification is complete at design level. Real layout rendering, playtest focus behaviour and asset production remain `HOLD — verification pending`.
