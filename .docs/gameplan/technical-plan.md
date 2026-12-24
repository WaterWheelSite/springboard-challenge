# Technical Plan — Springboard Challenge: The Little Thing That Could

Owner of the Unity baseline, system architecture (`SYS-001..020`), save/migration, determinism link, performance budgets, Windows platform adaptation, build/CI/rollback and debug-strip policy. General Unity principles live in `references/unity-production-standards.md`; simulation math lives in `simulation.md`; implementation slices live in `implementation-plan.md`; tests live in `test-notes.md`.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS (6000.0.x) | Pin the exact latest verified Unity 6 LTS patch at bootstrap (`OQ-005`); record in `ProjectSettings/ProjectVersion.txt` and `BUILD.md`. | Stability and long-term support. | Technical lead |
| Render pipeline | Universal Render Pipeline (URP) with 2D Renderer | Pin URP package version at bootstrap; 2D Renderer, no 3D HDRP. | 2D sprites layered with parallax and post effects; low overhead. | Technical lead |
| Scripting backend | IL2CPP, 64-bit | Windows x64 Standalone; Mono allowed for local Editor only. | Release performance and stripping. | Technical lead |
| Minimum OS | Windows 10 22H2 (64-bit); Windows 11 (64-bit) | Verify current support at each policy review (`POL-008`). | PC Steam audience. | Technical lead |
| Input | Unity Input System | Pin package version at bootstrap; keyboard+mouse and XInput-compatible gamepad; InputIntentRouter abstraction. | Device parity and future remapping. | Technical lead |
| UI text | TextMeshPro (Unity UI) | Dynamic SDF fonts `AST-FONT-001/002`; runtime localization key lookup. | Crisp text and 150% scaling. | UI designer |
| 2D tools | URP 2D sprites, SpriteRenderer, 2D sorting layers | No Tilemap dependency; level geometry is data-driven. | Deterministic domain independent of presentation. | Tech lead |
| Gameplay simulation | `SpringCore2D` custom fixed-point C# domain | 120 Hz, Q32.32 `Int64`; no Unity Rigidbody/ParticleSystem physics affects outcomes. | Cross-device determinism (`DEC-004`). | Technical lead |
| Data format | ScriptableObjects for authored `LevelDefinition`; exchange JSON `spring-level/1`; save JSON `save_v1` | Validate before build and on load; stable IDs. | Designer workflow and CI validation. | Technical lead |
| Testing | Unity Test Framework EditMode + PlayMode; Python design validators | `tools/verify_level_solutions.py`, `tools/validate_package.py`, Unity tests per `test-notes.md`. | Regression and canonical replay. | QA lead |
| Localization | Project-owned keyed CSV string table (`en.csv`) parsed into TMP dictionaries | Every visible string uses a key; no text baked in art except logo and glyph sheet. | Simple launch language with future readiness (`ASM-004`). | UI designer |
| Version control | Git + Git LFS for binary art/audio/fonts | `.gitignore` excludes Unity `Library/`, `Temp/`, builds; LFS rules for PNG, PSD, WAV, OGG, TTF/OTF. | Team workflow and repo size. | Technical lead |
| Distribution | Steam (Windows x64), public GitHub repository for design/tooling | No Steamworks SDK features at launch (no achievements/cloud/leaderboards). Policy `POL-001..012`. | Premium finite release (`DEC-011`, `ASM-021`). | Producer |

## 2. Architecture and key systems

