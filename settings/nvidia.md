<img src="../brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# NVIDIA settings

Read on screen on 2026-12-20 unless marked otherwise.

## NVIDIA app › Graphics › Program Settings › Microsoft Flight Simulator 2024

| Setting | Current | Before 2026-12-20 | Notes |
|---|---|---|---|
| **Vertical Sync** | **On** | Off | Changed 2026-12-20 12:32. Fixed the blocky "pixelation" when panning in the cabin, which was screen tearing above 144 FPS. Keep it On, with V-Sync Off in the sim. Found no longer On and set On again on 2026-12-30 at 11:11 (Driver Settings table), after the tearing came back. |
| DLSS Frame Generation override | Off (not overriding: the sim's own setting is used) | Off | "Off" here does not mean frame generation is off. |
| "Optimize" button | Never pressed | — | It would raise Texture Resolution, Trees and Volumetric Clouds to Ultra and Terrain Shadows to 2048, which needs more GPU memory than 16 GB allows with heavy airliners. |

## NVIDIA Control Panel › Display › Set up G-SYNC

| Setting | Value |
|---|---|
| Enable G-SYNC, G-SYNC Compatible | On |
| Mode | Enable for full screen mode |
| Display | Main monitor (1 of 2) |

## NVIDIA Control Panel › 3D Settings › Manage 3D Settings › Program Settings › Microsoft Flight Simulator 2024

Read on 2026-12-20 at about 01:45, before the NVIDIA app V-Sync change. All rows not listed use the global setting.

| Setting | Value |
|---|---|
| Vertical sync | Off at that time (now On, set from the NVIDIA app) |
| Low Latency Mode | Use global setting (Off) |
| Max Frame Rate | Use global setting (Off) |
| Background Application Max Frame Rate | Use global setting (Off) |
| Monitor Technology | Use global setting (G-SYNC Compatible) |
| Power management mode | Use global setting (Normal) |
| Preferred refresh rate | Use global setting (Highest available) |
| Texture filtering – Quality | Use global setting (Quality) |
| Threaded optimization | Use global setting (Auto) |
| Triple buffering | Use global setting (Off) |

To reset the profile: Manage 3D Settings › Program Settings › select the sim › **Restore**.

---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
