"""Base visual asset, font and store asset specifications for Springboard Challenge."""

UI_IMPORT = "Sprite (2D and UI), PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
BG_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps on, sRGB on, max size 2048 (source 2560x1440)"
GP_IMPORT = "Sprite, PPU 100, Bilinear, BC7/High Quality, mipmaps off, sRGB on, alpha on, max size 2048"
VFX_IMPORT = "Sprite sheet, PPU 100, Bilinear, BC7, mipmaps off, sRGB on, alpha on, max size 1024"
STORE_IMPORT = "N/A (store upload asset, sRGB PNG, no Unity import)"

ORIGINAL = "Original — project-owned (licence proof pending for generated/commissioned work)"
GLOBAL_PAL = "warm cream #F7E8CB, deep teal #163A3B, teal #2F7D73, coral #F26B4E, sun amber #F2A93B, gold #FFD166, sky #8FD3E8, ink #1E3330"
CHAPTER_NAMES = {"C1": "Spring Workshop", "C2": "Floating Islands", "C3": "Archive of Tomorrows", "C4": "Spring Engine"}


def AST(id, name, category, purpose, representation, format, size, pivot, import_settings, variants,
        licence, source, acceptance, used_in, desc, palette, composition, atlas="Standalone texture",
        negative="No text, lettering, watermark, signature, existing IP characters, duplicate objects, off-palette colours, blur or JPEG artifacts."):
    return {
        "id": id, "name": name, "category": category, "purpose": purpose, "representation": representation,
        "format": format, "size": size, "pivot": pivot, "import_settings": import_settings,
        "variants": variants, "licence": licence, "source": source, "acceptance": acceptance,
        "used_in": used_in, "desc": desc, "palette": palette, "composition": composition,
        "atlas": atlas, "negative": negative,
    }


ASSETS = []

# ------------------------------------------------------------------ brand
ASSETS += [
    AST("AST-LOGO-001", "Springboard Challenge logo and wordmark", "Brand", "Splash, main menu, store header and credits logo.", "ui", "PNG with alpha", "1280x420 px", "center", UI_IMPORT,
        ["main"], ORIGINAL, "AST logo", "Emblem reads clearly at 640x210 and 320x105; exact spelling 'SPRINGBOARD CHALLENGE' and subtitle 'The Little Thing That Could'; transparent corners; top-left 45-degree light.",
        "SCR-SPLASH-01, SCR-MENU-01, STORE-001..004",
        "A round coral spring creature, Pogo, with two brass coil legs springs upward from a dark teal springboard, a gold launch arc rising behind him; beside him the exact wordmark 'SPRINGBOARD CHALLENGE' in chunky cream storybook lettering with the subtitle 'The Little Thing That Could' in smaller sun-amber type; enamel-toy finish, 4 px ink outline and soft shadow.",
        GLOBAL_PAL, "Horizontal lockup; round emblem left occupying 28% of width, wordmark and subtitle centred-right, 28 px clear margin; text is allowed only for this logo."),
    AST("AST-ICON-001", "App icon master", "Brand", "Launcher, shortcut and store icon.", "sprite", "PNG", "512x512 px", "center", UI_IMPORT,
        ["master"], ORIGINAL, "AST icon", "Readable at 64x64 and 256x256: coral spring-ball, coil legs and upward arc silhouette identifiable; no text; 48 px rounded-square safe area.",
        "Store/launcher, STORE-001..004",
        "A rounded-square app icon showing Pogo, a glossy coral-red spring ball with cream coiled belly, two brass coil legs and bright eyes, releasing upward from a compressed teal spring pad; a golden dotted arc loops toward a small sun-lit platform against a deep teal sky.",
        "deep teal #163A3B, teal #2F7D73, coral #F26B4E, cream #F7E8CB, gold #FFD166, brass #C98B3C", "Centered emblem within 76% safe circle; strong silhouette; no text."),
    AST("AST-SPLASH-001", "Splash key art", "Brand", "Boot splash background behind logo.", "background", "PNG", "1920x1080 px", "center", BG_IMPORT,
        ["master"], ORIGINAL, "AST splash", "Logo remains readable over centre; no text baked in; full-bleed 16:9 with safe crop for 21:9.",
        "SCR-SPLASH-01",
        "Pogo springs from a cozy abandoned workshop floor toward a huge glowing brass spring gate, while floating islands and a great golden spring engine rise in the soft dawn clouds beyond; warm top-left light, calm and wondrous.",
        GLOBAL_PAL + ", dawn rose #F5A18C, leaf green #6FB07A", "Side-view wide vista; Pogo lower-left with a gold arc rising right; open sky upper-centre for logo overlay; full bleed."),
]

# ------------------------------------------------------------------ world backgrounds
BG_DESCS = {
    "C1": {
        "FAR": ("Spring Workshop far background plate: warm teal twilight sky seen through tall arched workshop windows, distant floating brass springs and soft cream cloud bands.",
                "teal #1B4A4B to cream #F7E8CB, haze #B8C9BF, brass accent #D9A23B, cloud #FFF3DF"),
        "MID": ("Spring Workshop mid background plate: cosy brass-and-teal workshop terraces, hanging coiled springs, round window lamps with amber glass and shelves of tiny gears.",
                "teal #2F7D73, slate #274A4B, cream #F7E8CB, brass #C98B3C, amber #FFD166"),
        "NEAR": ("Spring Workshop playable-architecture plate: worn wooden-and-cream workbench windows, elastic rail arches, riveted launch shelves, warm lamp niches and clean ledges; background only, no characters or interactive objects.",
                "teal #2F7D73, cream #F7E8CB, wood #B97845, brass #C98B3C, deep teal #163A3B"),
        "FG": ("Spring Workshop foreground overlay: soft-focus spiral springs and drifting golden dust motes framing upper corners; transparent centre and clean HUD-safe edges.",
                "teal #1B4A4B, gold #FFD166, cream #F7E8CB, deep edge #163A3B, alpha 70% edges"),
    },
    "C2": {
        "FAR": ("Floating Islands far background plate: bright sky-blue morning, several rounded floating islands with hanging vines and tiny waterfalls, wide cream clouds and a high cloud nest silhouette.",
                "sky #8FD3E8 to cream #F7E8CB, leaf #6FB07A, cloud #FFF3DF, sun #FFE3A3"),
        "MID": ("Floating Islands mid background plate: floating garden terraces, coral-and-cream bridges of living vine, soft windmills of brass, rounded hill-islands and warm sunbeams.",
                "sky #8FD3E8, leaf #6FB07A, coral #F26B4E, sand #EBCB94, violet #A27BD8"),
        "NEAR": ("Floating Islands playable-architecture plate: rounded limestone ledges wrapped in living moss, floating garden beds, cloud-puff pads and clean open ledges; background only, no characters or interactive objects.",
                "sand #EBCB94, leaf #6FB07A, sky #8FD3E8, cream #F7E8CB, deep teal #163A3B"),
        "FG": ("Floating Islands foreground overlay: blurred leaf sprigs and drifting cream-and-gold petals at lower corners; transparent centre and clean HUD-safe edges.",
                "leaf #6FB07A, gold #FFD166, cream #F7E8CB, deep edge #163A3B, alpha 66% edges"),
    },
    "C3": {
        "FAR": ("Archive of Tomorrows far background plate: deep teal-violet vault with tall curved shelves fading into soft shadow, tiny warm lanterns like stars and slow drifting dust haze.",
                "deep teal #163A3B to violet #3A3260, faint brass #8C6F45, amber glow #FFD166 at 25%"),
        "MID": ("Archive of Tomorrows mid background plate: rounded shelves of glowing dream-lanterns, large brass heart-spring ribs, hanging Siphon Roots and warm amber pools of light.",
                "violet #4A3E73, teal #245F5F, brass #C98B3C, amber #FFD166, sky #8FD3E8"),
        "NEAR": ("Archive of Tomorrows playable-architecture plate: smooth slate-and-brass archive platforms, shelf-ladder columns, dormant lanterns and clean anchor ledges; background only, no characters or interactive objects.",
                "slate #35515A, brass #C98B3C, violet #5B4A8A, cream #F7E8CB, deep teal #163A3B"),
        "FG": ("Archive of Tomorrows foreground overlay: blurred hanging lantern chains and slow warm motes framing left and right edges; transparent centre, calm mood.",
                "brass #9E6F35, amber #FFD166, violet #2E2650, deep edge #163A3B, alpha 64% edges"),
    },
    "C4": {
        "FAR": ("Spring Engine far background plate: pre-dawn cloud sea in soft lavender and rose, a pale gold horizon, far floating island silhouettes and the colossal silhouette of the Spring Engine.",
                "pre-dawn #43527A to rose #F5A18C, cream #F7E8CB, gold #FFD166, deep teal #163A3B"),
        "MID": ("Spring Engine mid background plate: the enormous brass-and-moss Spring Engine as a great heart-shaped coil around a glowing core, concentric launch rings, ivory dream threads and cloud ribbons.",
                "brass #C98B3C, gold #FFD166, cream #FFF3DF, rose #F5A18C, leaf #6FB07A"),
        "NEAR": ("Spring Engine playable-architecture plate: cream-and-brass engine terrace, rounded gear balconies, mossy rivet rails and clean ledges for play; background only, no characters or interactive objects.",
                "cream #F7E8CB, brass #C98B3C, teal #2F7D73, coral #F26B4E, deep teal #163A3B"),
        "FG": ("Spring Engine foreground overlay: blurred ivory petals and thin golden launch-arc ribbons at the corners; transparent centre and clean HUD-safe edges.",
                "ivory #FFF3DF, gold #FFD166, rose #F5A18C, deep edge #163A3B, alpha 58% edges"),
    },
}
for c, layers in BG_DESCS.items():
    for layer, (desc, pal) in layers.items():
        is_fg = layer == "FG"
        fmt = "PNG with alpha (transparent centre)" if is_fg else "PNG (full bleed)"
        purpose = f"Chapter {c[-1]} ({CHAPTER_NAMES[c]}) {layer} environment layer."
        if is_fg:
            acceptance = "Full-bleed 2560x1440, transparent centre, foreground covers under 10% of screen edges, no opaque central occlusion; 4 px ink outline and 45-degree top-left light on silhouettes; no text."
        else:
            acceptance = "Full-bleed 2560x1440; horizon at 58-62% height; readable 16:9 and 21:9 safe crop; architecture follows top-left 45-degree light, 4 px ink outline, 2-3 stop gradients; no characters, interactive objects, UI or text."
        ASSETS.append(AST(f"AST-BG-{c}-{layer}", f"{CHAPTER_NAMES[c]} {layer} layer", "Background", purpose,
                          "background", fmt, "2560x1440 px", "center", BG_IMPORT, ["base"], ORIGINAL,
                          "AST background art", acceptance, f"CHAP-{c[-1]}, SCR-MAP-01, SCR-GAME-01",
                          desc, pal, f"Orthographic side-view 16:9 full-bleed plate; clear play band at lower third for Pogo and surfaces; {layer} depth in four-layer stack; no text, UI or characters."))

