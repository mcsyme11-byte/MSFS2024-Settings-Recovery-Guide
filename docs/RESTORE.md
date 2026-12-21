<img src="../brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# How to restore a snapshot

Use this to put the sim back to any recorded setup: the [baseline](../settings/baseline-2026-12-19.md), the
[current settings](../settings/current.md), or any other dated snapshot in `settings/`. The sim can stay open; all
of these settings take effect immediately. Restart MSFS afterwards for a fair test, because long sessions with many
setting changes get stutterier on their own.

## Rules

- **Undo one thing:** find its row in `CHANGELOG.md` and set it back to the "Old" value.
- **Undo everything:** work through the baseline snapshot top to bottom, as below.
- **Not sure what changed:** compare the screen against `settings/current.md` row by row.

## 1. Main graphics page

1. In flight, press **Esc** › **Settings**. (If clicking Settings only highlights it, double-click it.)
2. The **General** tab and **Graphics** in the left list open by default.
3. Set each row from the snapshot's first table, top to bottom.
   - **Render scaling:** click the number box, select the number (Ctrl+A), type the value, press Enter.
   - **Drop-downs** (Anti-aliasing, Framerate Multiplier): click, pick the value, click **Confirm**.
   - **Dynamic Settings:** the tick box on the right. Click the arrow at the left of the row to see its frame rate
     target.

## 2. Advanced settings

1. On the same page, click **Global Rendering Quality** (it shows "Custom").
2. Each row has **‹ ›** arrows: the left arrow lowers a step, the right arrow raises a step. The LOD rows take a
   typed number.
3. Scrolling is slow; scroll several times to reach the lower rows (Glass Cockpit, Characters, traffic).
4. Press **Ctrl+Enter** (Apply and Save) when done. Esc on this page cancels.
5. Reopen Global Rendering Quality once to check the values were kept.

## 3. Camera and interface

- **Camera:** Settings › General › **Camera** (in the left list, between Online and Flight Model) › Cockpit and
  External sections.
- **Cockpit Interaction System:** Settings › General › **Flight Interface**.

## 4. NVIDIA and Windows

- **NVIDIA app:** Graphics › Program Settings › Microsoft Flight Simulator 2024. Change single rows only; never
  press "Optimize".
- **NVIDIA Control Panel:** 3D Settings › Manage 3D Settings › Program Settings › the sim. **Restore** resets the
  sim's profile.
- **Windows:** Settings › System › Display › Graphics › Advanced graphics settings.

## 5. Save and check

Press **Esc** to save and leave the settings, resume the flight and watch the NVIDIA overlay (Alt+R) for a minute.
Write the result in `CHANGELOG.md`.

---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