**Layering (dependency direction):** `Game.Domain` (pure C# fixed-point rules, no UnityEngine) ← `Game.Application` (use cases: LevelSession, HintService, StoryDirector, ProgressionService, SaveService contracts) ← `Game.Infrastructure` (input/system/save/settings adapters) ← `Game.Presentation` (MonoBehaviours, UI, animation, camera, VFX, audio). `Game.Content` holds ScriptableObjects/data; `Game.Tests` references Domain/Application/Infrastructure. Content data uses stable IDs; presentation translates `LevelView` from `LevelDefinition` + simulation events.

**Scenes and loading:** additive scenes `Boot`, `MainMenu`, `DreamMap`, `Level`, persistent `PersistenceOverlay` (see `screens-and-ui.md` section 10). Chapter background/audio/level data load through Addressables; previous chapter unloads after map transition; loading over 150 ms shows spinner; no per-frame allocations in the simulation/UI hot paths.

**Event flow per frame:** Input System callbacks → InputIntentRouter (device-agnostic intents) → `LevelSession.Tick(dt)` at UI frame rate → `SpringCore2D` runs 0..N fixed ticks (accumulator at 120 Hz, clamp 4 catch-up ticks) → ordered events (`SurfaceContact`, `RelayChannelFired`, `PortFilled`, `BodyLaunched`, `CradleLocked`, `SiphonDeactivated`, `GoalCompleted`, `RecoilRequested`) → Presentation consumes events (anim/VFX/audio) and renders interpolated visuals (no interpolation in fixed-point state). Domain never calls Unity APIs; Presentation never mutates domain state directly.

| System | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| `SYS-001` Boot/AppFlow | Boot check, service init, scene flow, pause/focus lifecycle | `BootAsync()`, `GoToMenu/Map/Level`, `OnFocusLost/Gained` | Missing/corrupt config defaults; save failure routes to recovery; no network wait | `TC-UI-001`, `TC-PLAT-003` |
| `SYS-002` InputIntentRouter | Device polling, intent mapping, aim quantization index, debounce/latches | `AimIntent`, `ChargeHeld/Released`, `CancelIntent`, `TransferIntent`, `PlaceIntent`, `HintIntent`, `ResetHeld`, `PauseIntent`, `UINavigationIntent` | Device disconnect pauses; focus loss releases/voids held input without launching; unknown device falls back keyboard | `TC-INP-001..004` |
| `SYS-003` LevelContentLoader & Validator | Load `LevelDefinition`, validate IDs/refs/ranges, instantiate `LevelView` | `LoadLevel(id)`, `Validate(LevelDefinition)`, `UnloadLevel()` | Invalid/missing level shows friendly content error and returns Map; never partially instantiate; offline-safe | `TC-LVL-002..004` |
| `SYS-004` SpringCore2D | Fixed 120 Hz Q32.32 physics, contacts, surfaces, bodies, events, state hash | `Reset(LevelDefinition)`, `Step(InputFrame) -> StepResult`, `ComputeHash()` | Invariant failure in dev fails fast with dump; release returns safe Recoil; never uses wall clock | `TC-GP-001..004`, `TC-GP-021`, `VAL-SIM-01..05` |
| `SYS-005` EnergyTransfer & Ports | Transfer latch, port fill/cap, onFill once, Dream Launch/finale request | `TryTransfer(portId, cu)`, events `PortSegment`, `PortFilled`, `DreamLaunchRequested` | Rejected transfers emit reason, change nothing; port data unknown logs and rejects | `TC-GP-005/006`, `TC-GP-013` |
| `SYS-006` PocketSpring & Sockets | Place/retrieve rules, kit cap, fixed socket launch, launch count | `TryPlace/Retrieve(socketId)`, `SocketLaunched(socketId, vector)` | Reject with reason; no state change; Reset rebuilds sockets | `TC-GP-007/008` |
| `SYS-007` RelayChannel, Bodies & Cradles | Relay radius/speed, one-shot channels, receiver execution, parcel state, cradle locks | `ActivateChannel`, `LaunchBody`, `LockCradle`, events `ChannelFired`, `BodyLaunched`, `CradleLocked` | Duplicate relays spent no-op; receiver missing target logs and skips; lost body triggers Recoil offer | `TC-GP-009..011`, `TC-GP-014` |
| `SYS-008` SiphonSuppression | Active flag, charge suppression inside radius, deactivation | `IsChargeSuppressed(pos)`, `Deactivate(siphonId)` | No health/CU loss; unknown siphon logs; Reset restores active | `TC-GP-012` |
| `SYS-009` Goal & Spark Evaluator | Goal conditions, completion precedence, Spark rules, stats | `EvaluateGoal(state) -> GoalResult`; `SparkResult` | Never completes twice; stats from saved state; deterministic | `TC-GP-014/015` |
| `SYS-010` AttemptStateMachine & Reset/Recoil | READY/CHARGING/FLIGHT/PAUSED/RECOIL/SOLVED transitions, snapshots, retry | `ApplyIntent`, `Tick`, `RequestReset`, `Retry`, `Pause/Resume`, events `StateChanged`, `RecoilShown`, `Solved` | Retry rebuilds attempt <1 s; goal beats Recoil; no mid-flight save | `TC-GP-016`, `TC-GP-023`, `TC-SAVE-004` |
| `SYS-011` HintService | Three-tier hints from canonical data, current-state prefix match, 3-Reset assist flag | `GetHint(levelId, state, tier)`, `RecordReset(levelId)`, `AssistEligible(levelId)` | No matching next step → recommends Reset with exact text; never auto-applies | `TC-GP-018`, `TC-LVL-005` |
| `SYS-012` StoryBeat & Restoration Director | Skips/debounce, Dream Launch scripted arcs, restoration playback, state save before animation | `PlayBeat(beatId)`, `PlayRestoration(rstId)`, `PlayDreamLaunch(chId)`, `Skip()` | Skip always available; missing asset logs and shows caption; state saved before playback | `TC-GP-013`, `TC-GP-019/020`, `TC-NAR-004` |
| `SYS-013` Progression & Journal Service | Chapter unlock, best Sparks cap, pages, restorations, Dreamkeeper truthfulness | `OnLevelCompleted`, `OnCharacterMet`, `OnRestoration`, `GetJournal`, `GetDreamkeeper` | All updates idempotent and clamped; computed from saved sets; no currency | `TC-PROG-001/002`, `TC-NAR-005` |
| `SYS-014` SaveService | Atomic save, backup, SHA-256, schema version/migration, READY snapshot, recovery | `Load()`, `Save()`, `TryRecover()`, `Migrate(vN->vN+1)`, `SaveSnapshot(attempt)`, events `SaveRecovered`, `SaveFailed` | Temp→replace with `.bak`; corrupt primary loads backup; future version read-only recovery; no network | `TC-SAVE-001..005` |
| `SYS-015` Settings & Accessibility Service | Settings schema, defaults, live apply, persistence, accessibility profile | `Current`, `Apply(settings)`, `ResetDefaults()`, `Changed` | Missing/corrupt settings reset to defaults with friendly notice; no gameplay block | `TC-UI-005`, `TC-A11Y-001..007` |
| `SYS-016` UI ScreenStack & Presentation Binding | 17 screens, modal stack, focus trap/restore, 300 ms debounce, HUD binding | `Push`, `Pop`, `ShowModal`, `CloseTop`, `ShowToast`, `BindHud(session)` | Missing screen prefab logs and keeps prior screen; modal always restores focus; input blocked safely | `TC-UI-001..006` |
| `SYS-017` AudioHapticsManager | Mixer groups, SFX variants/pitch, music layers/ducking, focus mute, haptics map | `PlaySfx(id, context)`, `PlayMusic(id, layers)`, `Duck(group,dB,ms)`, `PlayHaptic(id)` | Missing audio asset logs once, never blocks; offline/local assets only; haptics failure disables silently | `TC-AUD-001..003`, `TC-A11Y-007` |
| `SYS-018` Camera/Rendering/2.5D VFX | Orthographic side camera, four-layer parallax, 2.5D sorting, pooled VFX, reduced-motion switches | `SetMode(Play/Aim/Intro)`, `SetParallax`, `SpawnVfx(id,pos)`, `ApplyReducedMotion` | Missing layer uses neutral backdrop; reduced motion disables movement; particle pool capped 220 | `TC-ART-002`, `TC-ANM-003`, `TC-PERF-001` |
| `SYS-019` Localization StringTable | Key lookup, fallback language, plural/parameter substitution | `Get(key, args)`, `SetLocale("en")` | Missing key returns `[key]` in dev and safe fallback text in release; logs once; no network | `TC-LOC-001/002` |
| `SYS-020` Build/ContentValidation Tools & DebugStrip | Editor import/export, content validation, release scanning, CI scripts, debug build exclusion | `ValidateContent()`, `BuildWindows.BuildRelease()`, `StripDebugCheck.Run(artifact)` | Build fails closed on content/validation errors; debug tools absent from release | `TC-REL-002`, `TC-AS-001`, `TC-LVL-002` |

**Platform services:** no ads, IAP, analytics, consent, notifications or cloud services exist at launch. Steam distribution is a storefront only; no Steamworks SDK call is required for gameplay. Core gameplay never depends on an optional service or network connection.

## 3. Determinism and repeatability

The owning specification is `simulation.md` sections 2-4, 8. Technical commitments:

- All gameplay state uses Q32.32 `Int64` fixed-point; aim uses a 720-entry 0.5° `COS_Q`/`SIN_Q` table; collision resolution uses integer arithmetic and stable ordering.
- No Unity `Rigidbody2D`, `Physics2D`, `Time.deltaTime` or floating-point `Mathf` affects outcomes. Render interpolation uses floats only for display transforms; domain hash/save never reads display transforms.
- Fixed accumulator runs at 120 Hz; render frame rate affects only how many ticks run per frame (clamp 4), not tick content. State hash includes all attempt-state integers/fixed values and counters.
- Test proof: `TC-GP-021` and `VAL-SIM-05` run canonical plans 100 times on two hardware classes and at 30/144 FPS render caps and require identical hashes, contact order and outcomes. Any mismatch is a P0 defect until fixed.
- The design-level event verifier (`tools/verify_level_solutions.py`) checks rule state only; `TC-LVL-004` is the required Unity ballistic replay before a level can ship.

## 4. Save/load, versioning and migration

### 4.1 What is saved (`save_v1.json`)

```json
{
  "schemaVersion": 1,
  "checksum": "sha256:...",
  "savedAt": "2026-12-24T12:00:00Z",
  "settings": {
    "masterVolume": 80, "musicVolume": 70, "sfxVolume": 80,
    "fullscreen": true, "resolutionIndex": 2, "vsync": true,
    "aimSensitivity": 1.0, "textScale": 100, "reducedMotion": false,
    "extendedPreview": false, "highContrast": false, "colourblindPatterns": true,
    "haptics": false, "tutorialComplete": false
  },
  "progress": {
    "highestChapterUnlocked": 1,
    "levels": {
      "LVL-01-01": {"completed": true, "bestSparks": 3, "bestLaunches": 2, "bestResets": 0, "completedAt": "..."}
    },
    "unlockedCharacters": ["CH-01", "CH-02"],
    "journalPagesRead": ["CH-01"],
    "seenStoryBeats": ["STB-001", "STB-002"],
    "seenRestorations": ["RST-001"],
    "dreamkeeperRevealed": false,
    "finaleSeen": false
  },
  "tutorialFlags": {"skipped": false, "seenSteps": ["L01-CHG", "L01-AIM"]},
  "attemptSnapshot": {
    "levelId": "LVL-02-02",
    "levelHash": "sha256:...",
    "pogoPerchId": "PERCH-02",
    "pogoPosQ": [52776558133, 8589934592],
    "playerLaunches": 1, "resets": 0, "autoRecalls": 0,
    "ports": [{"id": "PORT-01", "filledCU": 100, "fired": true}],
    "relaySpent": ["REL-A1"], "channelsActive": ["A"], "socketsPlaced": [],
    "bodies": [{"id": "B1", "state": "LOCKED", "xQ": 0, "yQ": 0}],
    "cradlesLocked": ["CRADLE-01"], "siphonsActive": [], "gatesOpen": ["GATE-01"],
    "bridgesExtended": [], "padsActive": ["DM-01"]
  }
}
```

Numbers above are illustrative exact-integer example values; actual save stores arrays/objects with stable IDs and fixed-point integers. No personal data (no name, email, account, hardware ID, location, telemetry) is stored. `checksum` covers canonical JSON of all fields except `checksum`. Settings include every user-facing toggle and slider from `SCR-SETTINGS-01`. `attemptSnapshot` is `null` at menu/completion.

### 4.2 When saved

- After level completion (progress + stats), after restoration/beat first-seen, after settings change (debounced 250 ms), on Pause/Quit, and at every READY (anchored) attempt snapshot.
- Not written every tick and never mid-flight; mid-charge state is not saved (READY snapshot restores last anchored state with 0 stored CU).
- Writes are atomic: write `save_v1.json.tmp` → flush/close → copy current valid `save_v1.json` to `save_v1.bak` → atomic replace primary with temp → verify checksum on next read. Max save size 128 KB; if exceeded (should not happen), reject and recover.

### 4.3 Corruption, backup and recovery

- On load: validate file exists, parse JSON, verify `schemaVersion`, checksum, level ID/hash for snapshot and ranges. If primary invalid → try `save_v1.bak`; if backup valid, load it and show `SCR-SAVE-RECOVERY-01` informational "Recovered from backup" with Continue primary. If both invalid → offer Start Fresh after explicit second confirmation; never silently overwrite the corrupt file (move aside as `.corrupt`).
- Write failures (disk full/read-only) show `SCR-SAVE-RECOVERY-01` with Retry Save primary and Continue Without Saving where safe; keep last good primary/backup.
- Future `schemaVersion` > supported: load read-only, never overwrite, show "This save was made by a newer version" with Start Fresh only after confirmation and old file copied aside.

### 4.4 Migration chain

Migrations are pure functions `vN -> vN+1`, applied in order, each tested with fixtures. Example for future v2: if `v2` adds `"accessibility.scale"` replacing `textScale`:

```text
v1.textScale (100|125|150) -> v2.accessibility.textScale = v1.textScale
v2.accessibility.extendedPreview = v1.extendedPreview when present, else false
v2.schemaVersion = 2
```

The migration registry rejects unknown versions, logs locally, and never invents progress. Save tests `TC-SAVE-002` require a v1 fixture, v2 fixture and synthetic v99 future-version fixture.

### 4.5 Clock, offline, reinstall

No timers, streaks, daily rewards, offline earnings or expiry exist, so system clock changes have no effect. Saves are local only; no cloud sync at launch. Reinstall starts fresh unless the player manually keeps the documented save folder; Settings → Progress explains local storage in plain language. No personal data is restored or uploaded.

## 5. Performance budgets

All budgets are `ASM` starting targets, to be measured on real hardware in Slice 6 and before release.

| Metric | Low-end desktop (Iris Xe / 8 GB / SSD) | Target desktop (GTX 1650/1660 / 16 GB) | High desktop (RTX 3060 / 16 GB / NVMe) | Notes |
|---|---|---|---|---|
| Target FPS | 60 target, never below 30 | 60 target, never below 50 | 60+ (cap 144 with VSync) | Profiled in L04, L12, L16; frame time p99 within 2x budget. |
| Draw calls | <= 180 | <= 160 | <= 140 | Batching/atlases; UI atlases <= 4. |
| Working memory | <= 1.5 GB | <= 2.5 GB | <= 4.0 GB | Includes textures/audio/domain; no leak growth over soak. |
| Texture memory | <= 350 MB | <= 750 MB | <= 1.0 GB | BC7 compressed; chapter streaming. |
| Audio memory | <= 160 MB | <= 220 MB | <= 260 MB | Music streamed max ~24 MB + SFX compressed <=128 MB. |
| Build/install size | <= 2.5 GB | <= 2.5 GB | <= 2.5 GB | Verify store/portal rules (`POL-001` not a size spec; conservative target). |
| Cold start to Main Menu | <= 8.0 s | <= 5.0 s | <= 4.0 s | From SSD; includes boot checks. |
| Level load (Map/Intro to playable) | <= 1.2 s | <= 0.9 s | <= 0.8 s | With chapter assets warm. |
| Recoil Retry to playable | <= 0.8 s | <= 0.6 s | <= 0.5 s | Mandatory retry target <1 s (`mechanics.md` section 8). |
| GC allocation in gameplay | <= 1 KB/frame average, no recurring spike > 4 KB | same | same | No per-tick allocation in SpringCore2D/UI hot path. |
| Active particle cap | 220 | 220 | 220 | Pooled; reduced motion off except UI fades. |
| 30-minute soak | No leak; memory growth <= 2%; stable FPS bands; bounded pools | same | same | `TC-PERF-003`; include level cycling, overlays, restorations. |
| Battery/heat | N/A — desktop AC target | N/A | N/A | If Steam Deck is added later, measure separately (`OQ-009`). |

**Memory-warning handling:** on `Application.lowMemory` (Editor/device hook), unload non-current chapter Addressables, flush pooled VFX, trim audio cache, keep save/attempt state; log event locally; no crash. **No WebGL/mobile budgets** — not target platforms (`N/A — Windows desktop only`).

## 6. Platform adaptation

| Platform | Build format and size rule | Session expectation | Features trimmed | Input | Ad flow differences | Save/lifecycle notes |
|---|---|---|---|---|---|---|
| Windows 10 22H2 / Windows 11 x64 (Steam) | IL2CPP x64 Standalone; build <= 2.5 GB (`ASM`); zip/MSI-free Steam depot; verify current Steam build/depot rules (`POL-003`) | 20-35 min sessions; 2.5-4 h full run | N/A — full feature set is the only target | Keyboard+mouse, keyboard-only, XInput gamepad; glyph prompt switch; hot-plug | N/A — no ads | Local `persistentDataPath` save with atomic backup; focus loss auto-pauses/mutes; monitor/resolution change safe; no admin rights; no cloud. |
| Steam Deck / Proton | Not targeted at launch (`OQ-009`) | Optional future | N/A at launch | Gamepad-first if added | N/A | Verify in future if added; not part of launch gate. |
| Mobile / WebGL / Console | N/A — not targeted | N/A | N/A | N/A | N/A | No work planned; would require new controls, budgets and policy rows. |

**Windows-specific details:** fullscreen/windowed and resolution selector; minimum window 1280x720; 16:9/16:10/21:9 layout matrix; DPI awareness per-monitor; focus loss triggers Pause and audio mute; gamepad hot-plug re-binds glyphs within 100 ms; no network calls or crash upload; crash/log output sanitized of PII.

## 7. Build, CI, release and rollback

- **Versioning:** SemVer `MAJOR.MINOR.PATCH` + build number; e.g. `1.0.0+1042`; shown in Settings footer and logs. Level/save IDs are stable; content schema `spring-level/1` and save `save_v1`.
- **Build profiles:** `Dev-Windows` (Development Build, debug tools allowed, symbols), `Release-Windows` (IL2CPP, no Development Build, strip `Game.DebugTools`, LTO where stable), `Store-Windows` (Release + store metadata staging).
- **Artifact naming:** `SpringboardChallenge_<version>_win64_<profile>_<git-sha>.zip`; SHA-256 recorded; uploaded to local artifact store or Steam depot staging.
- **Reproducible build steps:** install pinned Unity 6 LTS + packages → `git lfs pull` → `python tools/verify_level_solutions.py` → `python tools/validate_package.py` → Unity batchmode EditMode tests → PlayMode replay/smoke → `ValidateContent` → `BuildWindows.BuildRelease()` → `StripDebugCheck.Run(artifact)` → size/perf smoke → tag/upload. Exact patch/package versions are pinned in `Packages/manifest.json` and `BUILD.md` at Slice 0 (`OQ-005`).
- **CI pipeline (planned full):** current GitHub Actions runs Python validation (`verify_level_solutions.py`, `validate_package.py`). Unity job on Windows runner runs tests/build/scan when a Unity license and project exist; it is not claimed as active yet.
- **Rollback:** keep previous release artifact and Steam depot branch; if P0/P1 is found, mark build unavailable/hotfix; save schema migrations are forward-only, so hotfix must read current schema; no live-service kill switch exists because no live service exists. Local feature flags: none needed at launch; if added, default safe/off.
- **Release checklist:** all P0 smoke tests pass, zero P0/P1 defects, 30-min soak, 100-run determinism, accessibility checks, playtest rounds, ethics re-audit, policy/legal/rating sign-off (`release-legal.md`).

## 8. Debug/cheat menu and release strip

**Debug tools (`Game.DebugTools` asmdef, Editor and `Dev-Windows` only; compiled under `#if DEVELOPMENT_BUILD || UNITY_EDITOR`):** F1 toggles overlay; F2 cycles time scale; list of cheats:

| Cheat / debug control | Purpose | Release strip proof |
|---|---|---|
| `Unlock All Chapters` | QA access to L05-L16 | `Game.DebugTools` asmdef excluded from `Release-Windows`/`Store-Windows`; `StripDebugCheck` scans IL2CPP output/strings for `DebugTools`, `CheatMenu`, F1/F2 bindings and cheat IDs. |
| `Jump To Level` | QA level regression | Same as above; build log records asmdef absence. |
| `Fill Selected Port` | QA port/Dream Launch/restoration | Same; no developer console or command-line flag accepted in release. |
| `Force Goal Complete` | QA Solved card/Sparks | Same; goal debug path compiled only in Development. |
| `Add Pocket Spring Kit` | QA placement limits | Same. |
| `Toggle Collision Geometry` | QA geometry/sweep | Debug gizmos excluded from release (`Game.DebugTools`/Editor only). |
| `Show State Hash / Snapshot JSON` | Determinism and save QA | Same; no state dump printed in release logs. |
| `Set Attempt Counters` | QA Spark boundary tests | Same. |
| `Reset Save To Fixture` | QA recovery/migration | Same; release save reset only via confirmed Settings action. |
| `Record Replay / Save Replay Log` | QA canonical replay harness | Same; not shipped. |

**Proof status:** debug-strip implementation and release-artifact scan are `HOLD — verification pending` until the Unity project and release build exist; `TC-REL-002` is the gating test. No cheat/debug code is allowed in `SpringCore2D` domain methods used in release; QA hooks live behind interfaces and are removed with the asmdef.

## 9. Coding standards and hygiene

- C# nullable enabled in new assemblies; file-scoped namespaces; `readonly` value types for fixed-point math; no `float`/`double` in game-domain state; no `UnityEngine` references in `Game.Domain`.
- Naming: `PascalCase` types/methods, `_camelCase` private fields, stable IDs in constants/data; no magic numbers in rules (use `PARAM-*` constants/settings); no unused assets; no unfinished placeholder markers in release.
- Logging levels: Info for lifecycle, Warning for recoverable content/save issues (no PII), Error for defects; no PII, seeds copied to QA log only under Development flag.
- Event subscription cleanup in `OnDisable`/`OnDestroy`; pooled VFX/audio; no per-frame LINQ/allocations in hot paths; all `async` operations have cancellation.
- Git: `main` protected during production; feature branches `feat/<slice>-<name>`; commit messages describe why; binary assets via Git LFS; architecture changes recorded in Decision Log; CI green before merge.
- Third-party package list and licences recorded in `release-legal.md` licence register; no ad/IAP/analytics SDK exists.

## 10. Technical acceptance criteria

- [x] Unity version policy, URP 2D, packages, build steps and artifact naming are recorded; exact patch pinned at bootstrap (`OQ-005`).
- [x] Every system `SYS-001..020` has responsibilities, interface/events, failure/offline behaviour and test hooks.
- [x] No ads, purchases, analytics, consent or notifications exist; core gameplay is fully offline and service-independent.
- [x] Save is atomic with backup, checksum, version and migration; clock manipulation is N/A (no timers); snapshot rules are specified.
- [x] Physics determinism approach is honest and testable (`SpringCore2D` fixed-point + 100-run replay); Unity Rigidbody never determines outcomes.
- [x] Performance budgets include 60 FPS target / 30 FPS floor, memory, load, restart, build size, GC, particle cap and 30-minute soak.
- [x] Platform adaptation table covers the only target platform (Windows 10/11 x64) and marks others N/A; policy entries exist (`POL-001..012`).
- [x] Debug/cheat menu is listed with a release-strip plan and scan; proof is `HOLD` until build exists.
- [x] Multiplayer is not requested; no networking is designed; `PersistenceOverlay`/save are local-only.
- [x] **Compliance note:** technical design is complete at design level. Unity bootstrapping, package pinning, implementation, build, tests and measurements remain `HOLD — verification pending`.