# ------------------------------------------------------------------ maps
MAP_DESC = {
    "000": ("Bounceria world map: a warm storybook chart of four connected regions — a workshop on a floating hill, bright cloud islands, a deep archive lantern and a glowing spring engine — linked by a golden bouncing arc over a cream cloud sea.",
            "deep teal #163A3B, teal #2F7D73, coral #F26B4E, gold #FFD166, cream #F7E8CB"),
    "001": ("Spring Workshop chapter map: cutaway of a cozy brass-and-teal workshop on a floating hill, four round level medallions along a curved launch rail, lamps waiting to be lit and the Waking Bell at the centre.",
            "teal #2F7D73, cream #F7E8CB, coral #F26B4E, brass #C98B3C, gold #FFD166"),
    "002": ("Floating Islands chapter map: wide sky-blue archipelago with rounded floating islands, a living bridge tree in the centre, a cloud nest high right and four medallion stops along a rising gold arc.",
            "sky #8FD3E8, leaf #6FB07A, sand #EBCB94, coral #F26B4E, gold #FFD166"),
    "003": ("Archive of Tomorrows chapter map: cutaway of a deep teal-and-violet lantern archive with curved shelves, a giant sleeping heart-spring silhouette, brass roots and four medallion stops along a warm amber path.",
            "deep teal #245F5F, violet #4A3E73, brass #C98B3C, amber #FFD166, cream #F7E8CB"),
    "004": ("Spring Engine chapter map: dawn terrace around the colossal heart-shaped Spring Engine, concentric golden launch rings, dream threads rising toward four medallion stops along a great upward arc.",
            "pre-dawn #43527A, rose #F5A18C, gold #FFD166, brass #C98B3C, cream #F7E8CB"),
}
for k, (desc, pal) in MAP_DESC.items():
    if k == "000":
        name, purpose, size, used = "Bounceria world map", "SCR-MAP-01 chapter-select world map backdrop.", "1920x1080 px", "SCR-MAP-01"
    else:
        name, purpose, size, used = f"Chapter {int(k)} map backdrop", f"Illustrated chapter-select backdrop for CHAP-0{k}.", "1920x1080 px", f"SCR-MAP-01, CHAP-0{k}"
    ASSETS.append(AST(f"AST-MAP-{k}", name, "Map", purpose, "background", "PNG", size, "center", BG_IMPORT,
                      ["base"], ORIGINAL, "AST map art",
                      "Four level medallion positions align along the golden launch path with 96 px medallions and clear label space; no baked UI text or numbers; top-left 45-degree light; 4 px ink outlines on architecture.",
                      used, desc, pal, "Side-on scenic overview with medallion stops left-to-right along a clearly readable gold path; clear space above each node for UI; no baked UI, text or characters."))

# ------------------------------------------------------------------ restoration overlays
WORLD_DESC = [
    ("AST-WORLD-001", "RESTORE-01 Waking Bell and lamps", "Workshop lamps warm and Waking Bell rings after LVL-01-04.", "Spring Workshop restoration overlay",
     "Six warm amber lamps glowing in a row along a brass rail around a large brass bell with a soft gold ring halo and tiny rising motes.",
     "amber #FFD166, brass #C98B3C, teal #2F7D73, cream #F7E8CB", "RST-001"),
    ("AST-WORLD-002", "RESTORE-02 Pip's Cloud Nest", "Pip lands and opens her wings at the Cloud Nest after LVL-02-01.", "Cloud Nest restoration overlay",
     "A round puffy cream Cloud Nest on a floating bough with Pip's tiny wing silhouette, soft star blossoms blooming around it and a warm halo.",
     "cream #FFF3DF, sky #8FD3E8, gold #FFD166, leaf #6FB07A", "RST-002"),
    ("AST-WORLD-003", "RESTORE-03 Bridge Tree blooms", "Sprig grows into a bridge tree connecting two islands after LVL-02-03.", "Bridge Tree restoration overlay",
     "A huge gentle bridge tree with a rounded mossy trunk rooted on one island, a broad leafy arch landing on the other and coral blossoms along its branches.",
     "leaf #6FB07A, moss #5B9A6B, sand #EBCB94, coral #F26B4E, gold #FFD166", "RST-003"),
    ("AST-WORLD-004", "RESTORE-04 Island Clockwork turns", "Both floating islands settle into rhythm after LVL-02-04.", "Island Clockwork restoration overlay",
     "Two floating island undersides showing large gently turning brass gears, glowing membrane garden veins and a soft gold ring between them.",
     "sky #8FD3E8, brass #C98B3C, violet #A27BD8, gold #FFD166, leaf #6FB07A", "RST-004"),
    ("AST-WORLD-005", "RESTORE-05 Odo's heart wakes", "Odo opens his eyes and his heart-spring glows after LVL-03-02.", "Odo heart restoration overlay",
     "A huge mossy hill-giant silhouette with two gentle open eyes and a luminous heart-shaped brass-and-gold spring in his chest, nearby Siphon Roots relaxed and dull.",
     "moss #5B9A6B, slate #35515A, brass #C98B3C, gold #FFD166, coral #F26B4E", "RST-005"),
    ("AST-WORLD-006", "RESTORE-06 Archive Gate rises", "Odo lifts the fallen archive door and lantern shelves light after LVL-03-04.", "Archive Gate restoration overlay",
     "A tall rounded archive door lifted upright by two huge gentle stone hands, rows of amber dream-lanterns glowing behind it and a rising gold stair of light.",
     "amber #FFD166, brass #C98B3C, violet #5B4A8A, cream #F7E8CB, teal #245F5F", "RST-006"),
    ("AST-WORLD-007", "RESTORE-07 Tinker's machine hums", "Fen's workshop lights and bellows breathe after LVL-04-01.", "Tinker's Workshop restoration overlay",
     "A cozy loft machine of brass bellows, spinning gears and warm glass bulbs singing in a row, Fen's tiny wrench resting on a lit workbench.",
     "brass #C98B3C, amber #FFD166, teal #2F7D73, coral #F26B4E, cream #F7E8CB", "RST-007"),
    ("AST-WORLD-008", "RESTORE-08 The Greatest Launch", "Spring Engine opens and dream-light arcs across Bounceria after LVL-04-04.", "Spring Engine finale overlay",
     "The colossal heart-shaped brass-and-moss Spring Engine opened like a golden flower, streams of dream-light arcing to floating islands, all islands rising, tiny silhouettes of Pogo, Pip, Sprig, Odo and Fen cheering near the base.",
     "gold #FFD166, rose #F5A18C, ivory #FFF3DF, leaf #6FB07A, brass #C98B3C, sky #8FD3E8", "RST-008"),
]
for id, name, purpose, short, desc, pal, restore in WORLD_DESC:
    ASSETS.append(AST(id, name, "Restoration", purpose, "rendered_sprite", "PNG with alpha", "2560x1440 px", "center", BG_IMPORT,
                      ["restored-overlay"], ORIGINAL, "AST restoration art",
                      "Overlay aligns to the matching chapter plate at 2560x1440; transparent outside changed area; light direction top-left; no baked text; before/after swap readable at 1080p.",
                      "SCR-MAP-01, SCR-RESTORE-01", desc, pal, "Full-frame transparent overlay registered to the same camera and horizon as the matching AST-BG chapter layer; only changed landmark and sky elements visible."))

