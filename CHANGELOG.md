<img src="brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# Changelog

Every settings change, newest first. Times are local (Mountain Time). FPS figures are from the NVIDIA overlay at the
same gate (iniBuilds A350 at KJFK, night) unless noted. "Base" FPS is the sim's real frame rate before frame
generation, as shown by the Ramp traffic tool.

## 2026-12-23

### 00:06 · exe.xml restored: add-ons start with the sim again

No sim settings changed. From about 2026-12-19, none of the add-ons in `exe.xml` started with the sim. The file was
1,596 bytes of zeros, last written at 16:25 on 2026-12-18 during a forced power-off. With the sim closed and a
one-time exception approved by the pilot for this file only, the blanked file was kept as `exe_broken.xml` and
`exe.xml` was replaced with a byte-for-byte copy of the FSDT installer's backup (`exe_backup_fsdt.xml`, 2026-12-03).

| Where | Item | Old | New | Result |
|---|---|---|---|---|
| `exe.xml` (Microsoft Store edition) | Add-on auto-start list | Blank (all zeros), 0 entries | Copy of `exe_backup_fsdt.xml`, 6 entries | 00:19: Fenix, FSUIPC7, GSX, Logbook, Ramp and vRAAS all start with the sim (pilot report) |

The entries, the restore steps and the full step log are in [`docs/ADDON-AUTOSTART.md`](docs/ADDON-AUTOSTART.md).

## 2026-12-30

### 11:11 · NVIDIA V-Sync set On again (Fenix, in flight)

| Where | Setting | Old value | New value | Result |
|---|---|---|---|---|
| NVIDIA app › Graphics › Microsoft Flight Simulator 2024 › Driver Settings | Vertical sync | Not On (exact value not recorded) | On | ⚠ Pending: the pilot reported strong tearing and cockpit and cabin walls wobbling during fast camera moves. Not yet confirmed; may need a sim restart. If the wobbling remains, the next test is Framerate Multiplier 3X › 2X. |

## 2026-12-21

### Evening · Control flight in the Fenix A321 (LSZH › ESSA)

No settings were changed. With the settings in `settings/current.md` and Ramp static aircraft in use, the pilot
flew the Fenix A321 from Zurich to Stockholm Arlanda, both large airports, and reported no stutter problems. Result:
the camera micro stutters at large airports are specific to the iniBuilds A350 V2, not to the sim settings or the
PC.

### 11:20 · All graphics settings read on screen

The pilot's screenshots of every graphics page were read and `settings/current.md` was rewritten from them; every
⚠ unconfirmed mark on the graphics pages is gone. Values that differ from the Dec 20, 2026 table entry:

| Where | Setting | Recorded before | On screen |
|---|---|---|---|
| Advanced | Terrain Level of Detail | 175 | 190 |
| Advanced | Objects Level of Detail | 170 | 190 |
| Advanced | Plants | Medium | High |
| Advanced | Volumetric clouds | High | Ultra |
| Advanced | Water waves | Medium | High |
| Advanced | Depth Of Field | Off | Low |
| Advanced | Motion Blur | Off | High |
| Advanced | Glass Cockpit refresh rate | Medium | High |
| Advanced | Road Traffic | Low | Medium |
| Advanced | Seatbelt visibility | On | Off |

### Daytime · Frame rate limiter replaced by Dynamic Settings (Tokyo departure)

Reported by the pilot: with the in-sim frame rate limiter on, camera movement felt choppy and uneven on departure
from Tokyo, so the limiter was turned off and Dynamic Settings turned on. Values as reported, not yet read on screen.

| Where | Setting | Old | New | Result |
|---|---|---|---|---|
| Graphics | Max Frame Rate | On (40 recorded; a 30 cap was suggested at KORD, value not confirmed) | Off | |
| Graphics | Dynamic Settings | Off | On, target 70 | Smoother camera movement than with the limiter (pilot report) |

### 10:58 · Repository: trademark line in the brand files

