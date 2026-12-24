"""Animation, SFX, music and haptic specifications for Springboard Challenge."""

DEFAULT_REDUCED = "Instant state swap or 100 ms cross-fade; retain outline, icon, text and sound; no translation, overshoot, shake, zoom, parallax, slow motion or particles."


def A(id, category, target, trigger, desc, duration_ms, easing, loop, layers, interrupt,
      reduced, sound, haptic, priority, frame_w, frame_h, frames, cols, used_in):
    return {
        "id": id, "category": category, "target": target, "trigger": trigger, "desc": desc,
        "duration_ms": duration_ms, "easing": easing, "loop": loop, "layers": layers,
        "interrupt": interrupt, "reduced": reduced, "sound": sound, "haptic": haptic,
        "priority": priority, "frame_w": frame_w, "frame_h": frame_h, "frames": frames,
        "cols": cols, "used_in": used_in,
    }


ANIMS = []


def add(*rows):
    ANIMS.extend(rows)


def char_rows(prefix, target, fw, fh, rows, used):
    for suffix, trigger, desc, dur, frames, cols, loop, sound, haptic, reduced in rows:
        add(A(f"{prefix}-{suffix}", "character", target, trigger, desc, dur,
              "ease-in-out sine" if loop else "ease-out back", loop, "sprite",
              "Cancel on state change; blend from the current frame to the target state in 120 ms; the domain state is always authoritative.",
              reduced, sound, haptic, "P1", fw, fh, frames, cols, used))


# ------------------------------------------------------------------ characters
char_rows("ANM-CH-001", "Pogo", 256, 256, [
    ("idle", "Pogo anchored and not aiming", "Pogo breathes with a 3 px bob; brass coil legs flex gently; eyes blink once.", 1600, 8, 4, True, "SFX-CHAR-001-idle", "None", "Static anchored pose with a steady eye; no bob."),
    ("aim", "Aim input active", "Pogo leans 4 px opposite the aim direction; eyes follow the reticle; the little wind-up key turns a quarter.", 280, 4, 4, False, "SFX-GP-001", "None", "Static aimed pose; reticle and preview arc carry direction."),
    ("charge-loop", "Compress input held below full charge", "Pogo squashes up to 22 percent as CU rises; coil legs fold; cheeks glow warmer with charge.", 600, 6, 3, True, "SFX-GP-002", "None", "Static squashed pose scaled by the HUD charge meter; no loop motion."),
    ("full-charge", "Charge reaches 100 CU", "Pogo holds maximum squash for 80 ms, then shivers once with a gold coil glint.", 420, 6, 3, False, "SFX-GP-003", "HAP-001", "Static full-charge pose with a gold outline pulse once."),
    ("launch", "Release above minimum charge", "Pogo stretches 14 percent along the launch vector; legs kick; wind-up key spins once.", 220, 6, 3, False, "SFX-GP-004", "HAP-001", "Static stretched launch pose; no stretch animation."),
    ("flight", "Airborne after launch, bounce or socket", "Coil legs trail behind a compact round body; eyes look along the velocity; a faint cream motion ring plays at 8 percent opacity.", 360, 6, 3, True, "None", "None", "Static flight pose; no motion ring."),
    ("bounce", "Contact with any elastic surface", "Pogo squashes 14 percent along the contact normal and springs back with a happy blink.", 180, 6, 3, False, "SFX-CHAR-002-bounce", "HAP-001", "Static squash-contact pose and instant return to flight pose."),
    ("land", "Anchors on solid, amber or start/end perch", "Pogo wobbles twice with decreasing amplitude, then settles with a soft core glow.", 300, 6, 3, False, "SFX-GP-029", "None", "Instant anchored pose; no wobble."),
    ("transfer", "Sends stored CU into an Energy Port", "Pogo's coil belly unwinds toward the port; a warm amber band travels down his legs; he relaxes 8 percent.", 420, 6, 3, False, "SFX-GP-018", "HAP-002", "Static relaxed transfer pose plus port fill ring and text update."),
    ("happy", "Port filled, cradle locked or story beat is warm", "Eyes curve into happy arcs; Pogo does a small 6 px bounce; wind-up key wiggles.", 520, 6, 3, False, "SFX-CHAR-003-happy", "HAP-002", "Static happy pose with happy-eye icon; no bounce."),
    ("soft-concern", "Siphon blocks charge or a sad story beat plays", "Eyes soften; coil legs tuck slightly; Pogo gives a small understanding head tilt.", 540, 6, 3, False, "SFX-CHAR-004-soft", "None", "Static soft-eyed pose; no tilt."),
    ("celebrate", "Level solved or chapter restoration", "Pogo bounces 12 px, spins the wind-up key and throws a ring of five small star sparks.", 900, 8, 4, False, "SFX-WIN-001", "HAP-003", "Static celebrate pose with star ring and text; no bounce or spin."),
], "SCR-GAME-01, SCR-TUTORIAL-01, SCR-STORY-01, SCR-JOURNAL-01")

char_rows("ANM-CH-002", "Pip", 256, 256, [
    ("idle", "Pip waiting in story or on the Spring Heart spring", "Pip tilts her leaf cap, flutters her stubby wings once and blinks.", 1600, 8, 4, True, "SFX-CHAR-005-idle", "None", "Static Pip pose; no wing flutter."),
    ("hopeful", "Pip explains her dream or watches the Cloud Nest", "Pip lifts her beak toward the sky; wings open 30 percent; eyes shine.", 900, 6, 3, False, "SFX-CHAR-005-idle", "None", "Static hopeful pose; gaze and text carry meaning."),
    ("soft-sad", "Before her dream launch, when she doubts herself", "Pip tucks under her leaf cap and folds her wings close, eyes lowered but not crying.", 1000, 6, 3, False, "SFX-CHAR-004-soft", "None", "Static tucked pose with a soft cloud glyph."),
    ("launch", "Spring Heart fills and launches Pip", "Pip stretches upward, wings snap open and leaf cap lifts off her eyes.", 520, 8, 4, False, "SFX-CHAR-006-launch", "HAP-002", "Static launch pose plus the golden dream-launch arc."),
    ("soar", "Pip arcs toward the Cloud Nest", "Pip glides with wings fully spread; three cloud puffs trail behind; eyes joyful.", 900, 8, 4, False, "SFX-GP-020", "None", "Static soaring pose; the scripted arc line shows movement."),
    ("land-happy", "Pip lands in the Cloud Nest", "Pip tucks into the nest, bounces once and opens her wings wide in a happy pose.", 700, 6, 3, False, "SFX-CHAR-007-happy", "HAP-002", "Static happy nest pose with star blossoms and caption."),
], "LVL-02-01, SCR-STORY-01, SCR-RESTORE-01, SCR-JOURNAL-01")

char_rows("ANM-CH-003", "Sprig", 256, 256, [
    ("idle", "Sprig waiting in story or on the planter post", "Sprig wobbles like a tiny seed, leaf hands clasped, sprout curl bobbing.", 1500, 8, 4, True, "SFX-CHAR-008-idle", "None", "Static Sprig pose; no wobble."),
    ("wobble", "Sprig shares his doubt", "Sprig tips left and right twice, leaf hands hiding his face, then peeks out.", 900, 6, 3, False, "SFX-CHAR-008-idle", "None", "Static shy pose; text carries doubt."),
    ("launch", "Dream Planter fills and launches Sprig", "Sprig curls into a tight seed shape and springs upward with a leafy trail.", 480, 6, 3, False, "SFX-CHAR-009-bloom", "HAP-002", "Static curled launch pose plus golden dream-launch arc."),
    ("bloom", "Sprig lands in the floating garden and grows", "Vines unfurl from the seed; a great rounded trunk rises; branches arch across the gap; coral blossoms pop open.", 2200, 10, 5, False, "SFX-GP-026", "HAP-003", "Static before/after bridge-tree insertion; caption names the Bridge Tree."),
    ("happy", "Sprig stands on his bridge tree", "Sprig smiles with both leaf hands up; tiny leaves drift around him.", 700, 6, 3, False, "SFX-CHAR-010-happy", "HAP-002", "Static happy Sprig pose with leaf sparkles."),
], "LVL-02-03, SCR-STORY-01, SCR-RESTORE-01, SCR-JOURNAL-01")

char_rows("ANM-CH-004", "Odo", 384, 512, [
    ("sleep", "Odo asleep with two dormant heart lobes", "Odo breathes slowly; his heart spring pulses dim coral; tiny flowers on his shoulders sway.", 2600, 8, 4, True, "SFX-CHAR-011-sleep", "None", "Static sleeping pose with steady dim heart glow."),
    ("stir", "One or both heart lobes fill", "Odo's eyelids flutter; one huge hand curls gently; a soft gold line wakes in his heart.", 1600, 8, 4, False, "SFX-CHAR-012-wake", "None", "Static stirred pose with lit lobe rings."),
    ("wake", "Both heart lobes fill", "Odo opens his warm eyes slowly, sits up one careful hand at a time and smiles when the ground does not shake.", 2200, 10, 5, False, "SFX-CHAR-012-wake", "HAP-003", "Static awake pose; eyes open and caption reads the wake line."),
    ("heart-glow", "RST-005 plays", "The heart-shaped spring blooms gold-coral; nearby Siphon Roots relax; soft warm light spreads across his moss.", 1800, 8, 4, False, "SFX-CHAR-013-heart", "HAP-003", "Static glowing heart pose with caption."),
    ("lift", "Odo lifts the archive door in RST-006", "Odo places both hands under the fallen door and raises it in one slow, smooth arc without shaking the frame.", 2400, 10, 5, False, "SFX-WORLD-006", "HAP-003", "Static raised-door result overlay; no lift motion."),
    ("happy", "Odo watches Pogo's plan work", "Odo's eyes curve; he gives a tiny thumbs-up with one huge rounded hand.", 800, 6, 3, False, "SFX-CHAR-013-heart", "HAP-002", "Static thumbs-up pose."),
], "LVL-03-02, SCR-STORY-01, SCR-RESTORE-01, SCR-JOURNAL-01")

char_rows("ANM-CH-005", "Fen", 320, 384, [
    ("tinker-idle", "Fen working at his loft bench", "Fen taps a small gear with a wrench; his satchel springs bounce; goggles glint.", 1800, 8, 4, True, "SFX-CHAR-014-tinker", "None", "Static tinkering pose; no tapping."),
    ("greet", "Fen notices Pogo and the player enters the workshop", "Fen looks up, adjusts his thimble hat and waves with a surprised, pleased grin.", 800, 6, 3, False, "SFX-CHAR-015-speak", "None", "Static greeting pose."),
    ("soft-guilty", "Fen explains the engine got stuck on", "Fen's shoulders droop; he holds his satchel strap; eyes apologetic but kind.", 1000, 6, 3, False, "SFX-CHAR-004-soft", "None", "Static soft pose; text carries the story."),
    ("machine-hope", "Fen's machine wakes in RST-007", "Fen's goggles catch warm light; he turns toward the humming bellows with a hopeful smile.", 1100, 6, 3, False, "SFX-WORLD-007", "None", "Static hopeful pose plus machine overlay."),
    ("proud", "Fen agrees to finish the Greatest Launch", "Fen straightens his thimble hat, plants both hands on his hips and nods firmly.", 800, 6, 3, False, "SFX-CHAR-015-speak", "None", "Static proud pose."),
    ("cheer", "Finale launches in RST-008", "Fen throws both arms up, satchel springs open and tiny gears bounce out as he laughs.", 1000, 8, 4, False, "SFX-CHAR-016-cheer", "HAP-003", "Static arms-up pose with gear sparkles."),
], "LVL-04-01, SCR-STORY-01, SCR-RESTORE-01, SCR-JOURNAL-01")