# ------------------------------------------------------------------ characters and portraits
CHAR_DESC = {
    "001": ("Pogo", "A small round coral-red spring creature, 0.56 m tall: glossy coral body with a cream coiled-belly spiral, two short brass coil legs with rounded feet, large warm cream eyes, a tiny brass wind-up key on his back and small hinged arms; curious and brave.",
            "coral #F26B4E, cream #F7E8CB, brass #C98B3C, deep teal #163A3B, gold #FFD166", "SCR-GAME-01, SCR-STORY-01, SCR-JOURNAL-01"),
    "002": ("Pip", "A plump sky-blue round bird, 0.42 m tall: cloud-shaped cream crest, stubby wing tips with amber edges, tiny orange beak, a green leaf cap, round bright eyes and a soft feathered tail.",
            "sky #8FD3E8, cream #F7E8CB, amber #F2A93B, leaf #6FB07A, deep teal #163A3B", "LVL-02-01, SCR-STORY-01, SCR-JOURNAL-01"),
    "003": ("Sprig", "A tiny golden-green teardrop seed, 0.34 m tall: smooth golden-green seed body, two leaf-shaped hands, a curled sprout on top, an earth-brown seed coat at the base and wide hopeful eyes.",
            "golden green #A8C45B, leaf #6FB07A, earth #9B6A45, cream #F7E8CB, deep teal #163A3B", "LVL-02-03, SCR-STORY-01, SCR-JOURNAL-01"),
    "004": ("Odo", "A huge gentle hill-giant, 3.6 m tall: rounded mossy slate body, brass gear joints, a luminous coral-and-brass heart-shaped spring in his chest, soft heavy eyelids, tiny white and pink flowers on his shoulders and rounded stone hands.",
            "moss #5B9A6B, slate #35515A, brass #C98B3C, coral #F26B4E, gold #FFD166, cream #F7E8CB", "LVL-03-02, SCR-STORY-01, SCR-JOURNAL-01"),
    "005": ("Fen", "A small elderly round tinker, 1.1 m tall: oversized round brass goggles, a thimble-shaped teal hat, patched teal coat with cream cuffs, spring-loaded leather satchel full of keys and gears, fluffy cream eyebrows and bright clever eyes.",
            "teal #2F7D73, brass #C98B3C, cream #F7E8CB, leather #9B6A45, coral #F26B4E, deep teal #163A3B", "LVL-04-01, SCR-STORY-01, SCR-JOURNAL-01"),
}
for k, (name, desc, pal, used) in CHAR_DESC.items():
    ASSETS.append(AST(f"AST-CHAR-{k}", f"{name} character render sheet", "Character", f"Master 2.5D character sprite sheet for {name}; every animation frame derives from this identity.", "rendered_sprite", "PNG with alpha", "1024x1024 px", "bottom-centre", GP_IMPORT,
                      ["base-pose"], ORIGINAL, "AST character art",
                      f"{name} identity matches all ANM-CH-{k} rows (silhouette, palette, props); 4 px ink outline, top-left highlight, soft contact shadow; transparent corners; no text; readable at 150 px height.",
                      f"{used}, ANM-CH-{k}-*",
                      f"Full-body three-quarter side-view character render of {desc} Neutral standing pose, facing slightly right, centred with 48 px clear margin.", pal,
                      "Single character centred, full body visible, feet at bottom-centre pivot, three-quarter side view facing right, transparent background; 4 px ink outline; soft contact shadow."))
    ASSETS.append(AST(f"AST-PORTRAIT-{k}", f"{name} story portrait", "Portrait", f"Story overlay and Dream Journal portrait for {name}.", "portrait", "PNG with alpha", "600x720 px", "bottom-centre", UI_IMPORT,
                      ["neutral"], ORIGINAL, "AST portrait art",
                      f"{name} matches AST-CHAR-{k}; head and shoulders readable inside 300x360 display; transparent background; 4 px ink outline; no text; 45-degree top-left light.",
                      "SCR-STORY-01, SCR-JOURNAL-01",
                      f"Head-and-shoulders story portrait of {desc} with a gentle approachable expression, three-quarter view, warm rim light.", pal,
                      "Upper-body portrait centred, shoulders cropped at bottom edge, eyes on upper third, transparent background."))