The trademark line "The Settings Recovery Guide patch is a trademark of Malcolm Syme." was added to the header of
`brand/make.py`, to the credit comment it writes into the patch and both marks, and to the PNGs' Copyright field.
All 13 files were rebuilt; every drawing is unchanged (SVG bodies identical, PNG pixels identical), only the credit
text and metadata differ. No settings changed.

### 02:05 · Render scaling, KORD

iniBuilds A350 at a gate at KORD, fresh start of MSFS, Ramp traffic on. Readings from Developer Mode.

| Where | Setting | Old | New | Result |
|---|---|---|---|---|
| Graphics | Render scaling (TAA) | 125 (render 3200x1800; the guide had recorded 110 as unconfirmed) | 100 (render 2560x1440) | GPU memory 15630 / 14610 MB (over budget) → 12917 / 14258 MB (under budget). Main thread 32.5 → 28.8 ms, still the limit. Frame time 35.6 → 29.5 ms. |

Remaining: micro stutters when the camera is moved with the mouse. Manipulators (cockpit interaction) at 14.5–19.1 ms.

## 2026-12-20

### 22:45 · Repository: patch files verified

`brand/make.py` rebuilt all 13 patch and mark files byte for byte identical to the committed copies, and every size
from 16 to 256 px was checked on screen. No settings changed.

### 22:40 · Repository: trademark line and ring text

Decided 2026-12-20: every document carries "The Settings Recovery Guide patch is a trademark of Malcolm Syme." under
its credit line; "MSFS" stays out of the claim because it is Microsoft's name. The patch keeps the short ring text
"SETTINGS RECOVERY GUIDE". No settings changed.

### 22:35 · Repository: mission patch adopted

Decided 2026-12-20: the mission patch is option B of three mock-ups (three settings sliders under a restore arrow).
The files were copied unchanged from mcsyme11-byte/mcsyme11-byte.github.io, commit 4c22545,
`brand/patches/settings-guide/` (`make.py`, `patch/`, `mark/`, `export/`), and each copy was checked with `cmp`.
Every document's first line now shows `brand/export/settings-guide-patch-128.png` at 72 px, and the placeholder SVG
was removed. `brand/` is the master copy from now on. The trademark line waits on the pilot's choice of wording.
No settings changed.

### 18:10 · Repository: mission patch back on

Decided 2026-12-20: this repository keeps a mission patch; this replaces the 18:00 decision. The portfolio chat is
making it, and the to-do is open again in `TODO.md`. No settings changed.

### 18:00 · Repository: no mission patch

Decided 2026-12-20: this repository does not get a mission patch; the patch request to the portfolio chat is
cancelled. The placeholder mark stays as the first line of each document. No settings changed.

### 17:45 · Repository: CMGitR format adopted

Decided 2026-12-20: every document carries the repository's patch (a placeholder,
`brand/settings-guide-patch-placeholder.svg`, until the real patch is adopted) as its first line and the credit
"MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · mcsyme11@gmail.com" as its last line. The baseline
snapshot received only this patch and footer change; its values are untouched. The research notes were reworded
into neutral documentation style with every fact, number and link kept. `TODO.md` lists the open items.
`dev/check_wording.py`, the commit check (`.githooks/pre-commit`) and the GitHub workflow "Checks" were added from
CMGitR's checks module. No settings changed.

### 17:25 · Repository: CMGitR baseline adopted

Decided 2026-12-20: CMGitR (mcsyme11-byte/CMGitR) is the shared baseline for this repository. Its safety, privacy,
confidentiality and accuracy rules are the minimum; this repository's own rules win on everything else.
`CLAUDE.md` now points to it. No settings changed.

### 14:50 · Settings from the similar-rigs comparison (set by hand, mid-flight)

Set from the table in `research/MSFS 2024 settings for similar rigs.md`. Not yet read back on screen; see
`settings/current.md` for the ⚠ unconfirmed marks.

