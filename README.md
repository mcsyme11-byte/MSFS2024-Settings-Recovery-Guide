<img src="brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# MSFS 2024 Settings Recovery Guide

A complete, dated record of every setting that affects Microsoft Flight Simulator 2024 on one simulator PC: the
in-sim graphics, traffic and camera settings, the NVIDIA settings and the Windows settings. Its purpose is to make
any setup restorable: if a change makes the sim worse, the previous values are here, with the exact menu path for
each one.

> Settings only. This repository never holds simulator files, aircraft files, Community add-ons or configuration
> files copied from the PC.

## The PC these settings are for

| Part | Value |
|---|---|
| GPU | NVIDIA GeForce RTX 5080 (16 GB) |
| CPU | AMD Ryzen 7 7800X3D |
| RAM | 64 GB DDR5 |
| Main monitor | 2560 × 1440, 144 Hz, G-SYNC Compatible |
| Second monitor | 1440 × 2560 (portrait), 120 Hz |
| Simulator | MSFS 2024, DirectX 12, Sim Update 7.4 (1.9.37.0) |
| Usual aircraft | iniBuilds A350 (V2), iniBuilds A380, Fenix A320 family |

## Where to look

| File | What it holds |
|---|---|
| [`settings/current.md`](settings/current.md) | The settings in use now. **Start here.** |
| [`settings/baseline-2026-12-19.md`](settings/baseline-2026-12-19.md) | The original known-good setup, recorded on screen before any tuning. The safe fallback. |
| [`settings/nvidia.md`](settings/nvidia.md) | NVIDIA app and NVIDIA Control Panel settings. |
| [`settings/windows.md`](settings/windows.md) | Windows display and graphics settings. |
| [`docs/RESTORE.md`](docs/RESTORE.md) | Step-by-step: how to put any snapshot back, menu by menu. |
| [`docs/ADDON-AUTOSTART.md`](docs/ADDON-AUTOSTART.md) | The add-ons that start with the sim (`exe.xml`) and how to restore that list. |
| [`CHANGELOG.md`](CHANGELOG.md) | Every change, dated, with old value → new value and the result. |
| [`templates/snapshot-template.md`](templates/snapshot-template.md) | Blank form for recording a new snapshot. |
| [`research/`](research/) | The research behind the settings: stutter causes and what similar PCs run. |
| [`TODO.md`](TODO.md) | Open items: values to confirm, tests to fly, repository work. |
| [`dev/`](dev/) | The wording and privacy check (`check_wording.py`) and the commit check setup. GitHub runs the check after every push. |
| [`brand/`](brand/) | The mission patch and its small marks, with the size rules ([`brand/README.md`](brand/README.md)). |

## Rules for keeping this record

1. **Record before changing.** Write the current value down (or confirm it matches `settings/current.md`) before
   changing anything.
2. **One change per test flight.** Several changes at once make it impossible to tell what helped.
3. **Every change goes in `CHANGELOG.md`** with the date, the old value, the new value and the result.
4. **When a setup is confirmed good,** copy `settings/current.md` to a dated snapshot in `settings/` so it can
   always be restored.
5. **Values marked ⚠ unconfirmed** were set but not yet checked on screen. Confirm them the next time the menus are
   open and remove the mark.

## Privacy

This repository is public. It contains settings values only: no PC or Windows user names, no personal file paths,
no Wi-Fi or network names, no Xbox or VATSIM identities and no callsigns. Folders on the PC are written generically
(for example `%APPDATA%`). `dev/check_wording.py` scans every document for personal paths and e-mail addresses
before each commit and after each push. See [`CLAUDE.md`](CLAUDE.md) for the full rules.

---

<p align="center"><sub><i>Not affiliated with Microsoft, Asobo Studio, NVIDIA, iniBuilds or Fenix Simulations.</i></sub></p>
<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