# ------------------------------------------------------------------ gameplay objects
GP_LIST = [
    ("AST-GP-001", "Anchor Perch — Start / End Blossom", "Rest pad", "Named perch markers for the start pad and End Blossom goal.",
     ["start", "end"], "256x160 px", "bottom-centre",
     "Start perch: round cream cushion on a teal-and-brass base with a coral spring-arrow inlay. End Blossom: a cream flower-shaped pad with five soft petals, a gold centre and a brass rim, glowing gently.",
     "SCR-GAME-01, LVL-01-01..LVL-04-04",
     "A friendly perch pad; Start variant is a round launch cushion, End variant is a blooming five-petal landing flower with a warm gold centre.",
     "cream #F7E8CB, teal #2F7D73, brass #C98B3C, coral #F26B4E, gold #FFD166, ink #1E3330"),
    ("AST-GP-002", "Wood-and-brass platform", "Terrain", "Solid workshop and terrace platforms; top face is walkable.",
     ["straight", "corner"], "512x192 px", "top-centre",
     "Warm honey-wood beam platform wrapped in rounded brass end caps and a cream top inlay line, soft wood grain, bevel 8 px, 4 px ink outline; transparent background. Corner variant adds a rounded brass corner joint.",
     "SCR-GAME-01, LVL-01-01..LVL-04-04",
     "A cosy honey-wood platform with rounded brass caps, a cream top edge and gentle wood grain.",
     "wood #B97845, brass #C98B3C, cream #F7E8CB, deep teal #163A3B, ink #1E3330"),
    ("AST-GP-003", "Stone platform block", "Terrain", "Solid slate platform for archive and engine ledges.",
     ["straight"], "512x192 px", "top-centre",
     "Rounded slate-teal stone block with a cream top line, soft moss patch option baked in the corner, bevel 8 px and 4 px ink outline; transparent background.",
     "SCR-GAME-01, LVL-03-01..LVL-04-04",
     "A soft-edged slate-teal stone platform with a cream top line, a tiny moss patch and rounded corners.",
     "slate #35515A, moss #5B9A6B, cream #F7E8CB, brass #C98B3C, ink #1E3330"),
    ("AST-GP-004", "Bounce Moss pad", "Elastic surface", "Standard bouncy moss pad with teal leaf-spring marks.",
     ["idle", "squash"], "320x160 px", "bottom-centre",
     "Rounded bright-leaf-green moss pad on a brass rim with cream chevron springs, glossy highlight, 4 px ink outline; idle is gently domed, squash is flattened 18% with radiating chevrons.",
     "SCR-GAME-01, OBJ-002, LVL-01-01",
     "A soft rounded bright-green moss pad with three cream chevron marks and a brass rim.",
     "leaf #5FB26F, moss #3F8E5B, cream #F7E8CB, brass #C98B3C, ink #1E3330"),
    ("AST-GP-005", "Cloud Puff pad", "Elastic surface", "Bouncy cloud pad that adds +2.0 m/s lift.",
     ["idle", "poof"], "320x160 px", "bottom-centre",
     "Puffy cream cloud pad with a sky-blue wave pattern and an up-arrow motif, rounded lobes, soft glow; poof variant shows lobes stretched upward with tiny cream puffs.",
     "SCR-GAME-01, OBJ-003, LVL-02-02",
     "A pillowy cream cloud pad with sky-blue wave swirls and a small upward arrow motif.",
     "cream #FFF3DF, sky #8FD3E8, gold #FFD166, deep teal #163A3B, ink #1E3330"),
    ("AST-GP-006", "Still Amber pad", "Anchor surface", "Sticky amber pad that stops Pogo and lets him anchor and charge.",
     ["idle", "catch"], "320x160 px", "bottom-centre",
     "Glossy honey-amber pad with a cream honeycomb pattern and a small anchor icon, rounded drips; catch variant shows a soft ripple ring and a tiny anchor sparkle.",
     "SCR-GAME-01, OBJ-004, LVL-02-02",
     "A glossy honey-amber pad with cream honeycomb hexagons and a small anchor mark.",
     "amber #F2A93B, honey #D9902F, cream #F7E8CB, deep teal #163A3B, ink #1E3330"),
    ("AST-GP-007", "Resonant Gel ramp", "Elastic surface", "Slanted violet gel ramp with a stronger bounce (+1.5 m/s).",
     ["idle", "ring"], "384x224 px", "center pivot on contact face",
     "Translucent violet jelly ramp with concentric ripple bands, cream double-arrow motif and tiny sparkle bubbles, rounded edge; ring variant shows two expanding ripple rings.",
     "SCR-GAME-01, OBJ-005, LVL-03-03",
     "A translucent violet jelly ramp with cream ripple bands, tiny bubbles and a double-arrow motif.",
     "violet #A27BD8, bright #C7A8F0, cream #F7E8CB, sky #8FD3E8, ink #1E3330"),
    ("AST-GP-008", "Dream Membrane pad", "Elastic surface (gated)", "Dream Membrane pad that is dormant until its Relay Channel wakes it; +6.0 m/s launch.",
     ["dormant", "active"], "384x192 px", "bottom-centre",
     "Dormant: translucent pale outline with a closed-eye motif and faint dashed border. Active: glowing violet-sky membrane with a cream wave pattern, open-eye motif and four upward launch chevrons. 4 px ink outline in both states; transparent background.",
     "SCR-GAME-01, OBJ-006, LVL-02-04, LVL-04-04",
     "A floating membrane pad; dormant is a soft dashed outline, active is a bright violet-and-sky wave with launch chevrons.",
     "violet #A27BD8, sky #8FD3E8, cream #F7E8CB, gold #FFD166, ink #1E3330"),
    ("AST-GP-009", "Energy Port — Dream Bulb", "Energy Port", "Port that fills from 0 to 100 CU to trigger its linked effect.",
     ["empty", "partial", "full"], "256x256 px", "center",
     "Round brass-rimmed glass bulb on a small pedestal, cream-and-amber segmented ring; empty is dim amber, partial shows 2 of 4 segments glowing, full glows warm gold with a small check badge and soft halo.",
     "SCR-GAME-01, OBJ-007, LVL-01-02, LVL-04-01",
     "A round brass-rimmed Dream Bulb with a four-segment fill ring and a warm glass centre.",
     "brass #C98B3C, amber #F2A93B, gold #FFD166, cream #F7E8CB, ink #1E3330"),
    ("AST-GP-010", "Energy Port — Heart Spring lobe", "Energy Port", "One lobe of Odo's 2 x 150 CU heart spring.",
     ["empty", "partial", "full"], "320x256 px", "center",
     "Half of a brass-and-glass heart spring on a mossy base, six segment marks around the rim; empty dim coral, partial three segments glowing, full bright coral-gold with a gentle pulse halo.",
     "SCR-GAME-01, OBJ-008, LVL-03-02",
     "A rounded half-heart spring lobe of brass and glass with segment marks around its rim and a soft inner glow.",
     "brass #C98B3C, coral #F26B4E, gold #FFD166, moss #5B9A6B, cream #F7E8CB, ink #1E3330"),
    ("AST-GP-011", "Energy Port — Spring Engine core", "Energy Port", "300 CU engine core for the finale.",
     ["empty", "partial", "full"], "384x384 px", "center",
     "A large round brass heart-coil around a glass core with three wide 100 CU ring segments and moss accents; empty is dark teal glass, partial shows one or two rings glowing, full blooms bright gold with radiating dream petals.",
     "SCR-GAME-01, OBJ-009, LVL-04-04",
     "A big heart-shaped brass coil engine core with three ring segments and a glass centre, moss tucked into the rivets.",
     "brass #C98B3C, gold #FFD166, coral #F26B4E, moss #5B9A6B, deep teal #163A3B, ink #1E3330"),
    ("AST-GP-012", "Relay Switch", "Relay", "Channel A/B/C relay switch hit in flight.",
     ["A", "B", "C", "spent"], "256x256 px", "center",
     "Round spring-bud switch with channel colour and shape: A coral with a cream triangle, B violet with a cream star, C teal with a cream circle; spent variant is dim cream-grey with a closed bud and check notch. 4 px ink outline; transparent background.",
     "SCR-GAME-01, OBJ-010, LVL-01-04, LVL-02-04, LVL-03-03",
     "A glowing spring-bud relay switch marked by a channel symbol: coral triangle, violet star or teal circle; spent variant dims gently.",
     "coral #F26B4E, violet #A27BD8, teal #2F7D73, cream #F7E8CB, gold #FFD166, ink #1E3330"),
    ("AST-GP-013", "Relay Launcher", "Relay", "Spring mount that throws its movable parcel when its channel fires.",
     ["A", "B", "C"], "320x224 px", "bottom-centre",
     "Coiled brass spring pedestal with a shallow cradle cup on top and a small channel badge (A coral triangle, B violet star, C teal circle); 4 px ink outline; transparent background.",
     "SCR-GAME-01, OBJ-011, LVL-01-04, LVL-04-02",
     "A compact brass coil launcher pedestal with a cradle cup and a coloured channel badge.",
     "brass #C98B3C, teal #2F7D73, coral #F26B4E, violet #A27BD8, cream #F7E8CB, ink #1E3330"),
    ("AST-GP-014", "Setter Socket", "Placement socket", "Mount for a placed Pocket Spring.",
     ["empty", "filled"], "256x160 px", "bottom-centre",
     "Brass-and-teal mount plate with a dashed spring outline and a small arrow showing fixed launch direction; filled shows a bright teal Pocket Spring seated on the mount with its arrow glowing cream-gold.",
     "SCR-GAME-01, OBJ-012, LVL-01-03",
     "A low brass mount plate with a teal cushion and a printed arrow; empty shows a dashed spring outline.",
     "brass #C98B3C, teal #2F7D73, cream #F7E8CB, coral #F26B4E, ink #1E3330"),
    ("AST-GP-015", "Pocket Spring", "Placement item", "Portable spring Pogo carries and places in sockets.",
     ["carried", "placed"], "256x192 px", "bottom-centre",
     "Chunky pocket-sized teal-and-cream coil spring on a coral base with tiny brass corner rivets; carried variant is compact with a small handle loop; placed variant is fully expanded with a cream arrow inlay.",
     "SCR-GAME-01, SCR-LEVEL-INTRO-01, OBJ-012, LVL-01-03",
     "A chunky teal-and-cream coil spring with a coral base and a little brass rim, sized to look portable.",
     "teal #2F7D73, cream #F7E8CB, coral #F26B4E, brass #C98B3C, ink #1E3330"),
    ("AST-GP-016", "Movable Parcel", "Movable body", "Relay-launched body variants: bell clapper, seed parcel and gear parcel.",
     ["bell-clapper", "seed-parcel", "gear-parcel"], "256x256 px", "center",
     "Three round/movable parcel sprites: bell clapper is a coral-and-brass rounded hammer with a cream chevron; seed parcel is a golden-green seed pod with leaf wraps; gear parcel is a chunky brass cog with a coral centre and cream chevron. 4 px ink outline; transparent background.",
     "SCR-GAME-01, OBJ-013, LVL-01-04, LVL-02-03, LVL-04-02",
     "A friendly movable parcel with a clear silhouette and cream chevron stripe: bell clapper, seed pod or brass gear.",
     "coral #F26B4E, brass #C98B3C, golden green #A8C45B, cream #F7E8CB, deep teal #163A3B, ink #1E3330"),
    ("AST-GP-017", "Impact Cradle", "Goal receiver", "Cup that locks a matching flying parcel and triggers its channel/goal.",
     ["empty", "locked"], "256x192 px", "bottom-centre",
     "Brass-and-cream shallow cradle cup with a soft star-pattern cushion; empty is open with a dashed circle, locked holds a glowing cream check-seal and small gold sparks.",
     "SCR-GAME-01, OBJ-014, LVL-01-04",
     "A shallow brass cradle cup with a star cushion; locked shows a warm check-seal and tiny sparks.",
     "brass #C98B3C, cream #F7E8CB, gold #FFD166, coral #F26B4E, ink #1E3330"),
    ("AST-GP-018", "Siphon Root", "Hazard / suppression", "Thorny root that suppresses Pogo's charging inside its ring until its relay fires.",
     ["active", "dormant"], "320x320 px", "bottom-centre",
     "A curled brass-and-violet briar root like a gentle drinking straw, with a smooth glass bulb and soft spiral suction lines in active state; dormant state relaxes, lines vanish and a tiny sleepy check-mark sits on the bulb. No sharp or frightening thorns; rounded tips.",
     "SCR-GAME-01, OBJ-015, LVL-03-01..LVL-04-04",
     "A rounded brass-and-violet briar root shaped like a friendly drinking straw, with a glass bulb and soft spiral lines.",
     "violet #5B4A8A, brass #C98B3C, sky #8FD3E8, cream #F7E8CB, deep teal #163A3B, ink #1E3330"),
    ("AST-GP-019", "Launch Gate", "Gate", "Gate that opens when its linked port fills or its channel fires.",
     ["closed", "open"], "256x384 px", "bottom-centre",
     "Rounded workshop gate of honey-wood and brass with a cream spring-coil motif; closed shows a solid centre with a small circular lock badge, open slides into a compact brass arch with a check notch. 4 px ink outline; transparent background.",
     "SCR-GAME-01, OBJ-016, LVL-01-02, LVL-03-01..LVL-04-04",
     "A rounded wooden-and-brass gate with a cream coil pattern and a circular lock badge.",
     "wood #B97845, brass #C98B3C, teal #2F7D73, cream #F7E8CB, ink #1E3330"),
    ("AST-GP-020", "Dream Bridge", "Bridge", "Retracted/extended bridge segment extended by Relay B.",
     ["retracted", "extended"], "512x160 px", "center",
     "Living bridge segment of braided mint leaf-vines and rounded brass ribs with tiny cream blossoms; retracted is a compact rolled coil, extended is a gently arched solid walkway with blossoms open.",
     "SCR-GAME-01, OBJ-017, LVL-02-04, LVL-04-02",
     "A braided leaf-green vine bridge with rounded brass ribs and tiny cream blossoms.",
     "leaf #6FB07A, moss #5B9A6B, brass #C98B3C, cream #F7E8CB, gold #FFD166, ink #1E3330"),
    ("AST-GP-021", "Waking Bell", "Story landmark", "Workshop bell that rings when the Bell Clapper locks.",
     ["dormant", "ringing"], "384x448 px", "top-centre",
     "A large rounded brass-and-cream workshop bell with a coral clapper visible at its mouth, a teal yoke and tiny coil decorations; dormant is calm, ringing has golden ring arcs and small star sparks around the rim.",
     "SCR-GAME-01, SCR-RESTORE-01, LVL-01-04",
     "A large friendly brass-and-cream bell with a coral clapper and teal yoke, with coil decorations.",
     "brass #C98B3C, cream #F7E8CB, coral #F26B4E, teal #2F7D73, gold #FFD166, ink #1E3330"),
    ("AST-GP-022", "Spring Engine", "Story landmark", "The original Spring Engine at the finale.",
     ["dormant", "awake"], "768x640 px", "bottom-centre",
     "A colossal heart-shaped brass-and-moss spring machine with concentric coil rings, a glass core and rounded gear hands; dormant is dark teal with dim amber ring marks, awake blooms in gold and rose with dream petals and open concentric rings. No scary mechanical eyes or weapons.",
     "SCR-GAME-01, SCR-RESTORE-01, LVL-04-04",
     "A colossal heart-shaped brass spring engine wrapped in moss, with concentric coil rings, a glass core and rounded gears.",
     "brass #C98B3C, gold #FFD166, rose #F5A18C, moss #5B9A6B, deep teal #163A3B, ink #1E3330"),
]
for (id, name, cat, purpose, variants, size, pivot, desc, used, d, pal) in GP_LIST:
    ASSETS.append(AST(id, name, cat, purpose, "rendered_sprite", "PNG with alpha", size, pivot, GP_IMPORT,
                      variants, ORIGINAL, "AST gameplay art",
                      f"{name} matches its variant list; 4 px #1E3330 outline, top-left 45-degree highlight, 2-4 layered depth, soft drop shadow; transparent corners; no baked text; readable at 96 px; colourblind pattern/icon visible where relevant.",
                      used, d, pal, "Isolated game object centred with 24 px clear margin; top-left fixed lighting; contact shadow included on its own layer."))

