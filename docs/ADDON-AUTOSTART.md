<img src="../brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# Add-on auto-start (exe.xml)

MSFS 2024 starts the add-on programs listed in one file, `exe.xml`, each time the sim starts. Every add-on below
shares that file, so if it breaks, none of them start. This page records the working entries and how to restore the
file.

> The file itself is not stored here: this repository never holds configuration files copied from the PC. A
> working copy is kept on the PC (below).

## Where the file is

| Edition | Folder |
|---|---|
| Microsoft Store / Xbox app (this PC) | `%LOCALAPPDATA%\Packages\Microsoft.Limitless_8wekyb3d8bbwe\LocalCache` |
| Steam (not used here) | `%APPDATA%\Microsoft Flight Simulator 2024` |

Files in that folder (Microsoft Store edition), recorded 2026-12-23:

| File | What it is |
|---|---|
| `exe.xml` | The working list. MSFS reads only this file. |
| `exe_backup_fsdt.xml` | Backup written by the FSDT (GSX) installer on 2026-12-03. Valid, 6 entries. |
| `exe_broken.xml` | The blanked file from 2026-12-18, kept for reference. Not used by MSFS. |

## Working entries (2026-12-23)

The file is UTF-8 with a byte-order mark and Windows line endings, 1,596 bytes, 6 entries, in this order:

| Name in exe.xml | Program | Command line |
|---|---|---|
| FenixA320 | `C:\Program Files\FenixSim A320\deps\FenixBootstrapper.exe` | none |
| FSUIPC7 | `C:\FSUIPC7\FSUIPC7.exe` | `-auto` |
| Couatl (GSX) | `C:\Program Files (x86)\Addon Manager\couatl64\couatl64_boot.exe` | none |
| Logbook | `%LOCALAPPDATA%\Programs\Flight Deck Suite\Logbook\Logbook.exe` | `--auto` |
| Ramp (Flight Deck Suite) | `%LOCALAPPDATA%\Programs\Flight Deck Suite\Ramp\Ramp.exe` | `--no-window` |
| RAAS (vRAAS) | `%LOCALAPPDATA%\LAND3.vRAAS\current\vRAAS.exe` | `-autostart` |

## Signs that the file is broken

- None of the add-ons above start with the sim, all at once.
- Each one still works when started by hand.

## How to restore it

The sim must be closed.

1. Press **Windows + R**, paste `%LOCALAPPDATA%\Packages\Microsoft.Limitless_8wekyb3d8bbwe\LocalCache` and press
   Enter.
2. Rename `exe.xml` to `exe_broken.xml` (if that name is taken, add the date).
3. Copy `exe_backup_fsdt.xml` and paste it in the same folder.
4. Rename the copy to `exe.xml`. Confirm the change of file extension.
5. Close the folder window, start MSFS and check that every add-on in the table starts.

If an add-on installed after 2026-12-03 is missing afterwards, run that add-on's own installer and choose repair. It
adds its own entry back.

## Incident: all add-ons stopped starting (2026-12-18 to 2026-12-23)

**Symptom.** From about 2026-12-19, none of the six add-ons started with the sim.

**Cause.** `exe.xml` was still 1,596 bytes, but every byte was zero, so MSFS found no entries. The file was last
written at 16:25 on 2026-12-18, the minute of a forced power-off during sleep troubleshooting (BIOS update day; the
PC cut power on waking from sleep). A power loss just after a file is written can leave it filled with zeros.

**Fix, 2026-12-23** (the sim closed, a one-time exception to the no-touch rule approved by the pilot for this file
only):

| Time | Step |
|---|---|
| 00:06 | Checked that MSFS 2024 was not running. |
| 00:06 | Re-read `exe.xml` and `exe_backup_fsdt.xml`; both unchanged since the first check. The backup parsed as valid XML with 6 entries. |
| 00:06:36 | Saved the blanked file as `exe_broken.xml` (new file; nothing overwritten). |
| 00:06:41 | Replaced `exe.xml` with a byte-for-byte copy of `exe_backup_fsdt.xml`. The write was set to refuse if `exe.xml` had changed since it was read. |
| 00:06 | Read the new `exe.xml` back: SHA-256 identical to the backup (`a6588e29…c973d93`), valid XML, all 6 entries present. |
| 00:19 | The pilot started MSFS: every add-on started with the sim. |

No other file was touched.

---

<p align="center"><sub><i>Not affiliated with Microsoft, Asobo Studio, Fenix Simulations, FSDT or the makers of FSUIPC and vRAAS.</i></sub></p>
<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