| Where | Setting | Old | New |
|---|---|---|---|
| Graphics | Render scaling (TAA) | 120 | 110 |
| Graphics | Max Frame Rate | Off | On, 40 |
| Graphics | Dynamic Settings | On, target 85 | Off |
| Advanced | Displacement Mapping | On | Off |
| Advanced | Plants / Rocks / Grass (optional) | High | Medium |
| Advanced | Water waves | High | Medium |
| Advanced | Raytraced Shadows | On | Off |
| Advanced | Windshield Effects | High | Medium |
| Advanced | Ambient Occlusion | Ultra | High |
| Advanced | Depth Of Field | Ultra | Off |
| Advanced | Motion Blur | Ultra | Off |
| Advanced | Glass Cockpit refresh rate | High | Medium |
| Advanced | Characters Quantity / Quality | High / High | Low / Low |
| Advanced | Road Traffic / Sea Traffic | Medium / Medium | Low / Low |
| Advanced | Fauna Density | Medium | Off |

Result: to be recorded after a fresh-start test flight.

### 12:32 · NVIDIA app V-Sync

| Where | Setting | Old | New | Result |
|---|---|---|---|---|
| NVIDIA app › MSFS 2024 | Vertical Sync | Off | On | Fixed the blocky "pixelation" when panning in the cabin (screen tearing above 144 FPS). |

### 02:07 · Full restore to the baseline

After a night of tuning made stutters worse, every MSFS setting was put back to the
[baseline](settings/baseline-2026-12-19.md) and verified on screen.

| Where | Setting | Old | New |
|---|---|---|---|
| Graphics | Render scaling | 110 | 120 |
| Advanced | Motion Blur | Off | Ultra |
| Advanced | Glass Cockpit refresh rate | Medium | High |
| Advanced | Characters Quantity | Low | High |

### 01:58 – 02:05 · Second tuning round (later reverted)

Ramp traffic on for every test. Start: 120 FPS, 1% low 57, GPU 69%.

| Where | Setting | Old | New | Result |
|---|---|---|---|---|
| Ramp | Static aircraft | Cleared | Put back (90) | Ramp base FPS 45 → 39 |
| Advanced | Off Screen Terrain Pre-Caching | Medium | High | |
| Advanced | Motion Blur | Ultra | Off | |
| Advanced | Characters Quantity | High | Low | After these three: 111 FPS, 1% low 48 |
| Graphics | Render scaling | 120 | 110 | 113 FPS, 1% low 57 |

Pilot report: stutters felt worse, so all of it was reverted at 02:07.

### 01:46 · Rollback of the first round's main-page changes

Pilot reported about 23 FPS. Dynamic Settings Off had removed the sim's automatic quality reduction, so full High
settings at render scale 120 overloaded the GPU (98% in the menu).

| Where | Setting | Old | New | Result |
|---|---|---|---|---|
| Graphics | Anti-aliasing | DLSS Quality | TAA, render scaling 120 (put back by the pilot) | |
| Graphics | Dynamic Settings | Off | On, target 85 | |
| Graphics | Framerate Multiplier | 2X | 3X | 123 FPS, 1% low 58, GPU 93% |

### 01:40 · First tuning round (main-page items later reverted)

| Where | Setting | Old | New | Result |
|---|---|---|---|---|
| Graphics | Dynamic Settings | On, target 85 | Off | |
| Graphics | Anti-aliasing | TAA, render scaling 120 | DLSS Super Resolution, Quality | Cockpit displays looked fuzzy; rejected |
| Graphics | Framerate Multiplier | 3X | 2X | |
| Advanced | Glass Cockpit refresh rate | High | Medium | |
| Advanced | Off Screen Terrain Pre-Caching | High | Medium | |
| Ramp | Static aircraft | 90 | Cleared (temporary test) | Base FPS 31 → 38 |

After the first five: 68 FPS (2X), GPU 67%, CPU 42%. The GPU was not the limit: the sim's main thread (CPU side)
set the base frame rate.

## 2026-12-19 · Baseline recorded

The original setup was recorded on screen: [`settings/baseline-2026-12-19.md`](settings/baseline-2026-12-19.md).
111 FPS, 1% low 57, GPU 75%, CPU 42%, GPU memory 17.3 GB in use (over the card's 16 GB).

---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