# ------------------------------------------------------------------ VFX
VFX_LIST = [
    ("AST-VFX-001", "Reward step 1 spark", ["step1"], "128x128 px", "Four amber rings (#FFD166) with a cream core expanding at a small success point.", "SCR-GAME-01, DM-002", "amber #FFD166, cream #F7E8CB, ink #1E3330"),
    ("AST-VFX-002", "Reward step 2 pop ring", ["step2"], "192x192 px", "Eight-point sun-gold ring (#FFD166 to #FFE8A3) with small cream sparks.", "SCR-GAME-01, DM-003", "gold #FFD166, pale gold #FFE8A3, cream #F7E8CB"),
    ("AST-VFX-003", "Reward step 3 burst petals", ["step3"], "256x256 px", "Twelve orange-gold petals (#F2A93B / #FFD166) spiralling around a cream core.", "SCR-GAME-01, DM-004..DM-006", "amber #F2A93B, gold #FFD166, cream #F7E8CB"),
    ("AST-VFX-004", "Reward step 4 chain bloom", ["step4"], "320x320 px", "Coral-rose spiral ribbon (#F26B4E / #FF9C7A) with a ring of petals and small mint sparks.", "SCR-GAME-01, DM-007..DM-009", "coral #F26B4E, bright #FFB199, mint #8FE0C4, cream #F7E8CB"),
    ("AST-VFX-005", "Reward step 5 payoff burst", ["step5"], "512x512 px", "Rose-gold full ring burst with 24 petals, five-point cream check-medallion halo and tiny stars; element-local, no full-screen flash.", "SCR-SOLVED-01, DM-010..DM-014", "rose-gold #FF8E7A, gold #FFD166, cream #FFF3DF, deep teal #163A3B"),
    ("AST-VFX-006", "Reward step 6 dream bloom", ["step6"], "768x768 px", "Wide dawn-gold and mint dream bloom with 36 rounded petals, a heart-coil silhouette and drifting ivory motes; element-local glow.", "SCR-RESTORE-01, SCR-DREAMKEEPER-01, DM-015..DM-018", "gold #FFD166, mint #8FE0C4, rose #F5A18C, ivory #FFF3DF"),
    ("AST-VFX-007", "Launch streak", ["base"], "512x128 px", "A warm coral-and-gold motion streak with three rounded speed lines and tiny cream dust puffs behind a launch point.", "SCR-GAME-01, ANM-GP-010", "coral #F26B4E, gold #FFD166, cream #F7E8CB"),
    ("AST-VFX-008", "Charge shimmer", ["low", "full"], "256x256 px", "A ring of inward-curving cream/gold energy lines around a compressing spring; full variant adds a second brighter ring and small gold sparks.", "SCR-GAME-01, ANM-CH-001-charge-loop, ANM-CH-001-full-charge", "cream #F7E8CB, gold #FFD166, coral #F26B4E"),
    ("AST-VFX-009", "Transfer stream", ["send"], "384x192 px", "A ribbon of three amber stream lines and tiny spring-coil bullets travelling from Pogo toward a port; no arrows that look like projectiles.", "SCR-GAME-01, ANM-GP-014", "amber #F2A93B, gold #FFD166, cream #F7E8CB"),
    ("AST-VFX-010", "Relay pulse", ["A", "B", "C"], "384x384 px", "Expanding channel-coloured pulse ring with channel symbol pattern: A coral triangles, B violet stars, C teal circles; cream inner ring.", "SCR-GAME-01, ANM-GP-018..020", "coral #F26B4E, violet #A27BD8, teal #2F7D73, cream #F7E8CB"),
    ("AST-VFX-011", "Elastic surface impact", ["moss", "cloud", "amber", "gel", "membrane"], "256x256 px", "Five small impact puffs: moss = green chevrons, cloud = cream puff cloud, amber = honey ripple, gel = violet concentric rings, membrane = sky-violet launch petals.", "SCR-GAME-01, ANM-VFX-007..011", "leaf #5FB26F, cream #FFF3DF, amber #F2A93B, violet #A27BD8, sky #8FD3E8"),
    ("AST-VFX-012", "Cradle lock sparkle", ["base"], "192x192 px", "A neat cream star-check seal with four tiny gold sparks and a brass ring, matching the cradle lock state.", "SCR-GAME-01, ANM-GP-026", "cream #F7E8CB, gold #FFD166, brass #C98B3C"),
    ("AST-VFX-013", "Siphon wisps", ["active"], "384x384 px", "Soft violet spiral wisps curling inward around a Siphon Root ring, with a small cream lock motif at the ring edge; never a heavy dark fog.", "SCR-GAME-01, ANM-GP-024, SCR-GAME-01 siphon lock icon", "violet #5B4A8A, bright #B49BEA, cream #F7E8CB, sky #8FD3E8"),
    ("AST-VFX-014", "Dream petals", ["base"], "512x512 px", "A loose swirl of rounded ivory, gold and rose petals with tiny star motes, used for dream launches and restoration accents.", "SCR-RESTORE-01, SCR-STORY-01, ANM-WORLD-001..008", "ivory #FFF3DF, gold #FFD166, rose #F5A18C, leaf #6FB07A"),
    ("AST-VFX-015", "Tutorial pulse ring", ["base"], "256x256 px", "A calm double dashed cream-and-gold ring with four small corner ticks, used to highlight a target without motion when reduced motion is on.", "SCR-TUTORIAL-01, SCR-HINT-01", "cream #F7E8CB, gold #FFD166, deep teal #163A3B"),
]
for id, name, variants, size, desc, used, pal in VFX_LIST:
    ASSETS.append(AST(id, name, "VFX", f"Game-feel VFX layer for {name.lower()}.", "vfx", "PNG with alpha", size, "center", VFX_IMPORT,
                      variants, ORIGINAL, "AST VFX art",
                      "Layered soft-edged VFX with transparent background; no full-screen flash; element-local glow; readable on both calm base colours and bright restored scenes; no baked text; 4 px outline on any solid shape.",
                      used, desc, pal, "Centred effect with 16 px fade margin; additive-friendly bright core over normal-blend base; no opaque background."))

# ------------------------------------------------------------------ UI
def U(id, name, purpose, variants, size, desc, used, pal=GLOBAL_PAL, atlas="UI atlas 2048, padding 4 px, no mipmaps", rep="ui"):
    return AST(id, name, "UI" if rep == "ui" else "Icon", purpose, rep, "PNG with alpha", size, "center", UI_IMPORT,
               variants, ORIGINAL, "AST UI art",
               "Matches every variant state; layered 2.5D panel/button look with top-left 45-degree highlight, bevel, soft shadow and 4 px ink outline; no baked letters or numbers; non-colour state cue (icon, shape, fill or text label supplied by UI); transparent corners; 9-slice-safe edges where noted.",
               used, desc, pal, "Centred component/icon with 16 px safe margin inside its 9-slice or icon cell; fixed top-left key light; consistent bevel and shadow tokens; no text.", atlas)