# ------------------------------------------------------------------ UI, screens, buttons
UI_ROWS = [
    ("ANM-UI-001-screen-fade-in", "All screens", "Screen becomes active", "Full-screen cream-to-clear cross-fade over 240 ms; content settles with no zoom.", 240, "ease-out cubic", False, "UI overlay", "New screen request cancels and starts the next fade from current alpha; final state is fully visible.", "Instant cut; no fade.", "None", "None", "P1", 1024, 576, 6, 3, "SCR-SPLASH-01..SCR-DREAMKEEPER-01"),
    ("ANM-UI-002-screen-fade-out", "All screens", "Screen exit begins", "Content clears to the deep teal backdrop over 180 ms; no motion of controls.", 180, "ease-in cubic", False, "UI overlay", "Cancel returns to full visibility within 100 ms; no dead-end alpha.", "Instant cut.", "None", "None", "P1", 1024, 576, 4, 2, "SCR-SPLASH-01..SCR-DREAMKEEPER-01"),
    ("ANM-UI-003-panel-open", "Panels, modal, toast, Hint, Pause", "Overlay opens", "Panel rises 12 px and fades from 0 to 100% over 220 ms with a soft shadow grow; backdrop dims to 45% deep teal.", 220, "ease-out back", False, "UI", "Close wins; panel returns from current position to closed in 120 ms.", "Instant open at final position with backdrop; no rise.", "SFX-UI-004", "None", "P1", 1024, 576, 6, 3, "SCR-PAUSE-01, SCR-HINT-01, SCR-SETTINGS-01, SCR-JOURNAL-01"),
    ("ANM-UI-004-panel-close", "Panels and modal", "Overlay closes", "Panel drops 8 px and fades over 160 ms; backdrop clears.", 160, "ease-in cubic", False, "UI", "Reopen cancels and starts open; focus returns to invoker after close.", "Instant close.", "SFX-UI-002", "None", "P1", 1024, 576, 4, 2, "SCR-PAUSE-01, SCR-HINT-01, SCR-SETTINGS-01"),
    ("ANM-UI-005-toast-in", "Toasts", "Progress saved or neutral notice", "Toast slides up 16 px and fades in over 180 ms; stays 1800 ms then auto-dismisses.", 180, "ease-out cubic", False, "UI", "New toast replaces text in place without stacking beyond 2; close by click.", "Static toast appears for 2000 ms with no slide.", "SFX-UI-004", "None", "P2", 512, 128, 4, 2, "SCR-SOLVED-01, SCR-RESTORE-01, SCR-SETTINGS-01"),
    ("ANM-UI-006-toast-out", "Toasts", "Toast auto-dismiss or click-close", "Toast fades and drops 8 px over 160 ms.", 160, "ease-in cubic", False, "UI", "Hover pauses auto-dismiss; click dismisses immediately.", "Instant dismiss.", "None", "None", "P3", 512, 128, 4, 2, "SCR-SOLVED-01, SCR-RESTORE-01"),
    ("ANM-UI-007-card-open", "Level intro, story card, journal entry", "Card opens", "Card rises 18 px and fades in over 260 ms; text fades 60 ms later; no spin.", 260, "ease-out back", False, "UI", "Skip or back closes immediately from current state.", "Instant card with text.", "SFX-UI-004", "None", "P1", 1024, 576, 6, 3, "SCR-LEVEL-INTRO-01, SCR-STORY-01, SCR-SOLVED-01"),
    ("ANM-UI-008-card-close", "Cards and popups", "Card closes", "Card fades and drops 10 px over 180 ms.", 180, "ease-in cubic", False, "UI", "New card request cancels close and opens; no stale focus.", "Instant close.", "SFX-UI-002", "None", "P2", 1024, 576, 4, 2, "SCR-LEVEL-INTRO-01, SCR-STORY-01, SCR-HINT-01"),
    ("ANM-UI-009-story-in", "Story overlay", "Story beat begins", "Portrait slides 16 px from its side and fades in over 240 ms; dialogue frame rises 10 px; text appears as captions.", 240, "ease-out cubic", False, "UI", "Skip cuts both to final positions; text remains for the frame.", "Instant portrait and text; no slide.", "SFX-UI-005", "None", "P1", 1024, 576, 6, 3, "SCR-STORY-01"),
    ("ANM-UI-010-story-out", "Story overlay", "Story beat dismissed", "Portrait and frame fade over 180 ms; world resumes without camera jump.", 180, "ease-in cubic", False, "UI", "Advance to next beat cancels out and plays in.", "Instant dismiss.", "SFX-UI-013", "None", "P1", 1024, 576, 4, 2, "SCR-STORY-01"),
    ("ANM-UI-011-restoration-letterbox", "Restoration overlay", "RST-* begins", "Soft cream letterbox bars close 8% from top and bottom over 420 ms; no black flash.", 420, "ease-in-out sine", False, "UI overlay", "Skip jumps to final restored overlay; bars open within 160 ms.", "Static 8% cream letterbox bars; no closing motion.", "SFX-UI-009", "None", "P1", 1024, 576, 6, 3, "SCR-RESTORE-01"),
    ("ANM-UI-012-pause-in", "Pause overlay", "Pause opens", "World dims and slightly desaturates over 200 ms; panel rises 12 px; music ducks -8 dB.", 200, "ease-out cubic", False, "UI + world overlay", "Resume closes in 160 ms; state restored.", "Static dim and panel; no rise.", "SFX-UI-012", "None", "P1", 1024, 576, 4, 2, "SCR-PAUSE-01"),
    ("ANM-UI-013-hint-open", "Hint panel", "Hint requested", "Hint button presses, panel opens over 220 ms and the target marker fades in over 180 ms; no auto-apply.", 220, "ease-out cubic", False, "UI + world marker", "Close restores gameplay focus; hint text remains deterministic from canonical data.", "Static panel and marker; no motion.", "SFX-UI-003", "None", "P1", 1024, 576, 6, 3, "SCR-HINT-01"),
    ("ANM-UI-014-recoil-in", "Recoil card", "Auto-recall, stuck reset or manual Reset", "A calm teal-and-cream cushion swirl gathers Pogo over 260 ms; Recoil card fades in; Retry is focused; no harsh flash or buzzer.", 260, "ease-out cubic", False, "UI + VFX", "Retry fires immediately after 300 ms debounce; card closes in 120 ms.", "Static cushion icon, card and Retry focus; no swirl.", "SFX-GP-030", "None", "P0", 1024, 576, 6, 3, "SCR-RECOIL-01"),
    ("ANM-UI-015-solved-sequence", "Solved card", "Goal becomes complete", "0 ms freeze 60 ms; 60 ms level landmark glows (step 4); 120 ms quiet dip; 320 ms payoff chord begins; 360 ms card rises and Spark 1 fills; 700 ms stats count up; 900 ms Spark 2/3 fill; 1200 ms character cheer at world edge; 1500 ms Continue and Map buttons appear; 1800 ms settled.", 1800, "ease-out back", False, "UI + world + VFX + audio", "Skip/Continue jumps to settled card; saved result is never changed by animation.", "Static solved card with Spark states and stats visible immediately; no count-up, confetti or card rise.", "SFX-WIN-001", "HAP-003", "P0", 1024, 576, 8, 4, "SCR-SOLVED-01"),
    ("ANM-UI-016-journal-page-turn", "Dream Journal", "Page or cast tab changes", "Book page slides 24 px and cross-fades over 420 ms with a soft paper curl shadow.", 420, "ease-in-out sine", False, "UI", "Rapid tab input cancels and lands on the latest tab.", "Instant page swap.", "SFX-UI-008", "None", "P2", 1024, 576, 6, 3, "SCR-JOURNAL-01"),
    ("ANM-UI-017-tab-switch", "Tabs", "Tab selected", "Underline slides over 180 ms; selected tab lifts 4 px with gold check notch.", 180, "ease-out cubic", False, "UI", "Next tab input retargets from current underline position.", "Instant selected tab and underline.", "SFX-UI-008", "None", "P2", 512, 128, 4, 2, "SCR-SETTINGS-01, SCR-JOURNAL-01, SCR-MAP-01"),
    ("ANM-UI-018-map-path-draw", "Dream Map", "Chapter node completed or Map opens", "Gold launch-path dots draw between medallions at 60 px/s over 600 ms; dots remain as static path.", 600, "ease-in-out sine", False, "UI", "Map close cancels; reopening shows the full saved path immediately.", "Static full path appear; no draw.", "SFX-UI-004", "None", "P2", 1024, 576, 6, 3, "SCR-MAP-01"),
    ("ANM-UI-019-map-node-unlock", "Dream Map level medallion", "Level becomes available", "Medallion hops 6 px, the launch-arc icon opens and a gold ring expands once; no confetti.", 520, "ease-out back", False, "UI", "Selecting node cancels hop; selected state wins.", "Static available medallion with ring.", "SFX-UI-004", "HAP-001", "P2", 512, 512, 6, 3, "SCR-MAP-01"),
    ("ANM-UI-020-chapter-banner-unfurl", "Dream Map chapter banner", "Chapter becomes visible", "Banner ribbon unrolls from 40% to 100% width over 520 ms; brass caps settle.", 520, "ease-out back", False, "UI", "Map close snaps banner to open; no repeat on back.", "Static banner at full width.", "SFX-UI-004", "None", "P3", 1024, 256, 6, 3, "SCR-MAP-01"),
    ("ANM-UI-021-save-check-pulse", "Progress saved toast", "Save succeeds", "Check icon draws once and gives a 6% pulse; no repeated blinking.", 320, "ease-out cubic", False, "UI", "New save replaces icon text without replaying more than one pulse.", "Static check icon.", "SFX-UI-004", "None", "P2", 256, 256, 4, 2, "SCR-SOLVED-01, SCR-RESTORE-01, SCR-SETTINGS-01"),
    ("ANM-UI-022-loading-spinner-loop", "Loading emblem", "Boot or level load", "Brass spring spiral turns 360 degrees over 1200 ms with three cream dots orbiting.", 1200, "linear", True, "UI", "Load end fades spinner 120 ms into content; loop never blocks input.", "Static three-dot emblem; no rotation.", "None", "None", "P3", 256, 256, 12, 4, "SCR-SPLASH-01, SCR-LEVEL-INTRO-01"),
    ("ANM-UI-023-focus-ring-pulse", "Focused interactive element", "Keyboard or gamepad focus", "Focus ring breathes opacity 80-100% with a 2 px scale pulse every 1600 ms; ring remains visible.", 1600, "ease-in-out sine", True, "UI", "Focus leaves: ring disappears in 80 ms; no stuck focus.", "Static 3 px #0E3B3D + 3 px #FFD166 focus ring; no pulse.", "None", "None", "P1", 256, 256, 8, 4, "SCR-MENU-01..SCR-DREAMKEEPER-01"),
    ("ANM-UI-024-charge-meter-fill", "Charge meter", "Stored CU changes", "Segmented fill updates in 10 ms steps; at 100 CU the frame gives one soft gold pulse.", 120, "linear", False, "UI", "Release or cancel immediately reflects the real stored CU; meter never lags the domain.", "Static fill and numeric/pip update.", "SFX-GP-002", "None", "P0", 384, 160, 4, 2, "SCR-GAME-01, SCR-TUTORIAL-01"),
    ("ANM-UI-025-spark-badge-fill-1", "Spark badge 1", "Goal completes", "Spark 1 draws from outline to gold star with a check notch over 260 ms and a 4% pop.", 260, "ease-out back", False, "UI", "Card close keeps completed badge; no replay unless a new run occurs.", "Static filled Spark 1.", "SFX-UI-011", "HAP-002", "P1", 192, 192, 6, 3, "SCR-SOLVED-01, SCR-MAP-01"),
    ("ANM-UI-026-spark-badge-fill-2", "Spark badge 2", "Zero-Reset condition confirmed", "Spark 2 fills over 260 ms with a small leaf ring.", 260, "ease-out back", False, "UI", "Card close keeps completed badge.", "Static filled Spark 2.", "SFX-UI-011", "HAP-002", "P1", 192, 192, 6, 3, "SCR-SOLVED-01, SCR-MAP-01"),
    ("ANM-UI-027-spark-badge-fill-3", "Spark badge 3", "Par-launch condition confirmed", "Spark 3 fills over 300 ms with a gold-mint ring and tiny star sparks.", 300, "ease-out back", False, "UI", "Card close keeps completed badge.", "Static filled Spark 3.", "SFX-UI-011", "HAP-002", "P1", 192, 192, 6, 3, "SCR-SOLVED-01, SCR-MAP-01"),
    ("ANM-UI-028-title-float", "Main menu emblem", "Main Menu idle", "Pogo emblem bobs 4 px and the gold launch arc shimmer travels once per loop; 3200 ms seamless loop.", 3200, "ease-in-out sine", True, "UI", "Open popup or focus mode: pause at current phase; resume from same phase.", "Static emblem; no bob.", "None", "None", "P3", 512, 512, 8, 4, "SCR-MENU-01"),
    ("ANM-UI-029-dreamkeeper-reveal", "Dreamkeeper screen", "All 48 Sparks earned", "Badge medallion lifts 10 px, 48 small ring dots light in a gentle sweep and the title settles; no full-screen flash.", 1400, "ease-out cubic", False, "UI + VFX", "Back skips to final badge; state persists.", "Static earned badge and title with all dots lit.", "SFX-WIN-003", "HAP-003", "P2", 1024, 576, 8, 4, "SCR-DREAMKEEPER-01"),
    ("ANM-UI-030-menu-button-stagger", "Main menu buttons", "Main Menu opens", "Three primary buttons fade up 8 px with 60 ms stagger over 360 ms; focus starts on Continue/New Journey.", 360, "ease-out cubic", False, "UI", "Input before end focuses immediately; no delay to activation.", "Instant buttons; no stagger.", "None", "None", "P3", 1024, 576, 6, 3, "SCR-MENU-01"),
    ("ANM-UI-031-toggle-on", "Toggle switch", "Toggle set to On", "Knob slides 48 px right over 140 ms with a slight spring; check glyph fades in; label updates.", 140, "ease-out back", False, "UI", "Rapid toggles retarget from current knob position.", "Instant On state with check glyph.", "SFX-UI-006", "None", "P2", 256, 128, 4, 2, "SCR-SETTINGS-01"),
    ("ANM-UI-032-toggle-off", "Toggle switch", "Toggle set to Off", "Knob slides 48 px left over 140 ms; cross/off glyph fades in; label updates.", 140, "ease-out back", False, "UI", "Rapid toggles retarget from current knob position.", "Instant Off state with cross glyph.", "SFX-UI-006", "None", "P2", 256, 128, 4, 2, "SCR-SETTINGS-01"),
    ("ANM-UI-033-slider-thumb-drag", "Slider thumb", "Slider value changes", "Thumb follows input in 10 ms updates; value bubble and tick snap appear without overshoot.", 80, "linear", False, "UI", "Release settles thumb at exact quantized value; focus remains.", "Instant thumb and value updates.", "SFX-UI-007", "None", "P2", 128, 128, 3, 3, "SCR-SETTINGS-01"),
    ("ANM-UI-034-hint-tier-change", "Hint tier pills", "Hint tier advances", "Next tier pill lights over 160 ms; previous pill stays filled so progress reads as cumulative.", 160, "ease-out cubic", False, "UI", "Rapid presses step once per 250 ms; text updates with tier.", "Instant tier text and filled pills.", "SFX-UI-003", "None", "P2", 512, 128, 4, 2, "SCR-HINT-01"),
    ("ANM-UI-035-map-avatar-move", "Dream Map Pogo marker", "Selected level changes", "Pogo medallion hops along the gold path to the selected node over 300 ms and lands with a small squash.", 300, "ease-in-out sine", False, "UI", "New selection retargets; final position always matches selected level.", "Instant marker jump to selected node.", "SFX-UI-004", "HAP-001", "P2", 512, 512, 6, 3, "SCR-MAP-01"),
    ("ANM-UI-036-new-chapter-reveal", "Dream Map next chapter", "Chapter unlock condition met", "Next chapter backdrop fades in from soft parchment reveal over 600 ms; no zoom.", 600, "ease-out cubic", False, "UI + background", "Back or node select cuts reveal to final chapter; saved state already unlocked.", "Static next chapter shown; no reveal.", "SFX-UI-004", "HAP-002", "P2", 1024, 576, 6, 3, "SCR-MAP-01"),
    ("ANM-UI-037-credits-scroll", "Credits scroll", "Credits screen opened or resumed", "Credit column scrolls upward through a masked viewport over 60 s, holding 1.5 s on the licence section; any focus or manual scroll input pauses/resumes from the same offset; auto loop restarts at the top on reopen.", 60000, "linear", True, "UI scroll mask", "Back exits immediately; manual scroll or focus pauses auto-scroll; end state holds at bottom with Back focused.", "Static scrollable credits page; no auto movement; manual arrow/wheel scroll only.", "None", "None", "P3", 1024, 576, 4, 2, "SCR-CREDITS-01"),
]
for r in UI_ROWS:
    add(A(r[0], "ui", r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], r[10], r[11], r[12], r[13], r[14], r[15], r[16], r[17]))

