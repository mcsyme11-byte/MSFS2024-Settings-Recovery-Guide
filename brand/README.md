<img src="export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# Brand files

The mission patch of the MSFS 2024 Settings Recovery Guide: three settings sliders under a restore arrow, inside a
brass rim with dashed stitching, "SETTINGS RECOVERY GUIDE" around the top and the year 2026 between two stars. The
green inner ring marks a current project. Adopted Dec 20, 2026 (option B of three mock-ups).

## Which file at which size

| Shown at | Use | Files |
|---|---|---|
| 64 px and larger | The full patch | `patch/settings-guide-patch.svg`; `export/settings-guide-patch-64.png`, `-128`, `-256`, `-512`, `-1024` |
| 32 to 63 px | The simplified mark: no text, the arrow and two sliders | `mark/settings-guide-mark-simplified.svg`; `export/settings-guide-mark-simplified-32.png`, `-48` |
| Under 32 px | The tiny mark: a thick ring and two solid sliders | `mark/settings-guide-mark-tiny.svg`; `export/settings-guide-mark-tiny-16.png`, `-20`, `-24` |

Documents show `export/settings-guide-patch-128.png` at 72 px as their first line.

## Rules

- **This folder is the master copy.** The logo is changed only in `make.py`, never by editing an SVG or PNG by
  hand. After a change, send a short handoff to the portfolio edits chat.
- **To rebuild every file:** `python3 brand/make.py <path to Gelasio .ttf>`. It needs python3 with fontTools,
  Pillow and cairosvg. The Latin 400 file from the npm package `@fontsource/gelasio` works once converted from
  WOFF2 to TTF with fontTools.
- **The ring text is outlines** made from Gelasio (SIL Open Font License), so no font is needed to show the SVG.
- **Credits:** every SVG and `make.py` carry the credit comment, and every PNG carries the copyright in its
  metadata. Keep both on any rebuilt file.

## Source

Copied unchanged from mcsyme11-byte/mcsyme11-byte.github.io, commit 4c22545, folder `brand/patches/settings-guide/`,
on Dec 20, 2026. Each file was checked against that commit with `cmp`. A rebuild with `make.py` on Dec 20, 2026
produced all 13 files byte for byte identical to the committed ones, and every size from 16 to 256 px was checked
on screen.

---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