UI_LIST = [
    ("AST-UI-001", "Primary button (9-slice)", "Main call-to-action buttons on all screens.", ["default", "focus", "hover", "pressed", "disabled"], "512x160 px", "Raised warm coral button with cream inner border, brass bevel 8 px and soft drop shadow; focus variant adds a deep-teal-and-gold double focus ring (3 px #0E3B3D outer keyline + 3 px #FFD166 inner ring); hover lifts 2 px; pressed shifts down 8 px; disabled desaturates to warm grey with a small lock notch.", "SCR-SPLASH-01..SCR-DREAMKEEPER-01", "coral #F26B4E, cream #F7E8CB, brass #C98B3C, sky #8FD3E8, ink #1E3330"),
    ("AST-UI-002", "Secondary button (9-slice)", "Secondary actions and cards.", ["default", "focus", "hover", "pressed", "disabled"], "512x160 px", "Raised cream-and-teal button with a 6 px bevel, soft shadow and coral accent strip; same state treatments as primary with a 6 px press travel.", "SCR-MENU-01..SCR-DREAMKEEPER-01", "cream #F7E8CB, teal #2F7D73, coral #F26B4E, brass #C98B3C, ink #1E3330"),
    ("AST-UI-003", "Icon button (9-slice)", "Compact square icon buttons (pause, hint, back, settings).", ["default", "focus", "hover", "pressed", "disabled"], "128x128 px", "Round-cream icon button with brass rim and 6 px bevel; states follow primary/secondary depth, and the icon itself is supplied by separate icon assets.", "SCR-GAME-01, SCR-MAP-01, SCR-SETTINGS-01", "cream #F7E8CB, brass #C98B3C, teal #2F7D73, ink #1E3330"),
    ("AST-UI-004", "Tab button", "Chapter, Journal and Settings tabs.", ["default", "focus", "selected"], "384x112 px", "Cream rounded tab with teal bottom lip; selected raises 4 px, gains a gold underline and a check-notch corner.", "SCR-MAP-01, SCR-JOURNAL-01, SCR-SETTINGS-01", "cream #F7E8CB, teal #2F7D73, gold #FFD166, brass #C98B3C, ink #1E3330"),
    ("AST-UI-005", "Toggle switch", "Accessibility, haptics and setting toggles.", ["off", "on", "focus"], "192x96 px", "Teal track with cream knob, check icon on the on-side and cross icon on the off-side; focus adds deep-teal-and-gold double focus ring; independent of colour.", "SCR-SETTINGS-01", "teal #2F7D73, cream #F7E8CB, coral #F26B4E, gold #FFD166, sky #8FD3E8, ink #1E3330"),
    ("AST-UI-006", "Slider parts", "Volume sliders and any numeric settings.", ["track", "thumb-default", "thumb-focus", "thumb-disabled"], "512x64 px track; 64x64 px thumb", "Cream-and-teal track with five tick grooves and a round brass-rimmed thumb; focus thumb has deep-teal-and-gold double focus ring; disabled thumb is warm grey with a lock notch.", "SCR-SETTINGS-01", "cream #F7E8CB, teal #2F7D73, brass #C98B3C, sky #8FD3E8, ink #1E3330"),
    ("AST-UI-007", "Panel frame (9-slice)", "Panels, modals and toasts across the UI.", ["panel", "modal", "toast"], "768x512 px", "Warm cream layered panel with teal border, brass corner rivets and ELEV-2 shadow; modal is taller with ELEV-3 shadow and a soft amber top band; toast is compact with ELEV-3 shadow and a gold accent strip.", "SCR-MENU-01..SCR-DREAMKEEPER-01", GLOBAL_PAL),
    ("AST-UI-008", "Card frame", "Level cards, journal cards and setting groups.", ["default", "selected", "error"], "640x480 px", "Cream card with 6 px teal bevel, rounded corners and soft shadow; selected raises 3 px with gold border and check corner; error adds a coral rounded rim and friendly-warning icon space, not a harsh alarm.", "SCR-MAP-01, SCR-JOURNAL-01, SCR-SETTINGS-01", GLOBAL_PAL),
    ("AST-UI-009", "Level node medallion", "Dream Map level buttons and chapter select.", ["locked", "available", "current", "one-spark", "two-sparks", "three-sparks"], "160x160 px", "Round storybook medallion: locked is dim teal with lock icon and dashed rim; available has an open launch-arc icon; current has a glowing gold beacon ring; completion states add one, two or three spark badges and check notch.", "SCR-MAP-01, SCR-LEVEL-INTRO-01", "teal #2F7D73, cream #F7E8CB, brass #C98B3C, gold #FFD166, coral #F26B4E, ink #1E3330"),
    ("AST-UI-010", "Chapter banner", "Dream Map chapter headers and restoration cards.", ["story", "chapter", "finale"], "1024x256 px", "Cream-and-teal ribbon banner with brass caps; story uses cream ribbon, chapter adds gold corners, finale adds rose-gold glow and star corners; no text baked in.", "SCR-MAP-01, SCR-RESTORE-01, SCR-JOURNAL-01", GLOBAL_PAL),
    ("AST-UI-011", "Story dialogue frame (9-slice)", "SCR-STORY-01 bottom dialogue box.", ["base"], "1280x320 px", "Wide cream card with a teal top border, brass corner curls, ELEV-2 shadow and a clear 2-line text zone; side notch for speaker portrait.", "SCR-STORY-01", GLOBAL_PAL),
    ("AST-UI-012", "Portrait frame (9-slice)", "Story and journal portrait frame.", ["base"], "512x512 px", "Rounded arch frame in cream and brass with a soft inner shadow and a small leaf corner motif; transparent centre for the portrait.", "SCR-STORY-01, SCR-JOURNAL-01", "cream #F7E8CB, brass #C98B3C, leaf #6FB07A, teal #2F7D73, ink #1E3330"),
    ("AST-UI-013", "Journal page frame", "Dream Journal character pages.", ["locked", "open"], "960x720 px", "Layered cream book page with teal stitched spine, brass corners and a page ribbon; locked shows a friendly seal and soft dim overlay, open reveals a clean text/portrait area.", "SCR-JOURNAL-01", GLOBAL_PAL),
    ("AST-UI-014", "Tooltip frame (9-slice)", "Context tips and disabled-action explanations.", ["base"], "512x192 px", "Compact cream tooltip with teal border, ELEV-3 shadow and a small pointer tail bottom-centre; no text baked in.", "SCR-GAME-01..SCR-JOURNAL-01", GLOBAL_PAL),
    ("AST-UI-015", "Loading spinner emblem", "Boot and level load indicator.", ["base"], "128x128 px", "A small brass-and-coral spring spiral ring with three cream dots, designed to rotate; reduced-motion swaps to a static three-dot emblem.", "SCR-SPLASH-01, SCR-LEVEL-INTRO-01", "brass #C98B3C, coral #F26B4E, cream #F7E8CB, ink #1E3330"),
    ("AST-UI-016", "Focus ring", "Keyboard and gamepad focus indicator.", ["base"], "256x256 px", "Rounded double ring: 3 px deep teal #0E3B3D outer keyline and 3 px gold #FFD166 inner ring, soft outer glow; 9-slice frame over any focused component.", "SCR-MENU-01..SCR-DREAMKEEPER-01", "sky #8FD3E8, cream #F7E8CB, ink #1E3330"),
    ("AST-UI-017", "Input glyph sheet", "Controller and keyboard button glyphs shown in prompts.", ["sheet"], "1024x512 px", "Four rows of rounded keycap/button glyph shapes: mouse left/right/move, keyboard E/F/H/R/Space/Esc/arrows, gamepad A/B/X/Y/Start/Back/right-stick; symbols are icons only (no words or letters except the allowed keycap letters E, F, H, R).", "SCR-TUTORIAL-01, SCR-GAME-01, SCR-SETTINGS-01", "cream #F7E8CB, teal #2F7D73, coral #F26B4E, sky #8FD3E8, ink #1E3330"),
    ("AST-UI-018", "Charge meter frame", "HUD charge meter surround.", ["base"], "384x160 px", "Rounded cream-and-brass arc meter frame with a small spring-coil icon at its base and ELEV-2 shadow; transparent centre; no numbers baked in.", "SCR-GAME-01, SCR-TUTORIAL-01", "cream #F7E8CB, brass #C98B3C, teal #2F7D73, coral #F26B4E, ink #1E3330"),
    ("AST-UI-019", "Charge fill segments", "Segmented fill inside the charge meter.", ["low", "mid", "full"], "256x128 px", "Leaf-amber-to-gold segmented fill: low is one-third amber, mid is two-thirds gold-amber, full is all segments glowing bright gold with tiny sparks.", "SCR-GAME-01, ANM-UI-010-charge-fill", "amber #F2A93B, gold #FFD166, cream #F7E8CB, ink #1E3330"),
    ("AST-UI-020", "Stored charge pip", "Ten small pips showing current CU in tens.", ["empty", "full"], "64x64 px", "Small round coil pip; empty is cream outline with dashed centre, full is coral-and-gold bright with a tiny spring mark.", "SCR-GAME-01, SCR-TUTORIAL-01", "coral #F26B4E, gold #FFD166, cream #F7E8CB, ink #1E3330"),
    ("AST-UI-021", "Spark badge", "Level and map Spark mastery badges.", ["empty", "one", "two", "three"], "128x128 px", "Round star-spark medallion: empty is dashed cream outline with a dot; one, two and three show filled gold stars with check notches and increasing halo; non-colour count shape.", "SCR-MAP-01, SCR-SOLVED-01, SCR-JOURNAL-01", "gold #FFD166, cream #F7E8CB, coral #F26B4E, ink #1E3330"),
    ("AST-UI-022", "Pocket Spring kit icon", "HUD count of available Pocket Spring kits.", ["idle", "placed"], "128x128 px", "Small brass-and-teal spring icon; idle is bright with a cream outline, placed is dimmed with a small tick badge.", "SCR-GAME-01, SCR-LEVEL-INTRO-01", "teal #2F7D73, cream #F7E8CB, brass #C98B3C, ink #1E3330"),
    ("AST-UI-023", "Port progress ring", "World-space and HUD fill ring for Energy Ports.", ["empty", "partial", "full"], "128x128 px", "Segmented circular ring around a small bulb icon; empty dashed, partial two of four segments warm amber, full bright gold with check notch.", "SCR-GAME-01, ANM-UI-012-port-ring", "amber #F2A93B, gold #FFD166, cream #F7E8CB, ink #1E3330"),
    ("AST-UI-024", "HUD objective strip (9-slice)", "Compact goal reminder under the level title.", ["open", "complete"], "640x96 px", "Cream pill strip with teal edge; open shows a small open-launch icon, complete shows a gold check badge and warm border.", "SCR-GAME-01", GLOBAL_PAL),
    ("AST-UI-025", "Aim reticle", "Aim cursor and context prompts on the play field.", ["aim", "valid", "blocked", "transfer", "place"], "128x128 px", "Soft cream-and-gold reticle ring; valid adds small mint check tick, blocked adds coral cross, transfer shows a tiny amber energy dot, place shows a tiny teal spring mark. Shape + icon backup for every colour.", "SCR-GAME-01, SCR-TUTORIAL-01", "cream #F7E8CB, gold #FFD166, mint #8FE0C4, coral #F26B4E, teal #2F7D73, ink #1E3330"),
    ("AST-UI-026", "Trajectory preview dot", "Dotted predicted launch arc.", ["dot"], "32x32 px", "Small rounded cream dot with a soft gold rim, 60% opacity in standard preview and 90% in extended preview.", "SCR-GAME-01, ANM-UI-013-preview-dots", "cream #F7E8CB, gold #FFD166"),
    ("AST-UI-027", "Hint tier pill", "Three-tier hint indicator in the Hint panel.", ["tier1", "tier2", "tier3"], "256x80 px", "Small rounded pill with 1, 2 or 3 lit pips and an icon for goal clue, route clue or ghost-arc preview; non-colour pip count.", "SCR-HINT-01", "cream #F7E8CB, teal #2F7D73, gold #FFD166, coral #F26B4E, ink #1E3330"),
    ("AST-UI-028", "Tutorial hand", "Tutorial gesture cue for charge and release.", ["tap", "hold", "release"], "256x256 px", "A soft cream glove-hand icon with a rounded finger and motion ticks: tap, hold (with coil ring) or release (with upward arrow); friendly, no pointing finger aggression.", "SCR-TUTORIAL-01", "cream #F7E8CB, coral #F26B4E, gold #FFD166, ink #1E3330"),
    ("AST-UI-029", "Tutorial arrow", "Tutorial route or bounce arrow.", ["bounce", "path"], "256x128 px", "Rounded dotted gold arrow; bounce variant curves off a small teal pad, path variant is a simple gentle curve ending in a rounded arrowhead.", "SCR-TUTORIAL-01, SCR-HINT-01", "gold #FFD166, teal #2F7D73, cream #F7E8CB, ink #1E3330"),
    ("AST-UI-030", "Recoil comfort icon", "Gentle icon on the Recoil card.", ["soft"], "256x256 px", "A rounded teal-and-cream cushion with a small spring spiral bouncing back upward; calm, not an error cross or skull.", "SCR-RECOIL-01", "teal #2F7D73, cream #F7E8CB, coral #F26B4E, gold #FFD166, ink #1E3330"),
    ("AST-UI-031", "Journal medallion", "Cast status medallions on the Journal tabs and Dream Map.", ["locked", "unlocked", "restored"], "192x192 px", "Round portrait medallion: locked has a soft leaf cover and lock icon, unlocked shows a plain brass ring, restored adds a gold halo and small star bottom badge.", "SCR-JOURNAL-01, SCR-MAP-01", "brass #C98B3C, cream #F7E8CB, gold #FFD166, leaf #6FB07A, teal #2F7D73, ink #1E3330"),
    ("AST-UI-032", "Save check icon", "Progress saved toast and save recovery UI.", ["saved"], "128x128 px", "Cream circle with a warm gold check and small spring tick marks; no text.", "SCR-SOLVED-01, SCR-RESTORE-01, SCR-SAVE-RECOVERY-01", "cream #F7E8CB, gold #FFD166, teal #2F7D73, ink #1E3330"),
    ("AST-UI-033", "Friendly warning icon", "Validation, storage and friendly error dialogs.", ["base"], "128x128 px", "Rounded amber triangle with soft corners, cream centre and a small exclamation mark rendered as a shape; never red-siren styling.", "SCR-SAVE-RECOVERY-01, SCR-SETTINGS-01", "amber #F2A93B, cream #F7E8CB, deep teal #163A3B, ink #1E3330"),
    ("AST-UI-034", "Check and cross badge", "Valid/invalid, completed and locked reasons.", ["check", "cross"], "128x128 px", "Round cream badge with a rounded mint check or coral cross; always paired with text in UI.", "SCR-GAME-01, SCR-SETTINGS-01, SCR-HINT-01", "cream #F7E8CB, mint #8FE0C4, coral #F26B4E, ink #1E3330"),
    ("AST-UI-035", "Pause icon", "HUD pause button glyph.", ["default", "focus", "pressed"], "128x128 px", "Two rounded cream pause bars in a teal circle with brass rim; focus adds the deep-teal-and-gold focus ring; pressed shifts down 6 px.", "SCR-GAME-01", "cream #F7E8CB, teal #2F7D73, brass #C98B3C, sky #8FD3E8, ink #1E3330"),
    ("AST-UI-036", "Hint icon", "HUD and Hint panel hint glyph.", ["default", "focus", "pressed"], "128x128 px", "A small glowing cream lightbulb shaped like a spring coil inside a teal circle; focus adds the deep-teal-and-gold focus ring; pressed 6 px travel.", "SCR-GAME-01, SCR-HINT-01", "cream #F7E8CB, teal #2F7D73, gold #FFD166, sky #8FD3E8, ink #1E3330"),
    ("AST-UI-037", "Back icon", "Back/close glyph for menus and overlays.", ["default", "focus", "pressed"], "128x128 px", "A rounded cream arrow curving left inside a teal circle with brass rim; focus adds the deep-teal-and-gold focus ring; pressed 6 px travel.", "SCR-MAP-01..SCR-SETTINGS-01", "cream #F7E8CB, teal #2F7D73, brass #C98B3C, sky #8FD3E8, ink #1E3330"),
    ("AST-UI-038", "Colourblind pattern overlay", "Pattern layer over gameplay surfaces, relays and siphons.", ["moss", "cloud", "amber", "gel", "membrane", "channel-A", "channel-B", "channel-C"], "256x256 px", "Tileable cream transparent pattern overlays: moss chevrons, cloud waves, amber hexagons, gel rings, membrane starbursts, and channel-A triangles, channel-B stars, channel-C circles; 55% opacity; no colour fill.", "SCR-GAME-01, SCR-SETTINGS-01", "cream #F7E8CB, deep teal #163A3B"),
    ("AST-UI-039", "High-contrast overlay", "High-contrast outline layer for gameplay objects and UI.", ["base"], "256x256 px", "A bold 6 px white-and-deep-teal double outline tile for 9-slice framing; transparent centre; supports high-contrast mode without changing object silhouettes.", "SCR-GAME-01..SCR-SETTINGS-01", "white #FFFFFF, deep teal #102B2C"),
    ("AST-UI-040", "Mouse cursor set", "Cursors for menu, aim and interactable prompts.", ["default", "aim", "interact"], "64x64 px, 3 frames", "Three rounded cursors: default cream pointer with ink outline, aim gold reticle with small dot, interact cream hand-pointer with a coral spark.", "SCR-MENU-01..SCR-GAME-01", "cream #F7E8CB, gold #FFD166, coral #F26B4E, ink #1E3330"),
    ("AST-UI-041", "Restored stamp", "Restoration card stamp and Map completed seal.", ["restored"], "256x128 px", "A soft rounded brass-and-gold stamp with a leaf-launch emblem and check notch, 9-slice-free, no baked words.", "SCR-RESTORE-01, SCR-MAP-01", "brass #C98B3C, gold #FFD166, cream #F7E8CB, leaf #6FB07A, ink #1E3330"),
    ("AST-UI-042", "Dreamkeeper badge", "Meta mastery badge on Dream Journal and Dreamkeeper screen.", ["locked", "earned"], "256x256 px", "A round medallion showing Pogo silhouetted against a gold spring sun with a 48-dot spark ring; locked is dim teal with a dashed ring, earned is bright gold-and-coral with tiny petals.", "SCR-JOURNAL-01, SCR-DREAMKEEPER-01", "gold #FFD166, coral #F26B4E, teal #2F7D73, cream #F7E8CB, ink #1E3330"),
]
for id, name, purpose, variants, size, desc, used, pal in UI_LIST:
    ASSETS.append(U(id, name, purpose, variants, size, desc, used, pal))