# Button state animations (mandatory state set; exact bevel travel: primary 8 px, secondary 6 px, icon 6 px)
BUTTON_SETS = [
    ("ANM-BTN-001", "Primary button", 8, [
        ("idle", "Button at rest", "Subtle ambient highlight drifts 1 px across the coral face over a 2800 ms loop; body stays still.", 2800, True, "None", "None"),
        ("hover", "Mouse hover", "Button lifts 2 px; highlight rises 8%; shadow grows 1 px; returns on leave.", 120, False, "SFX-GP-001", "None"),
        ("focus", "Keyboard or gamepad focus", "Deep-teal-and-gold focus ring fades in over 100 ms; button does not move; focus ring pulse loop takes over.", 100, False, "None", "None"),
        ("press", "Press begins (pointer down or confirm)", "Button translates down by its 8 px bevel in 60 ms; shadow shrinks to 2 px; highlight dims 10%.", 60, False, "SFX-UI-001", "HAP-001"),
        ("release", "Press released", "Button springs back up 8 px plus <=2 px overshoot in 160 ms; shadow returns; action fires once.", 160, False, "SFX-UI-001", "None"),
        ("disabled", "Action unavailable", "Button desaturates to warm grey, loses highlight and shadow, shows a small lock notch; pressing does nothing and gives a soft locked cue.", 120, False, "SFX-UI-010", "None"),
        ("locked", "Locked level or gated action", "Button does a single 2 px horizontal wiggle and shows a lock icon; tooltip explains the unlock condition.", 180, False, "SFX-UI-010", "None"),
        ("success", "Action succeeded", "Button gives one warm rim flash and a check badge; never loops.", 220, False, "SFX-UI-004", "HAP-001"),
        ("error", "Action rejected", "Button shakes 2 px twice with a soft coral rim; error text appears; never harsh.", 200, False, "SFX-UI-015", "None"),
    ]),
    ("ANM-BTN-002", "Secondary button", 6, [
        ("idle", "Button at rest", "Ambient cream highlight drifts 1 px over a 3000 ms loop.", 3000, True, "None", "None"),
        ("hover", "Mouse hover", "Button lifts 2 px and brightens 8%; shadow grows 1 px.", 120, False, "SFX-GP-001", "None"),
        ("focus", "Keyboard or gamepad focus", "Deep-teal-and-gold focus ring fades in over 100 ms; no movement.", 100, False, "None", "None"),
        ("press", "Press begins", "Button translates down 6 px in 60 ms; shadow shrinks; highlight dims.", 60, False, "SFX-UI-001", "HAP-001"),
        ("release", "Press released", "Button springs up 6 px plus <=2 px overshoot in 150 ms; action fires once.", 150, False, "SFX-UI-001", "None"),
        ("disabled", "Action unavailable", "Desaturates and loses depth; lock notch; no press travel.", 120, False, "SFX-UI-010", "None"),
        ("error", "Action rejected", "Soft 2 px double shake and coral rim; no harsh flash.", 200, False, "SFX-UI-015", "None"),
    ]),
    ("ANM-BTN-003", "Icon button", 6, [
        ("idle", "Button at rest", "Brass rim highlight drifts 1 px over a 2600 ms loop.", 2600, True, "None", "None"),
        ("hover", "Mouse hover", "Icon button lifts 2 px and brightens 8%.", 120, False, "SFX-GP-001", "None"),
        ("focus", "Keyboard or gamepad focus", "Deep-teal-and-gold focus ring fades in over 100 ms.", 100, False, "None", "None"),
        ("press", "Press begins", "Button translates down 6 px in 60 ms; icon darkens 8%.", 60, False, "SFX-UI-001", "HAP-001"),
        ("release", "Press released", "Button springs up 6 px with <=2 px overshoot in 150 ms; action fires once.", 150, False, "SFX-UI-001", "None"),
        ("disabled", "Action unavailable", "Desaturates, lock notch, no press travel.", 120, False, "SFX-UI-010", "None"),
    ]),
]
for prefix, target, travel, states in BUTTON_SETS:
    for suffix, trig, desc, dur, loop, sound, haptic in states:
        add(A(f"{prefix}-{suffix}", "ui", target, trig, desc, dur, "ease-out back" if not loop else "ease-in-out sine", loop,
              "UI", "Release/close/new press retargets from the current transform; end state always matches the real button state.",
              "Instant state swap; retain colour, outline, icon and label changes; no translate, shadow travel or wiggle.", sound, haptic,
              "P0" if suffix in ("press", "release") else "P2", 256, 128, 6 if not loop else 4, 3 if not loop else 2,
              "All buttons on SCR-SPLASH-01..SCR-DREAMKEEPER-01"))