# ------------------------------------------------------------------ fonts (source-only)
FONTS = [
    ("AST-FONT-001", "Fredoka", "Display and heading font", "SIL Open Font License 1.1 (licence proof pending in LIC register)", "TTF/OTF; weights 500, 600, 700; Latin Extended; TextMeshPro dynamic SDF asset", "All headings, buttons, chapter banners, logo-support type, level names", "Source only — no prompt"),
    ("AST-FONT-002", "Nunito Sans", "Body and UI font", "SIL Open Font License 1.1 (licence proof pending in LIC register)", "TTF/OTF; weights 400, 600, 700; Latin Extended; TextMeshPro dynamic SDF asset", "Body text, captions, story lines, HUD values, settings, credits", "Source only — no prompt"),
]

# ------------------------------------------------------------------ store and launch assets
def ST(id, name, spec, purpose, used_in, desc, palette, composition, acceptance, negative=None):
    return {"id": id, "name": name, "spec": spec, "purpose": purpose, "used_in": used_in,
            "desc": desc, "palette": palette, "composition": composition,
            "acceptance": acceptance,
            "negative": negative or "No misspelled text, no misleading gameplay, no existing IP, no watermark, no photoreal 3D render, no off-palette colours, no flat unshaded shapes, no gambling or purchase imagery."}


STORE = [
    ST("STORE-001", "Steam header capsule", "920x430 px PNG, sRGB, no alpha", "Steam store header capsule.",
       "Steam store page", "Pogo springing from a brass springboard toward a bright floating island, with Pip flying overhead, Sprig's bridge tree in the distance and the Spring Engine glowing on the horizon; exact wordmark 'SPRINGBOARD CHALLENGE' and subtitle 'The Little Thing That Could'.",
       "deep teal #163A3B, teal #2F7D73, coral #F26B4E, cream #F7E8CB, gold #FFD166, sky #8FD3E8", "Wide side-view scene; Pogo large at right-centre mid-launch, logo lockup left; clear silhouette; 40 px safe margin.",
       "Reads at 460x215 and 920x430; exact title spelling; Pogo and spring identity clear; no gameplay UI baked in beyond clean HUD-free art."),
    ST("STORE-002", "Steam small capsule", "462x174 px PNG, sRGB", "Steam small capsule and library row.",
       "Steam store and library", "Close crop of Pogo compressed on a coral-teal spring pad with a golden launch arc rising into a warm cream sky and a small floating island silhouette; no tagline, emblem only.",
       "deep teal #163A3B, coral #F26B4E, cream #F7E8CB, gold #FFD166, leaf #6FB07A", "Centred emblem; Pogo head and spring pad occupy 70% height; title emblem small at top-left; safe margin 24 px.",
       "Readable at 231x87 and 462x174; Pogo silhouette recognisable; no text smaller than 18 px at 462 width."),
    ST("STORE-003", "Steam library capsule", "600x900 px PNG, sRGB", "Steam library vertical capsule.",
       "Steam library", "Vertical storybook poster: Pogo looking up at a towering golden Spring Engine while the silhouettes of Pip, Sprig, Odo and Fen gather at the base; cream clouds and floating islands rise behind; exact wordmark at the bottom.",
       "deep teal #163A3B, gold #FFD166, coral #F26B4E, cream #F7E8CB, rose #F5A18C, leaf #6FB07A", "Portrait poster, engine upper half, characters lower third, logo lockup bottom; eye path from Pogo to engine.",
       "Exact title spelling at display size; no cut-off characters; strong thumbnail read at 200x300."),
    ST("STORE-004", "Steam library hero", "3840x1240 px PNG, sRGB", "Steam library hero banner.",
       "Steam library", "Panoramic Bounceria skyline: workshop hill on the left, floating islands and bridge tree in the middle, lantern archive below, Spring Engine glowing on the right, Pogo launching along a golden arc across the whole scene.",
       "deep teal #163A3B, teal #2F7D73, sky #8FD3E8, coral #F26B4E, gold #FFD166, cream #F7E8CB", "Ultra-wide panorama with left/right focal points and a clear centre zone for overlaid library UI; logo left-of-centre.",
       "Full-bleed 3840x1240; no key subject cut by centre crop; honest gameplay world; no text baked except optional logo."),
    ST("STORE-005", "Store key art master", "1920x1080 px PNG, sRGB", "Store page and press key art.",
       "Steam store page, press kit", "Hero illustration of Pogo at full stretch launching between two floating islands while a glowing Dream Membrane bounces a parcel behind him; the enormous Spring Engine unfolds in the dawn background; wordmark and subtitle top-left.",
       "deep teal #163A3B, coral #F26B4E, gold #FFD166, sky #8FD3E8, rose #F5A18C, cream #F7E8CB", "16:9 cinematic side view; Pogo lower-centre in motion, arc leading right, logo upper-left with 48 px margin.",
       "Exact title spelling; reads at 640x360; matches delivered, in-game elastic launch fantasy."),
    ST("STORE-006", "Screenshot 01 — First Compression", "1920x1080 px PNG, sRGB", "First store screenshot: core launch in the Spring Workshop.",
       "Steam store page", "In-game style capture of LVL-01-01: Pogo compressing on the Start Perch, charge meter filled to 70%, dotted gold preview arc passing through the brass doorway, clean HUD with level name and Spark badges.",
       "teal #2F7D73, cream #F7E8CB, coral #F26B4E, gold #FFD166, wood #B97845", "Gameplay framing 1920x1080; Pogo lower-left, arc to right, HUD top-left, no text overlay outside the game UI.",
       "Shows real launch gameplay, clean readable HUD, no fabricated mechanics; caption: 'Compress, aim and launch.'"),
    ST("STORE-007", "Screenshot 02 — Pip's Flight", "1920x1080 px PNG, sRGB", "Second store screenshot: Dream Launch payoff.",
       "Steam store page", "LVL-02-01 pay-off moment: Pip arcing along a golden ribbon toward the Cloud Nest while Pogo cheers from the Spring Heart perch and petals drift across the floating islands.",
       "sky #8FD3E8, gold #FFD166, coral #F26B4E, cream #F7E8CB, leaf #6FB07A", "16:9 side view; Pip upper-right on the golden arc, Pogo lower-left, Cloud Nest top-right; clean minimal HUD.",
       "Shows the dream-help fantasy clearly; no misleading extra rewards; caption: 'Help every creature reach their dream.'"),
    ST("STORE-008", "Screenshot 03 — Bridge of Small Pushes", "1920x1080 px PNG, sRGB", "Third store screenshot: placed Pocket Spring and relay chain.",
       "Steam store page", "LVL-01-04: Pogo mid-launch passing through a glowing Channel A relay while the Bell Clapper shoots from its spring toward the Waking Bell cradle; placed arrow and channel marks clear.",
       "teal #2F7D73, cream #F7E8CB, coral #F26B4E, brass #C98B3C, gold #FFD166", "Gameplay framing; Pogo left-centre, relay upper-centre, bell top-right; keep HUD readable.",
       "Shows the actual multi-launch chain and readable channel signal; caption: 'One push can wake a whole chain.'"),
    ST("STORE-009", "Screenshot 04 — Resonant Gel Switchback", "1920x1080 px PNG, sRGB", "Fourth store screenshot: elastic surfaces and siphon rescue.",
       "Steam store page", "LVL-03-03: Pogo hitting the violet Resonant Gel ramp while the parcel locks into its cradle above; dormant Siphon Root relaxing as Channel C fires.",
       "violet #A27BD8, sky #8FD3E8, brass #C98B3C, cream #F7E8CB, coral #F26B4E", "Gameplay framing; ramp lower-centre, cradle upper-right, Siphon Root mid-left; clean HUD.",
       "Shows elastic materials and a visual state change, no colour-only signal; caption: 'Every surface has its own bounce.'"),
    ST("STORE-010", "Screenshot 05 — The Greatest Launch", "1920x1080 px PNG, sRGB", "Fifth store screenshot: finale spectacle.",
       "Steam store page", "LVL-04-04 finale: the Spring Engine unfolding in gold and rose, dream-light arcs across floating islands, and Pogo with Pip, Sprig, Odo and Fen gathered at the base.",
       "gold #FFD166, rose #F5A18C, ivory #FFF3DF, leaf #6FB07A, deep teal #163A3B", "16:9 cinematic in-game framing; engine upper-right, characters lower-left, arcs leading across the sky.",
       "Shows an actual delivered restoration/finale moment with warm tone; caption: 'Restore the springs. Return the dreams.'"),
    ST("STORE-011", "Preview video storyboard and thumbnail", "1280x720 px thumbnail plus 20 s storyboard (6 panels)", "Trailer planning and store preview thumbnail.",
       "Steam store page, press", "Six-panel 20-second storyboard: 0-3 s Pogo compresses and launches; 3-7 s elastic bounce chain and relay; 7-11 s Pip dream launch; 11-15 s Sprig bridge tree grows; 15-18 s Odo wakes and engine glows; 18-20 s Greatest Launch with logo.",
       "deep teal #163A3B, coral #F26B4E, gold #FFD166, sky #8FD3E8, leaf #6FB07A, rose #F5A18C", "Thumbnail 16:9 with Pogo mid-launch and logo; six storyboard panels left-to-right, 3 rows x 2 columns.",
       "Thumbnail reads at 320x180; storyboard uses only real planned gameplay; no fake reviews, awards, invented metrics or unshown content."),
]