# ------------------------------------------------------------------ gameplay objects
GP_ROWS = [
    ("ANM-GP-001-perch-idle", "Start / End Perch", "Pogo is anchored on the perch", "Start pad chevrons breathe 2%; End Blossom petals sway 1 degree and its gold centre glows softly.", 2200, True, "None", "None", "P2", 256, 160, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-002-end-bloom", "End Blossom", "Goal becomes ready", "Five petals open outward 8%, gold centre blooms and a soft ring rises once.", 520, False, "SFX-GP-019", "HAP-002", "P1", 256, 160, 6, 3, "SCR-GAME-01, SCR-SOLVED-01"),
    ("ANM-GP-003-moss-idle", "Bounce Moss pad", "On screen", "Moss domes breathe 2% and cream chevrons shimmer gently.", 2600, True, "None", "None", "P3", 320, 160, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-004-moss-squash", "Bounce Moss pad", "Pogo or body bounces", "Pad flattens 18% along the contact normal and springs back with two small leaf sparks.", 240, False, "SFX-GP-006", "HAP-001", "P1", 320, 160, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-005-cloud-idle", "Cloud Puff pad", "On screen", "Cloud lobes drift 2 px in a slow breathing loop; up-arrow motif glows 4%.", 2400, True, "None", "None", "P3", 320, 160, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-006-cloud-poof", "Cloud Puff pad", "Pogo or body bounces", "Lobes stretch upward 14% and release three tiny cream puffs with a soft +2 lift sparkle.", 280, False, "SFX-GP-007", "HAP-001", "P1", 320, 160, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-007-amber-idle", "Still Amber pad", "On screen", "Honey surface glows slowly; honeycomb lines shimmer one step.", 3000, True, "None", "None", "P3", 320, 160, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-008-amber-catch", "Still Amber pad", "Pogo lands on Amber", "Amber dimples 12% like soft honey and ripples outward; a small anchor glyph settles above Pogo.", 280, False, "SFX-GP-008", "HAP-001", "P1", 320, 160, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-009-gel-idle", "Resonant Gel ramp", "On screen", "Violet jelly surface sends one slow ripple band along its slope.", 2200, True, "None", "None", "P3", 384, 224, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-010-gel-ripple", "Resonant Gel ramp", "Pogo bounces on gel", "Ramp flexes 12% and sends two bright ripple rings along the normal with a tiny violet sparkle.", 300, False, "SFX-GP-009", "HAP-001", "P1", 384, 224, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-011-membrane-dormant", "Dream Membrane pad", "Pad dormant", "Translucent outline breathes 2% opacity; closed-eye motif remains still; passing objects receive no collision.", 3000, True, "None", "None", "P3", 384, 192, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-012-membrane-activate", "Dream Membrane pad", "Relay Channel wakes it", "Dormant outline fills with violet-sky glow; eye motif opens; four launch chevrons pop in sequence; pad lightly flexes once.", 520, False, "SFX-GP-025", "HAP-002", "P1", 384, 192, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-013-membrane-bounce", "Dream Membrane pad", "Pogo bounces on active pad", "Pad stretches 18% along its normal and releases a bright launch fan of six sky-gold petals; +6.0 m/s boost reads as a ring burst.", 360, False, "SFX-GP-010", "HAP-002", "P1", 384, 192, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-014-port-idle", "Energy Port", "Port on screen and not full", "Glass centre breathes 2%; empty buffer ring rotates one notch per 3 seconds.", 3000, True, "None", "None", "P3", 256, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-015-port-fill", "Energy Port", "Pogo transfers CU", "Each 10 CU segment lights in 90 ms; a small amber tick rises from the contact perch into the port; no screen flash.", 90, False, "SFX-GP-018", "HAP-001", "P1", 256, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-016-port-full", "Energy Port", "Port reaches required CU", "Fill ring closes into a gold check-medallion; glass centre blooms softly; linked target preview pulses once.", 560, False, "SFX-GP-019", "HAP-002", "P1", 256, 256, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-017-relay-idle", "Relay Switch", "Relay armed", "Channel symbol (triangle/star/circle) glows gently; bud petals breathe 1 degree.", 2400, True, "None", "None", "P3", 256, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-018-relay-pulse-A", "Relay Channel A", "Channel A fires", "Coral triangle pulse ring expands from relay; thin coral lines run to every Channel A receiver.", 360, False, "SFX-GP-011", "HAP-002", "P0", 384, 384, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-019-relay-pulse-B", "Relay Channel B", "Channel B fires", "Violet star pulse ring expands from relay; thin violet lines run to every Channel B receiver.", 360, False, "SFX-GP-012", "HAP-002", "P0", 384, 384, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-020-relay-pulse-C", "Relay Channel C", "Channel C fires", "Teal circle pulse ring expands from relay; thin teal lines run to every Channel C receiver.", 360, False, "SFX-GP-013", "HAP-002", "P0", 384, 384, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-021-relay-spent", "Relay Switch", "Channel already active", "Bud closes gently to a spent cream-grey shape with check notch; no second pulse fires.", 240, False, "SFX-GP-014", "None", "P2", 256, 256, 4, 2, "SCR-GAME-01"),
    ("ANM-GP-022-launcher-fire", "Relay Launcher", "Linked body launches", "Brass coil compresses then releases upward; cradle cup tips toward the launch vector; channel badge flashes once.", 340, False, "SFX-GP-022", "HAP-002", "P0", 320, 224, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-023-socket-place", "Setter Socket", "Pocket Spring placed", "Spring drops into mount, compresses 20%, springs to full height in 220 ms; arrow lights cream-gold.", 220, False, "SFX-GP-015", "HAP-001", "P1", 256, 160, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-024-spring-bounce", "Setter Socket + Pocket Spring", "Pogo or body lands on placed spring", "Spring compresses 25% along its fixed arrow and releases; a ring marks the outgoing vector.", 260, False, "SFX-GP-017", "HAP-002", "P0", 256, 192, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-025-cradle-lock", "Impact Cradle", "Matching flying body enters", "Cradle cup closes around the parcel, check-seal lights and four gold sparks pop; body locks with no further bounce.", 380, False, "SFX-GP-021", "HAP-002", "P0", 256, 192, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-026-body-fly", "Movable Parcel", "Launched by relay or socket", "Parcel spins gently around its travel axis (max 90 degrees per second) with a short channel-coloured trail; no face or panic expression.", 420, True, "None", "None", "P2", 256, 256, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-027-siphon-active", "Siphon Root", "Field active", "Violet spiral wisps curl inward around the ring; the root's glass bulb dims; charge meter in the ring shows a lock glyph.", 1800, True, "SFX-GP-023", "None", "P1", 320, 320, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-028-siphon-off", "Siphon Root", "Linked relay fires", "Spiral wisps release outward and vanish; briar tips relax; bulb warms; lock glyph unlocks with a check.", 460, False, "SFX-GP-024", "HAP-002", "P1", 320, 320, 6, 3, "SCR-GAME-01"),
    ("ANM-GP-029-gate-open", "Launch Gate", "Linked port fills or channel fires", "Wooden leaf slides down into the floor socket in 380 ms with a soft brass click; check notch lights.", 380, False, "SFX-GP-025", "HAP-002", "P0", 256, 384, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-030-bridge-extend", "Dream Bridge", "Relay Channel B fires", "Vine bridge unrolls across its span in 560 ms with a gentle bounce; cream blossoms open in sequence.", 560, False, "SFX-GP-026", "HAP-002", "P1", 512, 160, 8, 4, "SCR-GAME-01"),
    ("ANM-GP-031-bell-ring", "Waking Bell", "Bell Clapper locks", "Bell swings 8 degrees twice; golden ring arcs expand once; clapper rebounds gently; no loud alarm.", 900, False, "SFX-GP-027", "HAP-002", "P1", 384, 448, 10, 5, "SCR-GAME-01, SCR-RESTORE-01"),
    ("ANM-GP-032-engine-wake", "Spring Engine", "Spring Engine fills 300 CU", "Heart coil rotates a quarter turn; three ring segments light in sequence; glass core opens like a flower; dream petals lift.", 2200, False, "SFX-GP-028", "HAP-003", "P0", 768, 640, 12, 4, "SCR-GAME-01, SCR-RESTORE-01"),
    ("ANM-GP-033-dream-launch-arc", "Dream Launch (Pip/Sprig/Odo)", "Dream port fills", "The creature's spring releases; a smooth golden ribbon arc travels to the dream destination over 1200-1800 ms; the destination blooms on arrival; never fails.", 1400, False, "SFX-GP-020", "HAP-002", "P0", 768, 512, 10, 5, "LVL-02-01, LVL-02-03, LVL-03-02, SCR-RESTORE-01"),
]
for r in GP_ROWS:
    add(A(r[0], "gameplay", r[1], r[2], r[3], r[4], "ease-in-out sine" if r[5] else "ease-out back", r[5],
          "sprite/particles", "Retarget from the current visual state; domain state is never rolled back by an animation; no input block over 120 ms.",
          "Static state swap with icon, outline and text changes; no stretching, spinning, ripples or particles.", r[6], r[7], r[8], r[9], r[10], r[11], r[12], r[13]))

# ------------------------------------------------------------------ world restorations
WORLD_SPECS = [
    ("ANM-WORLD-001", "RST-001 The Waking Bell", "Six amber lamps light left to right; the Waking Bell rings twice with gold ring arcs; practice rails glow warm; tiny dust motes rise.", 1800, "SFX-WORLD-001"),
    ("ANM-WORLD-002", "RST-002 Pip's Flight", "Pip glides into the Cloud Nest, opens her wings wide and star blossoms bloom around the nest in a soft ring.", 1800, "SFX-WORLD-002"),
    ("ANM-WORLD-003", "RST-003 Bridge Tree", "Sprig's seed sends roots across one island and branches across the gap; the trunk rises; leaves and coral blossoms unfurl in sequence.", 2400, "SFX-WORLD-003"),
    ("ANM-WORLD-004", "RST-004 Island Clockwork", "Brass gears turn under both floating islands; membrane garden veins light violet-sky; a gold rhythm ring links the two islands.", 2200, "SFX-WORLD-004"),
    ("ANM-WORLD-005", "RST-005 Heart Awakened", "Odo opens his eyes; his heart spring blooms gold-coral; nearby Siphon Roots relax and their wisps fade; warm light spreads.", 2200, "SFX-WORLD-005"),
    ("ANM-WORLD-006", "RST-006 Archive Gate", "Odo lifts the fallen archive door in one slow arc; rows of amber dream-lanterns light behind it; a stair of gold light rises.", 2400, "SFX-WORLD-006"),
    ("ANM-WORLD-007", "RST-007 Tinker's Machine", "Fen's loft lamps warm; brass bellows breathe; gears spin; the little workshop machine glows in tune with the engine.", 2200, "SFX-WORLD-007"),
    ("ANM-WORLD-008", "RST-008 The Greatest Launch", "The Spring Engine opens like a golden flower; dream-light arcs to every island; islands rise; petals and tiny stars fill the dawn sky without a full-screen flash.", 3600, "SFX-WORLD-008"),
]
for id, name, desc, dur, sound in WORLD_SPECS:
    add(A(id, "world", name, "Milestone triggered after the mapped level closes", desc, dur, "ease-in-out sine", False,
          "background/overlay + particles + UI", "Skip snaps to the final restored overlay; restoration state is saved before animation starts.",
          "Static before/after overlay swap with caption and Restored stamp; no petals, sweep, bloom or halo growth.", sound,
          "HAP-003" if id in ("ANM-WORLD-001", "ANM-WORLD-003", "ANM-WORLD-005", "ANM-WORLD-008") else "None",
          "P1", 960, 540, 8, 4, "SCR-RESTORE-01, SCR-MAP-01, SCR-DREAMKEEPER-01"))

# ------------------------------------------------------------------ ambient background/foreground loops
BG_META = {
    "C1": {
        "FAR": ("Spring Workshop far twilight windows with cloud bands and floating brass springs.", "cloud bands drift right at 4 px/s; distant springs bob 2 px.", 16000),
        "MID": ("Spring Workshop brass arches, hanging coil lamps and warm window glow.", "lamp glow breathes 2%; hanging springs sway 1 degree.", 14000),
        "NEAR": ("Spring Workshop wooden-and-cream terraces, elastic arches and riveted shelves.", "tiny dust motes drift down; lamp wires sway 1 degree.", 13000),
        "FG": ("Spring Workshop foreground spiral springs and golden dust motes at the corners.", "motes drift slowly; springs sway 1 degree; covers under 10% of edges.", 13000),
    },
    "C2": {
        "FAR": ("Floating Islands sky-blue morning, drifting islands and cream cloud streamers.", "clouds drift 5 px/s; islands bob 2 px.", 15000),
        "MID": ("Floating Islands garden terraces, vine bridges and tiny brass windmills.", "vines sway 2 degrees; windmill blades turn 1 degree per loop.", 14000),
        "NEAR": ("Floating Islands limestone ledges, mossy pads and garden beds.", "soft leaves sway 2 degrees; moss glints pulse slowly.", 12000),
        "FG": ("Floating Islands foreground leaf sprigs and cream-gold petals at lower corners.", "petals drift up-left; sprigs sway 2 degrees; covers under 10% of edges.", 12000),
    },
    "C3": {
        "FAR": ("Archive of Tomorrows deep vault, far lantern shelves and drifting dust haze.", "lantern glow pulses slowly; dust haze drifts.", 18000),
        "MID": ("Archive of Tomorrows dream-lantern shelves, brass heart ribs and hanging roots.", "lanterns sway 1 degree; amber glow breathes 2%.", 15000),
        "NEAR": ("Archive of Tomorrows slate-and-brass platforms, shelf ladders and dormant lanterns.", "tiny lanterns flicker softly; dust motes drift down.", 13000),
        "FG": ("Archive of Tomorrows foreground hanging lantern chains and warm motes at edges.", "motes drift up slowly; chains sway 1 degree; covers under 10% of edges.", 16000),
    },
    "C4": {
        "FAR": ("Spring Engine pre-dawn cloud sea, far island silhouettes and morning stars.", "cloud sea drifts 4 px/s; stars twinkle gently; islands bob 1 px.", 18000),
        "MID": ("Spring Engine colossal heart-coil, concentric rings and ivory dream threads.", "rings turn very slowly; dream threads drift; warm core breathes 2%.", 16000),
        "NEAR": ("Spring Engine terrace, brass gear balconies and mossy rails.", "gear shadows turn 1 degree per loop; petals drift upward.", 14000),
        "FG": ("Spring Engine foreground ivory petals and thin gold launch arcs at corners.", "petals drift upward slowly; arcs sway 1 degree; covers under 10% of edges.", 14000),
    },
}
for chapter, layers in BG_META.items():
    for layer, (desc, motion, dur) in layers.items():
        add(A(f"ANM-AMB-{chapter}-{layer}-LOOP", "background", f"{chapter} {layer} ambient overlay", "Chapter active with motion enabled",
              f"Ambient overlay for the {layer} layer: {desc} Motion: {motion}", dur, "linear", True, "parallax",
              "Pause on Pause, story, hint, Recoil, Journal or transition; resume from the same phase; unload on leaving chapter.",
              "Hide motion overlay; the base plate remains static.", "None", "None", "P2", 1024, 576, 4, 2,
              f"SCR-MAP-01, CHAP-{chapter[-1]}"))

# ------------------------------------------------------------------ camera and impact effects
add(
    A("ANM-CAM-001-aim-focus", "camera", "Aim framing", "Pogo begins aiming", "Camera eases 2% toward Pogo and reveals a soft warm vignette; preserves the full trajectory preview zone.", 260, "ease-out cubic", False, "camera/overlay", "Cancel returns to full frame in 180 ms; end state always full frame.", "Instant cut; no zoom or vignette motion.", "None", "None", "P1", 1024, 576, 4, 2, "SCR-GAME-01"),
    A("ANM-CAM-002-level-intro-push", "camera", "Level intro card", "Level intro opens", "A gentle 3% push-in on the level landmark behind the goal card; returns to play framing when the card closes.", 600, "ease-in-out sine", False, "camera/overlay", "Skip or close cuts to play framing in 120 ms.", "Static plate; no push-in.", "None", "None", "P3", 1024, 576, 4, 2, "SCR-LEVEL-INTRO-01"),
    A("ANM-CAM-003-parallax-drift", "camera", "Ambient dust overlay", "Gameplay active with motion enabled", "Sparse gold dust motes drift diagonally up-right at 5 px/s across the screen and loop seamlessly.", 14000, "linear", True, "overlay/particles", "Pause with Pause, story, hint, Recoil or Journal; resume from the same phase.", "Hide motes; no drift.", "None", "None", "P3", 1024, 576, 4, 2, "SCR-GAME-01, SCR-MAP-01"),
)

# ------------------------------------------------------------------ VFX and colour combo
VFX_ROWS = [
    ("ANM-VFX-001-step1", "Colour step 1 — Tick spark", "Valid aim tick, first transfer segment or small success", "Four amber rings (#FFD166 / #FFE8A3) expand from the contact point in a 36 px radius.", 120, "SFX-GP-001", "HAP-001", "P1"),
    ("ANM-VFX-002-step2", "Colour step 2 — Pop ring", "Elastic bounce, first cradle or port segment", "Eight-point sun-gold ring (#FFD166 / #FFE8A3) with six cream sparks pops at the object.", 180, "SFX-GP-006", "HAP-001", "P1"),
    ("ANM-VFX-003-step3", "Colour step 3 — Burst petals", "Two-link relay chain, port half-full or two-step combo", "Twelve orange-gold petals (#F2A93B / #FFD166) spiral once around the active object.", 260, "SFX-GP-011", "HAP-002", "P1"),
    ("ANM-VFX-004-step4", "Colour step 4 — Chain bloom", "Relay channel fires, cradle locks or membrane launches", "Coral-rose spiral ribbon (#F26B4E / #FFB199) with a petal ring and tiny mint sparks blooms behind the active object.", 360, "SFX-GP-012", "HAP-002", "P1"),
    ("ANM-VFX-005-step5", "Colour step 5 — Payoff burst", "Level solved", "Rose-gold full ring burst with 24 petals and a check-medallion halo (#FF8E7A / #FFD166 / #FFF3DF); element-local only, no full-screen flash.", 900, "SFX-WIN-001", "HAP-003", "P0"),
    ("ANM-VFX-006-step6", "Colour step 6 — Dream bloom", "Restoration milestone, finale or Dreamkeeper", "Wide dawn-gold and mint dream bloom with 36 rounded petals (#FFD166 / #8FE0C4 / #F5A18C); element-local glow around the restored landmark.", 1600, "SFX-WORLD-001", "HAP-003", "P1"),
    ("ANM-VFX-007-launch-streak", "Launch streak", "Pogo leaves a surface", "Coral-and-gold streak with three rounded speed lines follows Pogo for 220 ms and fades.", 220, "SFX-GP-004", "HAP-001", "P1"),
    ("ANM-VFX-008-charge-low", "Charge shimmer low", "Charge passes 25 CU", "A single ring of cream-gold lines curves inward around Pogo once per 600 ms loop.", 600, "SFX-GP-002", "None", "P3"),
    ("ANM-VFX-009-charge-full", "Charge shimmer full", "Charge reaches 100 CU", "A second brighter gold ring and four tiny sparks pulse once; meter frame glows.", 420, "SFX-GP-003", "HAP-001", "P1"),
    ("ANM-VFX-010-transfer-stream", "Transfer stream", "Pogo sends CU", "Three amber stream lines and tiny spring-coil bullets travel from Pogo to the port over 240 ms.", 240, "SFX-GP-018", "HAP-001", "P1"),
    ("ANM-VFX-011-relay-pulse-A", "Channel A pulse", "Channel A fires", "Coral triangle-marked ring expands 120 px from relay; thin coral lines trace receivers.", 360, "SFX-GP-011", "HAP-002", "P0"),
    ("ANM-VFX-012-relay-pulse-B", "Channel B pulse", "Channel B fires", "Violet star-marked ring expands 120 px from relay; thin violet lines trace receivers.", 360, "SFX-GP-012", "HAP-002", "P0"),
    ("ANM-VFX-013-relay-pulse-C", "Channel C pulse", "Channel C fires", "Teal circle-marked ring expands 120 px from relay; thin teal lines trace receivers.", 360, "SFX-GP-013", "HAP-002", "P0"),
    ("ANM-VFX-014-impact-moss", "Moss impact puff", "Bounce on Bounce Moss", "Three leaf-green chevrons pop outward along the contact normal with four tiny cream leaves.", 160, "SFX-GP-006", "HAP-001", "P2"),
    ("ANM-VFX-015-impact-cloud", "Cloud impact puff", "Bounce on Cloud Puff", "Three cream cloud puffs rise from the pad with a gold up-arrow sparkle.", 180, "SFX-GP-007", "HAP-001", "P2"),
    ("ANM-VFX-016-impact-amber", "Amber impact ripple", "Landing on Still Amber", "Honey-coloured ripple rings spread flat along the pad; small anchor glyph settles.", 180, "SFX-GP-008", "HAP-001", "P2"),
    ("ANM-VFX-017-impact-gel", "Gel impact rings", "Bounce on Resonant Gel", "Two violet ripple rings travel along the ramp normal; two sky bubbles rise.", 200, "SFX-GP-009", "HAP-001", "P2"),
    ("ANM-VFX-018-impact-membrane", "Membrane launch fan", "Bounce on active Dream Membrane", "Six sky-gold petals fan upward along the normal with a violet ring; strong but local.", 280, "SFX-GP-010", "HAP-002", "P1"),
    ("ANM-VFX-019-cradle-spark", "Cradle lock sparkle", "Cradle locks a body", "A cream star-check seal pops with four small gold sparks and a short brass ring.", 280, "SFX-GP-021", "HAP-002", "P1"),
    ("ANM-VFX-020-siphon-wisps", "Siphon wisps", "Siphon field active", "Soft violet spiral wisps curl inward around the ring, 40% opacity, never covering Pogo or HUD.", 1600, "SFX-GP-023", "None", "P2"),
    ("ANM-VFX-021-spark-burst", "Spark burst small", "Spark segment fills", "Three tiny gold star sparks and one cream ring pop at the meter or port.", 160, "SFX-UI-011", "HAP-001", "P2"),
    ("ANM-VFX-022-dream-petals", "Dream petals drift", "Dream launch or restoration accent", "Rounded ivory, gold and rose petals drift outward and fade over 900 ms; max 24 particles.", 900, "SFX-GP-020", "None", "P2"),
    ("ANM-VFX-023-slowmo-payoff", "Payoff slow motion", "Level solved final impact", "World time eases to 0.45x for 520 ms then returns to 1.0x; card timing remains world-independent.", 520, "None", "None", "P2"),
    ("ANM-VFX-024-hitstop-soft", "Soft hit-stop", "Relay channel or cradle lock", "World physics and animation pause for 35 ms on a chain milestone; input buffer continues.", 35, "None", "None", "P2"),
    ("ANM-VFX-025-camera-shake-soft", "Soft camera nudge", "Level solved or engine wake", "Camera nudges 3 px along the impact axis twice with decaying amplitude; never shakes HUD or text.", 180, "None", "None", "P2"),
]
for id, target, trigger, desc, dur, sound, haptic, prio in VFX_ROWS:
    reduced = "Static state swap plus icon/outline/text change; no expansion, petals, particles, slow motion, hit-stop or camera nudge."
    if id in ("ANM-VFX-023-slowmo-payoff", "ANM-VFX-024-hitstop-soft", "ANM-VFX-025-camera-shake-soft"):
        reduced = "Disabled entirely; time stays 1.0x, no pause, no camera nudge; state change is shown by outline and text."
    add(A(id, "vfx", target, trigger, desc, dur, "ease-out cubic", False, "VFX/particles",
          "Fade out in 100 ms on retarget; never blocks input; particle pool cap 220; physics unaffected.", reduced,
          sound, haptic, prio, 512, 512, 8, 4, "SCR-GAME-01, SCR-SOLVED-01, SCR-RESTORE-01"))

# ------------------------------------------------------------------ tutorial
TUT_ROWS = [
    ("ANM-TUT-001-hand-tap", "Tutorial hand", "Level 1 first prompt", "Hand taps a soft cream button target twice while a small ripple appears beneath the finger.", 900, "SFX-UI-003", "SCR-TUTORIAL-01", 256, 256, 6, 3),
    ("ANM-TUT-002-hand-hold", "Tutorial hand", "Compression prompt", "Hand holds steady; a small coil ring fills around the finger as the prompt says 'Hold'.", 1200, "SFX-GP-002", "SCR-TUTORIAL-01", 256, 256, 8, 4),
    ("ANM-TUT-003-hand-release", "Tutorial hand", "Launch prompt", "Hand lifts away from the button with a gentle upward arc; a small gold spark appears.", 600, "SFX-GP-004", "SCR-TUTORIAL-01", 256, 256, 6, 3),
    ("ANM-TUT-004-arrow-bounce", "Tutorial arrow", "Surface or target hint", "Dotted gold arrow curves from Pogo toward the highlighted target; arrowhead pulses twice.", 1600, "SFX-UI-003", "SCR-TUTORIAL-01", 384, 192, 8, 4),
    ("ANM-TUT-005-wrong-input-nudge", "Tutorial nudge badge", "Wrong input during tutorial", "No shake or buzz: a small cream badge with a rounded arrow shows the expected control for 1200 ms.", 1200, "SFX-UI-014", "SCR-TUTORIAL-01", 256, 192, 4, 2),
    ("ANM-TUT-006-skip-highlight", "Skip tutorial button", "Tutorial step shown", "Skip button gets one slow gold highlight pulse every 2400 ms; it never moves or nags.", 2400, "None", "SCR-TUTORIAL-01", 256, 128, 4, 2),
]
for id, target, trigger, desc, dur, sound, used, fw, fh, fr, cols in TUT_ROWS:
    add(A(id, "tutorial", target, trigger, desc, dur, "ease-in-out sine", id in ("ANM-TUT-002-hand-hold", "ANM-TUT-004-arrow-bounce", "ANM-TUT-006-skip-highlight"),
          "UI + world marker", "Skip hides all tutorial visuals immediately; tutorial flag updates; no stuck overlay.",
          "Static hand/arrow/badge/badge icon with text; no tapping, pulsing or drawing motion.", sound, "None", "P1", fw, fh, fr, cols, used))

# ------------------------------------------------------------------ SFX
def S(id, target, action, desc, variants, length_ms, pitch_range, priority, mix_group, sound_off, category, detail):
    return {"id": id, "target": target, "action": action, "desc": desc, "variants": variants,
            "length_ms": length_ms, "pitch_range": pitch_range, "priority": priority,
            "mix_group": mix_group, "sound_off": sound_off, "category": category, "detail": detail}


SFX = [
    # UI
    S("SFX-UI-001", "Menu and buttons", "Confirm / primary press", "Warm plucked marimba confirmation with a tiny brass bell tail.", ["v1", "v2", "v3"], 150, "C5 +0..+2%, ±2%", "High", "UI", "Button travels down and label flashes cream for 120 ms; focus stays visible.", "ui", "soft marimba pluck + tiny brass bell"),
    S("SFX-UI-002", "Panels and menus", "Back / close / cancel", "Gentle lower two-note wooden tap; neutral, never harsh.", ["v1", "v2"], 150, "A4->F4, ±2%", "High", "UI", "Panel closes over 160 ms; focus ring returns to the caller.", "ui", "rounded wooden knock + low marimba"),
    S("SFX-UI-003", "Hint and tutorial", "Hint open / tutorial pulse", "Two-note friendly celesta chime signalling help without judgment.", ["v1", "v2"], 190, "C5->E5", "Medium", "UI", "Hint panel opens; target ring appears and pulses twice or rests static in reduced motion.", "ui", "celesta two-note chime"),
    S("SFX-UI-004", "Cards, toasts and saves", "Card open, toast, save tick", "Small paper tick with one soft marimba note and quiet confirmation.", ["v1", "v2"], 120, "D5 +0..+2%", "Medium", "UI", "Card or toast appears; 'Progress saved' shows the check icon and text.", "ui", "paper tick + single marimba note"),
    S("SFX-UI-005", "Story overlay", "Advance story line", "Soft page turn with a single low celesta note.", ["v1", "v2"], 150, "C5, ±2%", "Medium", "UI", "Next caption line fades in over 150 ms; speaker name highlights.", "ui", "paper page + low celesta"),
    S("SFX-UI-006", "Settings", "Toggle switch", "Tactile switch click with a tiny spring tail.", ["v1", "v2"], 90, "D5 +0..+2%", "Medium", "UI", "Toggle knob slides; On/Off icon and text update.", "ui", "small mechanical toggle"),
    S("SFX-UI-007", "Settings and sliders", "Slider step", "Single soft tick per 5 percent step.", ["v1", "v2", "v3"], 60, "G5 +0..+3%", "Low", "UI", "Slider thumb moves and the numeric value updates.", "ui", "tiny ratchet tick"),
    S("SFX-UI-008", "Menus and tabs", "Switch tab or page", "Short paper swish with a light triangle chime.", ["v1", "v2"], 130, "A4->D5", "Medium", "UI", "Tab underline slides or Journal page turns; selected state shows check notch.", "ui", "paper swish + soft triangle"),
    S("SFX-UI-009", "Screen transitions", "Fade between major screens", "Airy cloud-wind swell over 220 ms at low volume.", ["v1"], 220, "noise swell", "Low", "UI", "Fade overlay covers the screen; reduced motion uses an instant cut or 80 ms fade.", "ui", "soft cloud-wind swell, no melody"),
    S("SFX-UI-010", "Locked or disabled", "Locked node or disabled action", "Soft double wooden knock; no buzzer or harsh error tone.", ["v1", "v2"], 160, "E4->D4", "Medium", "UI", "Lock icon pulses once; tooltip explains the unlock condition.", "ui", "soft double wood knock"),
    S("SFX-UI-011", "Solved card and counters", "Spark fill and stat count-up", "Gentle ascending celesta ticks with a warm single chime at the end.", ["v1", "v2", "v3"], 420, "A5; each variant -25% level", "High", "UI", "Stats count up visibly; Spark badges fill one by one with check notches.", "ui", "counting celesta ticks + warm chime"),
    S("SFX-UI-012", "Pause", "Pause open or close", "Muffled cloth-and-wood thump with a receding chime.", ["v1"], 200, "D4", "Medium", "UI", "World dims; pause panel opens over 200 ms; music ducks -8 dB.", "ui", "soft muted mallet"),
    S("SFX-UI-013", "Story overlay", "Skip story beat", "Soft page whoosh and one neutral low tick.", ["v1"], 180, "C5->A4", "Medium", "UI", "Story frame closes; beat is marked seen and remains replayable.", "ui", "soft page whoosh"),
    S("SFX-UI-014", "Tutorial", "Gentle wrong-input nudge", "One soft wooden boop with an upward question-like lift; never scolding or buzzy.", ["v1"], 160, "E5->G5", "Medium", "UI", "Nudge badge with the expected control shows for 1200 ms.", "ui", "soft wooden boop"),
    S("SFX-UI-015", "Friendly error or rejection", "Invalid action or friendly warning", "Soft muted double knock with a neutral falling step; never a siren.", ["v1", "v2"], 170, "E4->C4", "Medium", "UI", "Cross/warning icon plus exact reason text appears; nothing is consumed.", "ui", "soft muted double knock"),
    S("SFX-UI-016", "Restoration and Dreamkeeper", "Stamp or badge earned", "Warm paper press followed by a small brass-and-celesta flourish.", ["v1"], 520, "D5->G5", "Medium", "UI", "Restored stamp presses in; badge earns its gold ring; caption stays visible.", "ui", "paper press + tiny brass flourish"),
    # Gameplay
    S("SFX-GP-001", "Aiming", "Aim angle tick", "Tiny elastic tick as the aim steps.", ["v1", "v2", "v3"], 60, "G5 +0..+3%, ±3%", "Low", "SFX", "Reticle moves and the dotted preview updates.", "gameplay", "tiny rubber-band tick"),
    S("SFX-GP-002", "Charging", "Charge loop", "Soft rising elastic hum, capped in volume, looping while charge is held.", ["v1"], 500, "C4->G4 loop", "Low", "SFX", "Charge meter fills and Pogo squashes; numeric CU or pip count updates.", "gameplay", "soft rising elastic hum"),
    S("SFX-GP-003", "Charging", "Full charge ping", "Small clear celesta ping when charge reaches 100 CU.", ["v1", "v2"], 180, "G5, ±2%", "Medium", "SFX", "Charge meter frame pulses gold once; full-charge glint plays.", "gameplay", "clear celesta ping"),
    S("SFX-GP-004", "Pogo launch", "Launch from rest", "Bright spring-boing launch with a short airy whoosh.", ["v1", "v2", "v3"], 320, "E5->B5, ±3%", "High", "SFX", "Pogo stretches along the aim vector and a gold launch streak begins.", "gameplay", "playful spring boing + airy whoosh"),
    S("SFX-GP-005", "Pogo charge", "Cancel charge", "Soft downward elastic sigh as stored charge releases harmlessly.", ["v1"], 180, "E4->C4", "Medium", "SFX", "Pogo returns to idle; charge meter empties; no launch occurs.", "gameplay", "soft downward elastic sigh"),
    S("SFX-GP-006", "Bounce Moss", "Bounce on Bounce Moss", "Round bouncy tom-pop with a rubber-band tail.", ["v1", "v2", "v3"], 180, "C5 +0..+4%, ±3%", "Medium", "SFX", "Green chevron puff expands from contact; Pogo squash plays.", "gameplay", "rubber tom-pop + band snap"),
    S("SFX-GP-007", "Cloud Puff", "Bounce on Cloud Puff", "Pillowy upward poof with a small rising whistle.", ["v1", "v2", "v3"], 200, "D5 +0..+4%, ±2%", "Medium", "SFX", "Cloud puffs rise from the pad; +2 sparkle shows near Pogo.", "gameplay", "pillowy poof + soft rising whistle"),
    S("SFX-GP-008", "Still Amber", "Land on Still Amber", "Soft sticky plop with a gentle anchor click.", ["v1", "v2", "v3"], 190, "A4 +0..+3%, ±2%", "Medium", "SFX", "Amber dimples; anchor glyph settles above Pogo.", "gameplay", "soft sticky plop + anchor click"),
    S("SFX-GP-009", "Resonant Gel", "Bounce on Resonant Gel", "Stretchy violet boing with a glassy shimmer.", ["v1", "v2", "v3"], 230, "D5 +0..+4%, ±2%", "Medium", "SFX", "Gel ripple rings travel along the ramp; Pogo gets a small boost flash.", "gameplay", "stretchy gel boing + glass shimmer"),
    S("SFX-GP-010", "Dream Membrane", "Bounce on active Dream Membrane", "Big bright membrane boing with a sky-violet launch shimmer; strongest surface sound in a level.", ["v1", "v2"], 340, "E5->A5", "High", "SFX", "Membrane launch fan of six petals fires; Pogo rises strongly.", "gameplay", "bright membrane boing + sky-violet shimmer"),
    S("SFX-GP-011", "Relay Channel A", "Channel A fires", "Coral triangle-marked two-note triangle pop with a spring tail.", ["v1", "v2"], 260, "C5->G5", "High", "SFX", "Coral pulse expands; all Channel A receivers animate.", "gameplay", "two-note coral triangle pop + spring tail"),
    S("SFX-GP-012", "Relay Channel B", "Channel B fires", "Violet star-marked celesta chord pop with a soft spring tail.", ["v1", "v2"], 280, "D5->A5", "High", "SFX", "Violet pulse expands; all Channel B receivers animate.", "gameplay", "violet celesta chord + soft spring"),
    S("SFX-GP-013", "Relay Channel C", "Channel C fires", "Teal circle-marked marimba roll with a glassy ring.", ["v1", "v2"], 300, "E5->B5", "High", "SFX", "Teal pulse expands; all Channel C receivers animate.", "gameplay", "teal marimba roll + glass ring"),
    S("SFX-GP-014", "Relay Switch", "Relay already spent or inactive", "Soft muted single wooden knock; no error buzzer.", ["v1"], 130, "D4", "Low", "SFX", "Spent bud shows check notch; no receiver fires.", "gameplay", "single soft wooden knock"),
    S("SFX-GP-015", "Setter Socket", "Place Pocket Spring", "Tiny spring drop and cushioned latch.", ["v1", "v2"], 180, "D5->G5", "Medium", "SFX", "Spring compresses and settles in the mount; socket arrow lights.", "gameplay", "small spring drop + cushioned latch"),
    S("SFX-GP-016", "Setter Socket", "Retrieve Pocket Spring", "Quick reverse click and soft pop as the spring lifts out.", ["v1"], 150, "G5->D5", "Low", "SFX", "Socket returns to dashed empty state; kit count increments.", "gameplay", "reverse click + soft pop"),
    S("SFX-GP-017", "Pocket Spring", "Socket launches Pogo or body", "Big playful spring launch with a rising arrow-like whoosh.", ["v1", "v2", "v3"], 320, "E5->C6", "High", "SFX", "Spring compresses and releases; socket arrow flashes; Pogo or body launches.", "gameplay", "big spring launch + arrow whoosh"),
    S("SFX-GP-018", "Energy Port", "Send energy segment", "Warm rising glass tick for each transfer; loops softly while held.", ["v1", "v2", "v3"], 90, "G5 +0..+4%, ±2%", "Medium", "SFX", "Port fill ring increments by 10 CU; transfer stream travels; Pogo's coil unwinds.", "gameplay", "warm rising glass tick"),
    S("SFX-GP-019", "Energy Port", "Port fills", "Full warm chime with a soft brass click and open fifth.", ["v1", "v2"], 420, "A5 + D6", "High", "SFX", "Port ring closes into a check-medallion; linked gate, cradle or dream sparkles.", "gameplay", "warm full chime + soft brass click"),
    S("SFX-GP-020", "Dream Launch", "Creature launched to their dream", "Golden ribbon whoosh with rising flute-like air and a soft star bell at the far end.", ["v1"], 1300, "D5->A5", "High", "SFX", "Golden launch arc travels to the destination; destination blooms on arrival.", "gameplay", "golden ribbon whoosh + rising flute air + star bell"),
    S("SFX-GP-021", "Impact Cradle", "Parcel locks in cradle", "Neat brass click with a cream check chime.", ["v1", "v2"], 240, "E5->A5", "High", "SFX", "Cradle check-seal lights; four gold sparks pop; body stops.", "gameplay", "neat brass click + check chime"),
    S("SFX-GP-022", "Relay Launcher", "Relay launches its parcel", "Chunky coiled-spring release with a short wooden clack.", ["v1", "v2"], 260, "D5->G5", "High", "SFX", "Launcher coil compresses and releases; parcel gains trail.", "gameplay", "chunky spring release + wooden clack"),
    S("SFX-GP-023", "Siphon Root", "Siphon field active", "Low soft humming pull with slow rising-falling tone; clearly noticeable, never ominous or harsh.", ["v1"], 900, "A3 loop", "Low", "SFX", "Siphon wisps curl inward; charge meter shows lock glyph and 'Siphoned' text inside ring.", "gameplay", "low soft humming pull, gentle loop"),
    S("SFX-GP-024", "Siphon Root", "Siphon switched off", "Gentle release of the hum into a calm major third.", ["v1"], 360, "A3->C5", "Medium", "SFX", "Wisps release outward; root relaxes; charge meter lock unlocks.", "gameplay", "soft hum release + calm third"),
    S("SFX-GP-025", "Launch Gate", "Gate opens", "Friendly wooden slide with a soft brass settle click.", ["v1", "v2"], 380, "C4->G4", "High", "SFX", "Gate leaf slides down; check notch lights.", "gameplay", "wooden slide + brass settle click"),
    S("SFX-GP-026", "Dream Bridge", "Bridge extends", "Elastic vine unroll with tiny leaf pops and a soft wooden settle.", ["v1"], 520, "G4->D5", "High", "SFX", "Bridge unrolls; blossoms open along it.", "gameplay", "vine unroll + leaf pops + soft settle"),
    S("SFX-GP-027", "Waking Bell", "Waking Bell rings", "Warm padded brass bell with a gentle spring tremolo; bright but never shrill.", ["v1"], 900, "D5 + A5", "High", "SFX", "Bell swings; gold ring arcs expand; workshop lamps begin to warm.", "gameplay", "warm padded brass bell + spring tremolo"),
    S("SFX-GP-028", "Spring Engine", "Spring Engine wakes", "Deep warm bloom with three rising brass chimes and a broad golden pad swell.", ["v1"], 2200, "D3+A3+D4", "High", "SFX", "Three engine ring segments light; glass core opens; petals lift.", "gameplay", "deep warm bloom + three rising chimes + gold pad"),
    S("SFX-GP-029", "Pogo", "Settles on a perch", "Soft pillowy bounce-down with a satisfied tiny chime.", ["v1", "v2", "v3"], 220, "E5->D5, ±2%", "Low", "SFX", "Pogo wobbles to a stop; aim prompt appears.", "gameplay", "pillowy settle + tiny chime"),
    S("SFX-GP-030", "Recoil and reset", "Out of bounds, stuck or manual Reset", "Gentle inward swirl and cushioned pop; calm, never a buzzer.", ["v1"], 360, "G4->C4", "High", "SFX", "Cushion swirl returns Pogo; Recoil card opens with Retry focused and kind copy.", "gameplay", "soft inward swirl + cushioned pop"),
    # Characters
    S("SFX-CHAR-001-idle", "Pogo", "Idle", "Soft round hum with a tiny brass-key shimmer.", ["v1", "v2"], 240, "C5->D5", "Low", "Characters", "Pogo breathes and blinks; idle glow stays soft.", "character", "soft round hum + tiny shimmer"),
    S("SFX-CHAR-002-bounce", "Pogo", "Body squash and spring-back", "Playful rubbery squeak-pop with no bias by surface.", ["v1", "v2", "v3"], 140, "D5->G5, ±3%", "Medium", "Characters", "Pogo squashes and springs back; the surface impact sound plays separately.", "character", "tiny rubbery squeak-pop"),
    S("SFX-CHAR-003-happy", "Pogo", "Happy", "Bright two-note chirp with a small bell tail.", ["v1", "v2"], 340, "E5->A5", "Medium", "Characters", "Pogo's eyes curve into happy arcs and he gives a small bounce.", "character", "bright two-note chirp + bell"),
    S("SFX-CHAR-004-soft", "Pogo", "Soft concern", "Low gentle descending hum with a muted spring; comforting, not mournful.", ["v1"], 420, "D4->C4", "Low", "Characters", "Pogo softens his eyes and tilts his head; text carries the meaning.", "character", "soft descending hum + muted spring"),
    S("SFX-CHAR-005-idle", "Pip", "Idle or hopeful", "Light wooden flute-like chirp with a tiny wing flutter.", ["v1", "v2"], 260, "E5->G5", "Low", "Characters", "Pip tilts her leaf cap or lifts her beak toward the nest.", "character", "light flute chirp + wing flutter"),
    S("SFX-CHAR-006-launch", "Pip", "Dream launch", "Rising airy flute chirp with a soft spring takeoff and cloud puffs.", ["v1"], 600, "E5->B5", "Medium", "Characters", "Pip stretches, opens her wings and begins her golden arc.", "character", "rising airy flute chirp + soft spring"),
    S("SFX-CHAR-007-happy", "Pip", "Lands in Cloud Nest", "Two bright chirps with a tiny bell and feather flutter.", ["v1"], 520, "G5->C6", "Medium", "Characters", "Pip tucks into the nest, bounces once and opens her wings.", "character", "two bright chirps + tiny bell"),
    S("SFX-CHAR-008-idle", "Sprig", "Idle or shy wobble", "Soft seed rattle with two marimba taps.", ["v1", "v2"], 260, "D5->E5", "Low", "Characters", "Sprig wobbles and clutches his leaf hands.", "character", "soft seed rattle + two marimba taps"),
    S("SFX-CHAR-009-bloom", "Sprig", "Dream launch and bloom", "Leafy rising shimmer with a warm marimba swell and tiny flower pops.", ["v1"], 1500, "D5->A5", "Medium", "Characters", "Sprig curls into a seed, arcs to the garden and grows into the bridge tree.", "character", "leafy rising shimmer + marimba swell + flower pops"),
    S("SFX-CHAR-010-happy", "Sprig", "Happy", "Short bright leaf rustle with a two-note marimba smile.", ["v1"], 380, "E5->G5", "Low", "Characters", "Sprig lifts both leaf hands and smiles.", "character", "leaf rustle + two-note marimba"),
    S("SFX-CHAR-011-sleep", "Odo", "Sleeping", "Deep warm hum with a slow felt-bass heartbeat and soft moss rustle.", ["v1"], 900, "D3 + A3", "Low", "Characters", "Odo breathes slowly; heart pulses dim coral.", "character", "deep warm hum + slow felt heartbeat"),
    S("SFX-CHAR-012-wake", "Odo", "Stir and wake", "Long warm rising hum with a gentle brass bell and one careful stone shift.", ["v1"], 1200, "D3->A3", "Medium", "Characters", "Odo's eyes open; his heart lobes light; nearby ground stays calm.", "character", "warm rising hum + soft brass bell + stone shift"),
    S("SFX-CHAR-013-heart", "Odo", "Heart glow or happy", "Layered warm chord with a soft heartbeat and tiny flower chime.", ["v1"], 800, "D4+A4+D5", "Medium", "Characters", "Odo's heart blooms; he gives a tiny thumbs-up.", "character", "warm layered chord + tiny flower chime"),
    S("SFX-CHAR-014-tinker", "Fen", "Tinkering idle", "Light clockwork tinkle with a soft reed hum and wrench tap.", ["v1", "v2"], 300, "C5->E5", "Low", "Characters", "Fen taps a gear; satchel springs bounce.", "character", "clockwork tinkle + soft reed hum + wrench tap"),
    S("SFX-CHAR-015-speak", "Fen", "Speak or greet", "Warm wordless reed-like phrase of two or three notes with a small brass chuckle.", ["v1", "v2"], 420, "A3->E4", "Medium", "Characters", "Fen gestures; the caption carries the content.", "character", "warm wordless reed phrase + brass chuckle"),
    S("SFX-CHAR-016-cheer", "Fen", "Cheer", "Bright rising three-note gadget-like cheer with two small bells.", ["v1"], 480, "E5->A5->C6", "Medium", "Characters", "Fen throws both arms up; tiny gears sparkle.", "character", "bright rising gadget cheer + two bells"),
    # World restorations and win
    S("SFX-WORLD-001", "Spring Workshop", "RST-001 Waking Bell", "Six lamp clicks in sequence, a warm bell ring and a rising marimba chime.", ["v1"], 1600, "C5->G5", "Medium", "SFX", "Lamps and bell overlay light; caption 'Waking Workshop restored'.", "world", "six lamp clicks + warm bell + rising marimba"),
    S("SFX-WORLD-002", "Cloud Nest", "RST-002 Pip's Flight", "Feather flutter, a bright wing-open bell and a small cloud-wind swell.", ["v1"], 1500, "E5->B5", "Medium", "SFX", "Pip nest overlay blooms; caption 'Cloud Nest restored'.", "world", "feather flutter + wing bell + cloud swell"),
    S("SFX-WORLD-003", "Floating Islands", "RST-003 Bridge Tree", "Vine creak, soft wood growth and tiny blossom pops ending on a warm chord.", ["v1"], 2200, "G4->D5", "Medium", "SFX", "Bridge tree overlay grows; petals drift; caption 'Bridge Tree grown'.", "world", "vine creak + soft wood growth + blossom pops + chord"),
    S("SFX-WORLD-004", "Floating Islands", "RST-004 Island Clockwork", "Gentle gear whirr with two island chimes and a light gold pulse.", ["v1"], 2000, "D4+A4", "Medium", "SFX", "Gear overlays turn; islands settle; caption 'Island Clockwork restored'.", "world", "soft gear whirr + two island chimes"),
    S("SFX-WORLD-005", "Archive of Tomorrows", "RST-005 Heart Awakened", "Warm heart bloom with a deep brass bell and soft siphon-wisp fade.", ["v1"], 2200, "D3->A3->D4", "Medium", "SFX", "Odo heart overlay glows; Siphon Roots relax; caption 'Odo's Heart awakened'.", "world", "heart bloom + deep brass bell + wisp fade"),
    S("SFX-WORLD-006", "Archive of Tomorrows", "RST-006 Archive Gate", "Slow stone lift, a rolling lantern chime and a rising golden stair shimmer.", ["v1"], 2400, "C4->G4->D5", "Medium", "SFX", "Archive door overlay rises; lantern rows light; caption 'Archive of Tomorrows restored'.", "world", "slow stone lift + rolling lantern chime + gold shimmer"),
    S("SFX-WORLD-007", "Spring Engine", "RST-007 Tinker's Machine", "Breathing brass bellows, little gear ticks and a cheerful workshop chord.", ["v1"], 2000, "F4+A4+C5", "Medium", "SFX", "Fen's loft overlay glows; machine hums; caption 'Tinker's Workshop restored'.", "world", "breathing bellows + gear ticks + workshop chord"),
    S("SFX-WORLD-008", "Spring Engine", "RST-008 The Greatest Launch", "Wide dawn swell, giant spring bloom, five soft island chimes and a joyful full chord; the biggest musical moment in the game.", ["v1"], 3600, "D major", "High", "SFX", "Spring Engine overlay opens; dream arcs cross the sky; islands rise; caption 'The Greatest Launch'.", "world", "wide dawn swell + spring bloom + five island chimes + full chord"),
    S("SFX-WIN-001", "Level solved", "Solved payoff chord", "Full warm major chord with marimba, celesta, soft brass and pad; a 200 ms quiet dip precedes it; the most satisfying sound in a level.", ["v1"], 1400, "A5 + D major", "High", "Music", "Solved card, Spark badges and stat count-up appear; reduced motion uses the chord without confetti.", "payoff", "full warm major chord, marimba + celesta + brass pad"),
    S("SFX-WIN-002", "Chapter milestone", "Chapter closing stinger", "Warm four-note rising phrase with a small bell flourish.", ["v1"], 1200, "D4->A4->D5", "Medium", "Music", "Chapter closing card appears after the story beat; no confetti burst.", "payoff", "warm four-note rising phrase + small bell"),
    S("SFX-WIN-003", "Dreamkeeper milestone", "All 48 Sparks earned", "Twelve-note rising celesta-and-brass fanfare with a soft sunburst chord.", ["v1"], 1800, "D major", "Medium", "Music", "Dreamkeeper reveal plays; 48 ring dots light; badge earned remains on Journal.", "payoff", "twelve-note celesta fanfare + soft sunburst chord"),
    S("SFX-WIN-004", "Finale", "Greatest Launch fanfare", "Broad golden chord with full ensemble and five bell chimes as dream-light crosses Bounceria.", ["v1"], 2800, "D major", "High", "Music", "Finale overlay opens; islands rise and petals drift; STB-024 plays.", "payoff", "broad golden full-ensemble chord + five bell chimes"),
]

# ------------------------------------------------------------------ music
MUSIC = [
    {"id": "MUS-001", "track": "Little Things Rise (Main Menu)", "when": "Main Menu, Settings and Credits quiet bed",
     "mood": "Warm wonder, playful calm, invitation", "bpm": 78, "key": "D major", "length": "96 s",
     "loop": "Loop entire track; 1.0 s tail", "fade": "600 in / 400 out",
     "layers": [("main", "Plucked marimba melody over a warm pad, soft harp arpeggios and airy toy-piano, no vocals.")]},
    {"id": "MUS-002", "track": "Threads of Tomorrow (Dream Map)", "when": "Dream Map and Dream Journal quiet bed",
     "mood": "Curious, open, unhurried", "bpm": 80, "key": "D major", "length": "120 s",
     "loop": "Loop bars 1-32; 1.5 s tail", "fade": "700 in / 500 out",
     "layers": [("base", "Warm harp, soft marimba pulse and gentle pad bed."),
                ("melody", "Celesta and flute-like lead that enters after the chapter's final restoration.")]},
    {"id": "MUS-003", "track": "Workshop Morning (Chapter 1)", "when": "Chapter 1 gameplay",
     "mood": "Cosy workshop morning, curious and gentle", "bpm": 84, "key": "G major", "length": "128 s",
     "loop": "Loop bars 1-32; 2.0 s tail", "fade": "800 in / 600 out",
     "layers": [("base", "Plucked harp, soft brushed pulse, warm pad and light rim ticks."),
                ("melody", "Marimba and accordion-like reed phrase; enters on RST-001.")]},
    {"id": "MUS-004", "track": "Cloudstep Garden (Chapter 2)", "when": "Chapter 2 gameplay",
     "mood": "Breezy open sky, playful tenderness", "bpm": 88, "key": "A major", "length": "128 s",
     "loop": "Loop bars 1-32; 2.0 s tail", "fade": "800 in / 600 out",
     "layers": [("base", "Nylon-style plucks, soft hand percussion, airy pad and wind-chime accents."),
                ("melody", "Wooden flute-like lead and glockenspiel; enters on RST-003.")]},
    {"id": "MUS-005", "track": "Unused Tomorrows (Chapter 3)", "when": "Chapter 3 gameplay",
     "mood": "Hushed, reflective, slow-burning resolve", "bpm": 72, "key": "D minor", "length": "128 s",
     "loop": "Loop bars 1-32; 2.5 s tail", "fade": "900 in / 700 out",
     "layers": [("base", "Low strings pad, felt piano notes, sparse glass harmonics and slow pulse."),
                ("strings_up", "Solo cello-like line and celesta; enters on RST-005.")]},
    {"id": "MUS-006", "track": "Gears of Tomorrow (Chapter 4)", "when": "Chapter 4 gameplay",
     "mood": "Awe, space, quiet dawn courage", "bpm": 78, "key": "D Lydian", "length": "136 s",
     "loop": "Loop bars 1-32; 2.5 s tail", "fade": "900 in / 700 out",
     "layers": [("base", "Wide pads, slow golden bell arpeggios, low strings and airy pad, no vocals."),
                ("melody", "Celesta, harp and warm horn-like lead; enters on RST-007.")]},
    {"id": "MUS-007", "track": "Pages of Small Wishes", "when": "Dream Journal and story replay",
     "mood": "Intimate, warm, reflective", "bpm": 68, "key": "F major", "length": "64 s",
     "loop": "Loop entire cue; 1.5 s tail", "fade": "500 in / 600 out",
     "layers": [("main", "Music-box celesta with room tone and a soft low pad, no vocals.")]},
    {"id": "MUS-008", "track": "The Greatest Launch (Finale)", "when": "LVL-04-04 finale and ending build",
     "mood": "Culmination, awe, shared courage", "bpm": 76, "key": "D major", "length": "120 s",
     "loop": "Loop bars 1-32; 2.5 s tail", "fade": "900 in / 700 out",
     "layers": [("base", "Full warm orchestral-like pad, harp, low strings and gentle timpani-like pulse."),
                ("melody", "Celesta and horn-like lead carrying the Little Things Rise theme."),
                ("launch", "Bright ascending bells and airy high strings added during the Engine fill and RST-008.")]},
    {"id": "MUS-009", "track": "A World That Bounces Back (Ending)", "when": "Post-finale credits lead-in and Journal after completion",
     "mood": "Warm resolution, peace, dawn", "bpm": 72, "key": "D major", "length": "90 s",
     "loop": "Loop entire cue; 2.5 s tail", "fade": "1000 in / 900 out",
     "layers": [("main", "Warm strings, soft brass pad, celesta and harp with an open major cadence; no vocals.")]},
    {"id": "MUS-010", "track": "Thank You, Little Spring (Credits)", "when": "Credits",
     "mood": "Grateful closure, gentle forward motion", "bpm": 74, "key": "D major", "length": "150 s",
     "loop": "Loop entire cue; 2.5 s tail", "fade": "800 in / 900 out",
     "layers": [("main", "Marimba and celesta theme in warm strings, harp, light hand percussion and soft brass pad.")]},
    {"id": "MUS-011", "track": "One More Light (Milestone Stinger)", "when": "Chapter closing card after RST-001/004/006/008",
     "mood": "Soft pride, quiet forward pull", "bpm": 78, "key": "D major", "length": "8 s",
     "loop": "One-shot; no loop", "fade": "100 in / 800 out",
     "layers": [("main", "Four-note celesta-and-marimba phrase resolving on a warm open fifth.")]},
    {"id": "MUS-012", "track": "First Bounce (Splash Sting)", "when": "Splash screen and first launch of the game",
     "mood": "Soft magical opening", "bpm": 60, "key": "D major", "length": "1.2 s",
     "loop": "One-shot; no loop", "fade": "100 in / 600 out",
     "layers": [("main", "Single rising celesta and glass chime gesture ending on a warm fifth.")]},
]

HAPTICS = [
    {"id": "HAP-001", "event": "Micro tick: aim step, bounce, port segment, button confirm", "pattern": "Single tap, 8 ms", "strength": "Light", "support": "Gamepad rumble motors where supported by the Windows input backend; none on keyboard and mouse.", "off": "Settings > Haptics toggle (default Off until enabled)."},
    {"id": "HAP-002", "event": "Relay channel, port full, cradle lock, Dream Launch, Spark fill, Pogo happy", "pattern": "Two short pulses, 6 ms + 9 ms with 20 ms gap", "strength": "Medium", "support": "Gamepad only.", "off": "Settings > Haptics toggle."},
    {"id": "HAP-003", "event": "Level solved, restoration milestone, chapter/ending reveal (never stacked within 3 s)", "pattern": "Two gentle rising pulses, 15 ms + 25 ms with 60 ms gap", "strength": "Strong (capped 70 percent motor amplitude)", "support": "Gamepad only.", "off": "Settings > Haptics toggle; every moment has visual and audio equivalents."},
]
