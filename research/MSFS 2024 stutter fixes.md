<img src="../brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# Hunt the main-thread spikes, not FPS

Research notes, written Dec 20, 2026. Findings are community reports unless marked as measured.

The stutters on this PC are most likely **main-thread (CPU-side) spikes**, not a lack of GPU power. Lowering settings from Ultra to High mostly trades away GPU work, so it does not fix them. On a near-identical rig (9800X3D + RTX 5080 + 64 GB DDR5-6000), flying the **same iniBuilds A350**, the stutters were main-thread spikes of **30–35 ms against a normal 13–15 ms**, with the GPU not the limit. **Off-Screen Terrain Pre-Caching at High or Ultra** caused them, and setting it to **Medium** mostly removed them ([MSFS forums](https://forums.flightsimulator.com/t/msfs-2024-severe-mainthread-stutters-in-cruise-flight-caused-by-terrain-pre-caching-high-ultra-especially-near-dense-terrain-photogrammetry-areas/769897)). Four other factors add to that.

- **The A350 V2 is only two days old.** On a 7800X3D like the one in this PC it measured **28.3 ms main thread vs 20.8 ms** in the iniBuilds A330, and **15.3 GB of GPU memory** ([iniBuilds forum](https://forum.inibuilds.com/topic/43400-bad-performance-on-a380-and-a350v2/)). That is at the 16 GB limit of this PC's 5080.
- **Frame generation has two known problems.** In-sim V-Sync combined with DLSS frame generation has caused stutter since SU6.1 ([MSFS forums](https://forums.flightsimulator.com/t/su6-1-vsync-nvidia-dlss-framegen-causing-huge-frame-rate-degredation/775582)). NVIDIA drivers from about 580.88 onward are reported to saturate the main thread when FG is on ([MSFS forums](https://forums.flightsimulator.com/t/nvdia-driver-from-580-88-causes-mainthread-to-saturate-50ms-when-using-framegen/754690?page=2)).
- **Apps that talk to the sim (SimConnect apps) can cause stutter.** Several of them running at once have been documented causing stutter at busy airports ([MSFS forums](https://forums.flightsimulator.com/t/simconnect-polling-by-multiple-apps-causing-stutters/776765)). This PC runs five or more, including a duplicate Ramp demo.
- **Big-airport approaches are a known problem.** Stutter on approach at heavy airports has been reported since SU5, with no official fix ([MSFS forums](https://forums.flightsimulator.com/t/persistent-stutters-and-flight-interruptions-since-su5-on-high-end-pc/765121?page=18)).

The plan below goes from free and instantly reversible to risky. Make one change per test flight and measure main-thread milliseconds, not FPS. Most of the evidence is community forum reports rather than statements from Asobo or NVIDIA, so every change is an experiment, and its result goes in the log at the end.

> **Hard rule built into this plan:** nothing here modifies, moves or deletes MSFS 2024 install, Community-folder or aircraft files. Every change is an in-sim, in-EFB, NVIDIA, Windows or BIOS setting. The one optional step that touches add-ons is marked as **for the pilot to do by hand**.

---

## Quick reference: the rule set

| # | Rule | Why |
|---|---|---|
| R1 | **Diagnose before changing anything.** Watch the Developer Mode FPS panel *during* a stutter. If it says "Limited by main thread" or the main thread jumps above 25 ms, it is a CPU/sim problem: use Phases 2–5. If it says "Limited by GPU" or VRAM is above ~90% of 16 GB, it is a GPU problem: use Steps 3.5, 3.6 and 4.x. | Setting the wrong things wastes evenings. |
| R2 | **One change per test flight, same test flight every time.** | Otherwise there is no way to tell what fixed it. |
| R3 | **Judge by frame-time spikes, never by average FPS.** 100 FPS with 35 ms spikes feels worse than a locked 60. | Stutter is a frame-time problem. |
| R4 | **Dev-mode FPS = base frames. NVIDIA overlay = final frames.** About 50 in dev mode and about 100 on the overlay means 2× FG is working. | Dev mode does not count generated frames ([MSFS forums](https://forums.flightsimulator.com/t/frame-generation-lowers-base-performance-mainthread-hit/635907)). This explains the "40 off / 30s on" confusion. |
| R5 | **Never stack in-sim V-Sync with frame generation.** Use only one frame limiter in total. | Known bug since SU6.1. |
| R6 | **Frame generation cannot fix a main-thread limit.** It costs base frames and at least 1 GB of VRAM. | [Flightsim.to](https://flightsim.to/guides/the-complete-msfs-2024-performance-optimization-guide-more-fps-less-stutter-better-flights) |
| R7 | **Keep NVIDIA Global settings at defaults.** Change only the MSFS program profile. | Easy rollback with the "Restore" button. |
| R8 | **Keep Hardware-Accelerated GPU Scheduling (HAGS) ON.** | Frame generation needs it. |
| R9 | **Fewer SimConnect apps means fewer hitches.** Close them, then add them back one at a time. | Each app polls the sim. |
| R10 | **Before any change, screenshot or write down the old value.** Before BIOS changes, save a BIOS profile to USB. | That record is the rollback plan. |
| R11 | **The first flight after an aircraft or sim update does not count.** | The A350 recompiles its code (WASM) after updates ([MSFS forums](https://forums.flightsimulator.com/t/inibuilds-a350/622711?page=52)). |

**Risk key:** Risk: Low (instant toggle) · Medium (reboot, security trade-off or driver reinstall) · High (BIOS; record everything first).

---

## The test flight and how to measure it

Pick one test flight and repeat it exactly every time: the **A350 V2 from about 30 nm out, flying the same STAR or ILS into EFHK, at the same time of day**, ideally evening, because that is when it stuttered. For a second control flight, use the same approach in a different airliner, such as the iniBuilds A330 or a default airliner. If the other aircraft is smooth and the A350 is not, the aircraft is the main problem, not the PC.

Turn on three gauges.

1. **MSFS Developer Mode FPS panel:** Options › General Options › Developer › Developer Mode **On**, then in the dev toolbar Options › **Display FPS**. It shows main-thread ms, whether the sim is "Limited by main thread" or "Limited by GPU", and VRAM use ([Flightsim.to](https://flightsim.to/guides/the-complete-msfs-2024-performance-optimization-guide-more-fps-less-stutter-better-flights)). At a 60 FPS cap, the main thread should sit around **16 ms**, and around 9–10 ms at 100 ([MSFS forums](https://forums.flightsimulator.com/t/persistent-20ms-mainthread-time-with-ryzen-7-7800x3d-and-4080-super/759167?page=5)). One user reports Smart Docking can hide the true main-thread load, so leave it off when measuring ([MSFS forums](https://forums.flightsimulator.com/t/nvdia-driver-from-580-88-causes-mainthread-to-saturate-50ms-when-using-framegen/754690?page=2)). Turn Developer Mode off again after testing.
2. **NVIDIA overlay:** Alt+Z › Statistics › Statistics View › **DLSS** or a Custom view, then Alt+R to toggle it in game. It shows final FPS and whether DLSS or FG is actually active ([NVIDIA](https://nvidia.com/en-us/geforce/news/nvidia-app-global-dlss-overrides-rtx-40-series-smooth-motion)). FG only shows as active **in flight, outside menus, with MSFS as the active window** ([MSFS forums](https://forums.flightsimulator.com/t/dlss-frame-generation-dlss-g-completely-non-functional-in-msfs-2024-after-driver-update-exhaustive-troubleshooting-done/766882)).
3. **Optional frame-time graph:** CapFrameX or PresentMon records 1% lows and spikes so runs can be compared objectively. This is a suggestion; no documentation for these tools was checked.

For each run, write four numbers in the log: **typical main-thread ms, worst spike ms, peak VRAM, and a 1–5 smoothness rating.**

---

## Phase 0 — Make the rollback plan before touching anything

Take screenshots of every MSFS graphics and traffic options page, the NVIDIA App's Program Settings page for MSFS 2024, and NVIDIA Control Panel › Manage 3D settings, both the Global tab and the Program tab. In Windows, create a **System Restore point** (search "Create a restore point" › Create). Then record:

- the HAGS state
- the active power plan (`powercfg /getactivescheme` in a terminal)
- the Virtualization-based security (VBS) line in `msinfo32`
- Memory Integrity (Windows Security › Device security › Core isolation)
- the pagefile setting
- the refresh rate
- the driver version

Before any BIOS step, save a BIOS profile to USB or photograph every page that will be changed. A BIOS update can reset the security chip that stores the Windows Hello PIN and BitLocker keys (fTPM) ([MSFS forums](https://forums.flightsimulator.com/t/optimizing-bios-for-msfs-2020-2024-tips-advice-and-discussion/756831?page=9)).

---

## Phase 1 — Free checks that catch the simple causes (all Low risk)

| Step | Change | Exact path | Set to | Revert |
|---|---|---|---|---|
| 1.1 | Sim version | Main menu › version shown, or Xbox/Steam update | **SU7.4 (1.9.37.0)** or newer | Cannot roll back; no need |
| 1.2 | Refresh rate | Settings › System › Display › Advanced display › Choose a refresh rate | Monitor **maximum**; **Dynamic refresh rate Off** | Pick the old value |
| 1.3 | HAGS | Settings › System › Display › Graphics › Advanced graphics settings › Hardware-accelerated GPU scheduling | **On** (then reboot) | Toggle back and reboot |
| 1.4 | NVIDIA App DLSS overrides | NVIDIA App › Graphics › Program Settings › Microsoft Flight Simulator 2024 › DLSS overrides | **"Use the 3D application setting" / default** for Frame Generation and MFG | Choose the old value from the Phase 0 screenshot |
| 1.5 | NVIDIA Smooth Motion | Same page | **Off** | Toggle back |
| 1.6 | "High performance" GPU for MSFS | Settings › System › Display › Graphics › MSFS 2024 › Options | **High performance** | Set back to "Let Windows decide" |
| 1.7 | Re-fly the test **twice** | — | Ignore the first flight after the V2 install | — |

**Step 1.1.** SU7.4 fixed "SimObjects stuttering when moving slowly", which affects taxiing traffic and ground vehicles at airports ([SU7.4 notes](https://forums.flightsimulator.com/t/release-notes-microsoft-flight-simulator-2024-sim-update-7-4-1-9-37-0/782920)).

**Step 1.2.** After a clean driver reinstall, Windows reset one 5080 owner's monitor to 60 Hz, and that alone caused the stutter ([MSFS forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700/16)).

**Step 1.3.** HAGS is a prerequisite for DLSS frame generation ([CDPR support](https://support.cdprojektred.com/en/witcher-3/pc/saves/issue/2278/dlss-frame-generation-how-to-enable-hardware-accelerated-gpu-scheduling)). If the toggle is greyed out, that usually means a driver problem, not a hardware one. Install the driver from NVIDIA, not from Windows Update ([Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5911034/hardware-accelerated-gpu-scheduling-(hags)-toggle)).

**Step 1.4.** This step resolves the "NVIDIA App says FG is off" puzzle. The App's frame-generation overrides only apply **when FG is already on in-game**, so "Off" there mostly means "not overriding", not "disabled" ([NVIDIA](https://nvidia.com/en-us/geforce/news/nvidia-app-global-dlss-overrides-rtx-40-series-smooth-motion)). One user found that setting the override to "Recommended" actually **blocked** FG in MSFS, and resetting it to use the 3D application setting fixed it ([MSFS forums](https://forums.flightsimulator.com/t/dlss-frame-generation-dlss-g-completely-non-functional-in-msfs-2024-after-driver-update-exhaustive-troubleshooting-done/766882)). On SU7 and later, use the sim's own Dynamic, 2× or 3× FG options rather than forcing multi-frame generation from the App ([MSFS forums](https://forums.flightsimulator.com/t/nvidia-geforce-game-ready-driver-617-42/778148)).

**Step 1.5.** Turn Smooth Motion off whenever DLSS FG is available ([MSFS forums](https://forums.flightsimulator.com/t/dlss-frame-generation-dlss-g-completely-non-functional-in-msfs-2024-after-driver-update-exhaustive-troubleshooting-done/766882)).

---

## Phase 2 — Background apps: the duplicate Ramp and the overlays go first (all Low risk)

Overlays and polling utilities have real track records. A Windows 24H2 stutter was eventually traced to **MSI Afterburner** ([MSFS forums](https://forums.flightsimulator.com/t/windows-11-25h2-24h2-and-msfs-observations-insights-issues-and-tips/657704?page=7)), and ASUS GPU Tweak caused periodic stutter ([ROG forum](https://rog-forum.asus.com/t5/asus-software/periodic-stuttering-when-gpu-tweak-is-running/td-p/1096316)). SimConnect apps are even more relevant here. **Two SimConnect apps running together**, plus GSX and a complex airliner, cost over a third of FPS at busy airports, and closing either one restored performance ([MSFS forums](https://forums.flightsimulator.com/t/simconnect-polling-by-multiple-apps-causing-stutters/776765)). **Navigraph SimLink** causes a 1-second "heartbeat" stutter while the aircraft is moving, which is still unresolved ([Navigraph forum](https://forum.navigraph.com/t/simlink-causes-regular-1s-frame-stutters-when-aircraft-is-moving/23651)).

No source was found naming Overwolf, OBS, Discord, LG HUB or Razer specifically. They are suspects by analogy: in-game overlays and polling utilities are the same class of software as the confirmed culprits above.

**Method:** fly one baseline test with **everything below closed** (quit from the system tray, not just by closing the window). If that flight is smooth, add back one app per flight, starting at the bottom of the table. A **rhythmic** hitch, every 1–4 seconds, that vanishes when one app closes points straight at the culprit.

| Step | App | Action for the test | Revert |
|---|---|---|---|
| 2.1 | **Ramp, duplicate/demo instance** | Quit the demo instance permanently. Two copies poll SimConnect twice. | Relaunch |
| 2.2 | **Overwolf** | Quit it fully. If it stays installed, turn off its in-game overlay for MSFS in Overwolf Settings › Overlay & Hotkeys. | Relaunch or re-enable |
| 2.3 | OBS Studio | Quit when not recording | Relaunch |
| 2.4 | Discord | Quit, or User Settings › Game Overlay › **Off** | Re-enable |
| 2.5 | NVIDIA overlay / Instant Replay | Keep the overlay for measuring, but turn **Instant Replay / background recording Off** (Alt+Z › Recording) | Turn back on |
| 2.6 | Spotify, LG HUB, Razer App Engine | Quit for the test | Relaunch |
| 2.7 | Logbook, Ramp (main), Glareshield | Quit all three, then add back one per flight | Relaunch |
| 2.8 | Navigraph SimLink, if used | Quit | Relaunch |
| 2.9 | iniManager | Quit after updating the aircraft. It does not need to run in flight. | Relaunch |
| 2.10 | vPilot | Point model matching at **FSLTL lightweight models only**, not every installed model | Restore the old rule set |
| 2.11 | WINGFLEX bridge | Test one flight without it and without any MCDU pop-outs | Relaunch |

**Step 2.10.** vPilot loading *every* installed model, including PMDG, caused smooth flights to stutter on final approach. Restricting model matching to FSLTL fixed it ([Avsim](https://www.avsim.com/forums/topic/648780-super-fluid-until-final-approach-facepalm/)). FSLTL model-matching rule sets for MSFS 2024 exist ([flightsim.to](https://flightsim.to/addon/114170/yebbert-model-matching-vmr-pack-for-msfs-2024)). This matters on VATSIM into a busy hub like EFHK.

**Step 2.11.** No source covers WINGFLEX either way. Each extra instrument pop-out adds the same display rendering load that Step 3.3 deals with.

**If one of the pilot's own tools is the culprit,** the developer-side fix is to request SimConnect data less often, for example once a second instead of every frame. That idea comes from how SimConnect works, not from a cited source.

---

## Phase 3 — In-sim settings that actually move main-thread time (all Low risk)

Change these in order and re-fly after each one. Every revert is "set back to the Phase 0 screenshot".

| Step | Setting | Path | Recommended value | Evidence |
|---|---|---|---|---|
| 3.1 | **Off-Screen Terrain Pre-Caching** | Options › Graphics | **Medium** (Low if VRAM is near full) | Strongest single-setting evidence: same GPU, same aircraft |
| 3.2 | **Traffic**: Live/AI aircraft, airport ground services, road and sea traffic | Options › Traffic | AI/Live **Off or Low** for the EFHK test; ground services and road **Low** | Live Traffic at hubs caused cyclic 100% main-thread stutter |
| 3.3 | **Glass Cockpit Refresh Rate** | Options › Graphics | **Medium**, then **Low** | Big lever for display-heavy airliners |
| 3.4 | In-sim ATC window | Close or hide it in flight (vPilot is used instead) | **Closed** | Stopped stutters on two flights, one of them an A35K |
| 3.5 | Anti-aliasing / upscaler | Options › Graphics | **DLSS Quality, not DLAA** | DLAA plus Ultra can exceed 16 GB |
| 3.6 | Texture Resolution | Options › Graphics | Step down one level only if dev-mode VRAM is above ~90% | VRAM ceiling |
| 3.7 | Fauna | Options › Graphics | **Off** | Partial fix in the landing-stutter thread |
| 3.8 | Terrain / Object LOD | Options › Graphics | Test **TLOD 150–200, OLOD 100–150** | Conflicting evidence |
| 3.9 | Rolling Cache | Options › General Options › Data | **On, 64–256 GB on the fastest NVMe** | Mixed evidence |
| 3.10 | Photogrammetry | Options › General Options › Data | **Off for one diagnostic flight only** | Helped one user; no effect for another |

**Step 3.1.** On the same 5080 + 64 GB setup, in the iniBuilds A350, both High and Ultra caused 30–35 ms main-thread spikes, and **Medium mostly removed them**. The trade-off is a bit more loading when the camera pans ([MSFS forums](https://forums.flightsimulator.com/t/msfs-2024-severe-mainthread-stutters-in-cruise-flight-caused-by-terrain-pre-caching-high-ultra-especially-near-dense-terrain-photogrammetry-areas/769897)). That poster toggled photogrammetry, live weather, live traffic, drivers, ReBAR, HAGS, power plans and the rolling cache, and **none of them** fixed the cruise spikes.

**Step 3.2.** Turning off Live Traffic stopped cyclic stutter into KLAX, KJFK and similar hubs, where the main thread was pinned at 100% ([MSFS forums](https://forums.flightsimulator.com/t/live-traffic-at-large-hubs-causes-intermittent-stuttering-and-possible-cpu-spikes/697477)). If that fixes it, raise traffic back gradually.

**Step 3.3.** Glass cockpit displays are drawn with a web-page renderer (Coherent) that is expensive in MSFS 2024. On **High** it pushed the render thread to **40–50 ms**, against about 20 ms on Medium and 15 ms on Low. Asobo reproduced the problem ([MSFS DevSupport](https://devsupport.flightsimulator.com/t/coherent-has-a-massive-performance-impact-on-fs24/11311)). The A350 V2 has **six independently simulated display units** using new display technology ([flightsim.to](https://flightsim.to/project/50/inibuilds-a350-airliner-v2)), so this is probably the second-biggest lever after Step 3.1.

**Step 3.4.** Closing the ATC Comm window stopped stutters on two flights for one user, including an A35K flight ([MSFS forums](https://forums.flightsimulator.com/t/persistent-stutters-and-flight-interruptions-since-su5-on-high-end-pc/765121?page=18)).

**Steps 3.5 and 3.6.** VRAM matters on this PC specifically. The A350 V2 measured **15.3 GB** of GPU memory on another 7800X3D system ([iniBuilds forum](https://forum.inibuilds.com/topic/43400-bad-performance-on-a380-and-a350v2/)), and frame generation adds at least another 1 GB ([Flightsim.to](https://flightsim.to/guides/the-complete-msfs-2024-performance-optimization-guide-more-fps-less-stutter-better-flights)). That puts a 16 GB card at its ceiling. A 5080 user in the same situation was advised to switch from DLAA to DLSS Quality, because Ultra + DLAA can exceed the 5080's budget ([MSFS forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700)). If VRAM in dev mode stays above about 90%, drop Texture Resolution one level and turn Cubemap Reflections down ([Flightsim.to](https://flightsim.to/guides/the-complete-msfs-2024-performance-optimization-guide-more-fps-less-stutter-better-flights)).

**Step 3.7.** Turning Fauna off was one of the partial fixes reported in the long-running landing-stutter thread, along with restarting the sim on long flights ([MSFS forums](https://forums.flightsimulator.com/t/horrible-stuttering-fps-drops-at-airports-during-landing/717741?page=24)).

**Step 3.8.** LOD advice conflicts. One guide suggests TLOD 140–200 ([Flightsim.to](https://flightsim.to/guides/the-complete-msfs-2024-performance-optimization-guide-more-fps-less-stutter-better-flights)), while one 5080 user runs TLOD 400 ([MSFS forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700)).

**Steps 3.9 and 3.10.** Raising the rolling cache to 256 GB cured stutters for one user and did nothing for another. Turning photogrammetry off removed stutters for one user ([MSFS forums](https://forums.flightsimulator.com/t/persistent-stutters-and-flight-interruptions-since-su5-on-high-end-pc/765121?page=18)).

---

## Phase 4 — Frame pacing: lock the base rate instead of chasing 100 (Low risk)

The ~100 FPS final with frame generation on this PC means about a **50 FPS base**. When dense Helsinki scenery pushes the main thread, that base swings, and the swing is felt as stutter. The community's most consistent finding is that a **locked, sustainable base rate** feels smoother than a higher, swinging one. Fixed outputs like 30×2 = 60 or 38×2 = 75 were reported smoother than a variable ~80 ([MSFS forums](https://forums.flightsimulator.com/t/performance-boost-for-strong-hardware-g-sync-off-multi-frame-generation-msfs-2025/727473?page=13)).

One known bug also has to be avoided. Since **SU6.1, in-sim V-Sync combined with DLSS frame generation** causes frame-rate collapse and stutter, and in-sim FPS caps were still reported misbehaving with FG in October 2026 ([MSFS forums](https://forums.flightsimulator.com/t/su6-1-vsync-nvidia-dlss-framegen-causing-huge-frame-rate-degredation/775582)).

Test the three recipes below on the EFHK approach and keep the one with the flattest frame times.

| Recipe | In-sim | NVIDIA program profile | Notes |
|---|---|---|---|
| **A — Baseline, FG off** | FG **Off**, DLSS Quality, V-Sync **On** at refresh (or ½), Max FPS **60**, **Reflex On** | Low Latency Mode **Off**, Max Frame Rate **Off** | Shows what the CPU can sustain. Expect a main thread of about 16 ms. |
| **B — FG with a locked base** | FG **2×**, V-Sync **Off**, cap **40–50** (or 30 if it still swings) | V-Sync On *only if* using G-SYNC; Max Frame Rate Off | Output is the cap × 2. Avoids the SU6.1 bug. |
| **C — SU7 Dynamic FG** | FG **Dynamic** (or 3×), V-Sync **Off** | Overrides at app default (Step 1.4) | Needs driver 617.xx or newer. Reported smooth on the SU7 beta. |

**Recipe A.** This follows TenPatrol's 7800X3D baseline ([MSFS forums](https://forums.flightsimulator.com/t/persistent-20ms-mainthread-time-with-ryzen-7-7800x3d-and-4080-super/759167?page=5)) and other 5080 owners, who either run FG off with a 60 cap or FG 2× with a 30 cap ([MSFS forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700)).

**Recipe C.** On the SU7 beta, testers saw Dynamic, 2× and 3× FG options in the sim and reported "Dynamic seemed to be working pretty smoothly" ([MSFS forums](https://forums.flightsimulator.com/t/nvidia-geforce-game-ready-driver-617-42/778148)).

**G-SYNC, where used:** the one sourced recipe is G-SYNC on, NVIDIA Control Panel V-Sync **On**, in-sim V-Sync **Off**, and a cap 2–3 FPS below the refresh rate ([FlyAwaySimulation](https://flyawaysimulation.com/ask/answers/best-nvidia-control-panel-settings-msfs/)). Forum users are split on G-SYNC on versus off, so it is its own A/B test.

**Use only one frame limiter in total.** Remove any RTSS or NVIDIA Max Frame Rate cap while the in-sim cap is in use.

**Revert for all of Phase 4:** go back to the Phase 0 screenshots. In NVIDIA Control Panel, Manage 3D settings › Program Settings › MSFS 2024 › **Restore**.

---

## Phase 5 — A350 V2: in-aircraft toggles only (Low risk)

The A350 has a history of stutters specific to the aircraft. Version 1.2.7 fixed **a freeze when setting BARO or inserting an FMS route** ([msfsaddons](https://msfsaddons.com/2026/10/24/inibuilds-a350-v1-2-7-overhauls-lnav-and-vnav-ahead-of-the-free-v2/)). Both happen during descent, so this is a candidate for approach-phase hitches. Whether V2 brought the freeze back is unknown.

| Step | Change | Where | Set to | Revert |
|---|---|---|---|---|
| 5.1 | **FS24 Performance Mode**, if V2 still has it under that name | EFB/OIS settings | **On**, and keep the cockpit door **closed** | Toggle off |
| 5.2 | Cabin variant | Aircraft selection / EFB | A **"Lite"** cabin option, if offered | Pick the full cabin again |
| 5.3 | Aircraft version | iniManager › A350 › Update | Latest V2 hotfix (expect several in the first week) | Cannot roll back; no need |
| 5.4 | Nav data, only if hitches are **rhythmic** | Navigraph Navdata Center (installs the pilot's own nav data, not aircraft files) or the A350's EFB nav-data source option | Sim-default nav data for **one** diagnostic flight | Switch back |
| 5.5 | Control flight | Same EFHK approach in the A330 or a default airliner | — | — |

**Step 5.1.** Performance Mode hides the cabin and avionics bay while the cockpit door is closed ([FSElite](https://fselite.net/content/inibuilds-releases-a350-version-1-2-7-bringing/)). A once-per-second CPU spike reported in the A350 **did not appear in the no-cabin version** ([iniBuilds forum](https://forum.inibuilds.com/topic/35729-cpu-constant-stutter-spike/)).

**Step 5.4.** Navigraph data was once linked to rhythmic 2-second stutters in the A350 ([Navigraph forum](https://forum.navigraph.com/t/navigraph-navdata-causes-rhytmic-stutters-in-inibuilds-a350/20062)). That was an old version, and switching costs some approach types.

**Step 5.5.** If only the A350 stutters, report it on the iniBuilds forum with the dev-mode numbers and wait for hotfixes. Do not keep tearing apart a healthy PC.

**Optional, for the pilot to do by hand:** Asobo's own SU7.4 notes say outdated Community packages can hurt performance, and suggest testing without them ([SU7.4 notes](https://forums.flightsimulator.com/t/release-notes-microsoft-flight-simulator-2024-sim-update-7-4-1-9-37-0/782920)). Check for **duplicate EFHK or Helsinki packages**, such as a freeware EFHK plus MK-Studios EFHK V2 plus a city pack ([MSFS forums](https://forums.flightsimulator.com/t/new-release-mk-studios-helsinki-vantaa-efhk-v2-fs2020-2024/747189)). A test without add-ons is done by the pilot, using the sim's Content Manager or by temporarily moving the pilot's own add-ons. This plan does not touch those files.

---

## Phase 6 — NVIDIA driver: clean install, then an optional rollback test (Medium risk)

From about driver **580.88**, users report that frame generation pushes the main thread to 33–50 ms. One RTX 5080 owner saw lower main-thread latency with **FSR 3 frame generation** than with NVIDIA's ([MSFS forums](https://forums.flightsimulator.com/t/nvdia-driver-from-580-88-causes-mainthread-to-saturate-50ms-when-using-framegen/754690?page=2)). The most-cited "known good" driver for RTX 50 cards is **577.00** ([MSFS forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700/16)). Recent drivers get mixed-to-positive reports, though; one tester on 617.42 said the main thread "got better" ([MSFS forums](https://forums.flightsimulator.com/t/nvidia-geforce-game-ready-driver-617-42/778148)).

| Step | Change | How | Revert |
|---|---|---|---|
| 6.1 | Note the current driver version | NVIDIA App › Drivers | — |
| 6.2 | **Clean install of the current driver** | DDU in Safe Mode with the network unplugged, then install driver + PhysX. Block Windows Update drivers with Group Policy "Do not include drivers with Windows Updates". | Reinstall the previous version (keep its installer) |
| 6.3 | Afterwards, **re-check the refresh rate (Step 1.2) and HAGS (Step 1.3)** | — | — |
| 6.4 | *Optional A/B:* **577.00** | Same DDU method | DDU, then reinstall the current driver |
| 6.5 | *Optional A/B:* FSR 3 FG instead of DLSS FG | In-sim frame generation option | Switch back |

**Step 6.2.** This is the method recommended by TenPatrol, a regular on the MSFS forums ([MSFS forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700/16)). TenPatrol also skips installing the NVIDIA App. That choice is the pilot's, because skipping it removes the overlay used for measuring.

**Step 6.4.** 577.00 predates SU7's Dynamic multi-frame generation support and recent Game Ready optimisations. It is a **diagnostic only, not a permanent fix**.

---

## Phase 7 — Windows changes with a trade-off (Medium risk)

| Step | Change | Path | Set to | Risk | Revert |
|---|---|---|---|---|---|
| 7.1 | Pagefile | System › About › Advanced system settings › Performance Settings › Advanced › Virtual memory | **System managed** (never disabled, never odd manual values) | Low | Restore the old values |
| 7.2 | Defender exclusions | Windows Security › Virus & threat protection › Manage settings › Exclusions | Add the MSFS install, Community folder, **LocalCache / Local Packages** and rolling-cache folders | Medium (small security trade-off) | Remove the exclusions |
| 7.3 | **Memory Integrity (part of VBS)** | Windows Security › Device security › Core isolation details › Memory integrity | **Off**, reboot, then check `msinfo32` shows "Virtualization-based security: Not enabled" | Medium | Turn on and reboot |
| 7.4 | Power plan | Control Panel › Power Options | Balanced or High Performance: little difference on a 7800X3D | Low | `powercfg /setactive <old GUID>` |
| 7.5 | Fast Startup | Control Panel › Power Options › Choose what the power buttons do | **Off** | Low | Tick it again |

**Step 7.1.** One 16 GB card's "VRAM spike" stutter turned out to be **wrongly set manual pagefile values**, and fixing them cured it ([MSFS forums](https://forums.flightsimulator.com/t/sudden-vram-spike-during-flight-msfs2024/766226)). Disabling the pagefile has caused crashes ([Avsim](https://www.avsim.com/forums/topic/681374-optimise-windows-11-for-msfs2024/)).

**Step 7.2.** The evidence for this is anecdotal only ([MSFS forums](https://forums.flightsimulator.com/t/msfs-2024-severe-mainthread-stutters-in-cruise-flight-caused-by-terrain-pre-caching-high-ultra-especially-near-dense-terrain-photogrammetry-areas/769897)).

**Step 7.3.** This is the **best-measured Windows change** for MSFS. Tom's Hardware found MSFS gained the most of the 15 games it tested: about **10% average FPS and up to 15% in 1% lows** ([Tom's Hardware](https://www.tomshardware.com/uk/news/windows-vbs-harms-performance-rtx-4090)). Microsoft itself says gamers can turn it off and back on ([Microsoft Support](https://support.microsoft.com/en-us/topic/a255f612-2949-4373-a566-ff6f3f474613)). The cost is real, though: Memory Integrity protects against kernel-level attacks ([Avsim](https://www.avsim.com/forums/topic/681374-optimise-windows-11-for-msfs2024/)). **Turn it back on if the log shows no clear gain.**

**Step 7.4.** For single-CCD chips like the 7800X3D, the plan choice barely matters ([Avsim](https://www.avsim.com/forums/topic/681374-optimise-windows-11-for-msfs2024/)).

**Step 7.5.** Turning off Fast Startup, along with hibernation, gave one user a small reduction in stutter ([MSFS forums](https://forums.flightsimulator.com/t/windows-11-25h2-24h2-and-msfs-observations-insights-issues-and-tips/657704?page=7)).

**Skip the rest.** Game Mode, Xbox services and "Ultimate" plans have no MSFS-specific evidence.

---

## Phase 8 — BIOS and hardware: last, and only with a saved profile (High risk)

| Step | Change | Where | Set to | Revert |
|---|---|---|---|---|
| 8.1 | Check the GPU's PCIe link *(no BIOS change)* | GPU-Z › Bus Interface (click "?" for the load test) | Should read **x16 @ 5.0 or 4.0**, not x4 or x8 | Reseat the card or check M.2 lane sharing |
| 8.2 | Check the RAM layout *(no BIOS change)* | Task Manager › Performance › Memory › "Slots used" | 2 of 4 is ideal; with 4 of 4, consider Step 8.5 | — |
| 8.3 | **Resizable BAR (ReBAR)** A/B test | BIOS › PCI Subsystem / Advanced › Re-Size BAR Support | **Disabled** for one test session (leave Above-4G Decoding as it is) | Re-enable |
| 8.4 | SVM + IOMMU | BIOS › Advanced › CPU Configuration › SVM Mode; AMD CBS › NBIO › IOMMU | **Disabled**, only if Step 7.3 helped but `msinfo32` still shows VBS running | Re-enable. **Note:** this breaks WSL2, Hyper-V, Windows Sandbox and other VM software. |
| 8.5 | EXPO with 4 sticks | BIOS › Memory / AMD Overclocking › EXPO | If unstable: lower to **5600 or 5200**, or loosen timings | Restore EXPO profile 1 |
| 8.6 | Curve Optimizer, if one was ever set | BIOS › PBO › Curve Optimizer | **0** as a stability diagnostic | Restore the old offset |

**Step 8.3.** On a 16 GB RTX 5070 Ti with drivers from 591.44 on, **ReBAR caused main-thread stalls of about 50 ms**. Turning it off, or updating the motherboard BIOS, fixed it, and the original poster suspects **16 GB cards are more affected** ([MSFS forums](https://forums.flightsimulator.com/t/msfs2024-huge-performance-issues-since-nvidia-version-591-44-with-bios-resizeable-bar-enabled/754126)). Another 5080 owner saw no change from toggling it ([MSFS forums](https://forums.flightsimulator.com/t/msfs-2024-severe-mainthread-stutters-in-cruise-flight-caused-by-terrain-pre-caching-high-ultra-especially-near-dense-terrain-photogrammetry-areas/769897)), so this is an A/B test, not a sure fix.

**Step 8.4.** On AMD systems, VBS can keep running with Memory Integrity off when SVM is enabled, and disabling SVM stopped it ([MSFS forums](https://forums.flightsimulator.com/t/windows-11-25h2-24h2-and-msfs-observations-insights-issues-and-tips/657704?page=7)).

**Step 8.5.** Four DDR5 sticks on AM5 often cannot hold the higher speeds a two-stick setup reaches ([Level1Techs](https://forum.level1techs.com/t/ddr5-4-dimms-on-am5-whats-working-whats-not/197153)). Memory instability shows up as random hitches rather than obvious crashes.

**Step 8.6.** One 7800X3D owner runs −25 stably ([MSFS forums](https://forums.flightsimulator.com/t/optimizing-bios-for-msfs-2020-2024-tips-advice-and-discussion/756831?page=9)), but an unstable offset can show up as random hitches, so resetting it to 0 is a valid diagnostic.

**BIOS updates:** "if it works, leave it", unless a specific fix is the goal ([MSFS forums](https://forums.flightsimulator.com/t/optimizing-bios-for-msfs-2020-2024-tips-advice-and-discussion/756831?page=9)). Do not force PCIe Gen 4 just for stutter. That fix was for black screens and crashes on early 5080s ([Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/reviewer-reports-rtx-5080-fe-instability-pcie-5-0-signal-integrity-likely-the-culprit)).

### Still unknown

- No A350 V2 performance data has been published beyond one user's report, and iniBuilds has not commented.
- Asobo has not acknowledged the approach-stutter or V-Sync + frame-generation bugs. Neither appears as fixed in the SU7.x notes.
- There is no EFHK-specific frame-time data.
- No source tested Overwolf, OBS, Discord, LG HUB, Razer or WINGFLEX with MSFS 2024. They are in Phase 2 because overlays and SimConnect polling are proven culprits in general.

---

## Change log (copy this table and fill in one row per change)

| # | Date | Step | Setting (exact path) | Old value | New value | Test flight | Main-thread typical / worst spike (ms) | Peak VRAM (GB) | Smoothness 1–5 | Keep or revert? |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | | Baseline | — | — | — | A350 V2 → EFHK, about 30 nm | | | | — |
| 1 | | | | | | | | | | |
| 2 | | | | | | | | | | |
| 3 | | | | | | | | | | |
| 4 | | | | | | | | | | |
| 5 | | | | | | | | | | |
| 6 | | | | | | | | | | |
| 7 | | | | | | | | | | |
| 8 | | | | | | | | | | |

**Full rollback order, if everything goes wrong:**

1. In NVIDIA Control Panel, press Restore for the MSFS profile, and set NVIDIA App overrides back to the Phase 0 screenshots.
2. Set the in-sim settings back to the Phase 0 screenshots.
3. Turn Memory Integrity back on and reboot.
4. Remove the Defender exclusions.
5. Load the saved BIOS profile.
6. As a last resort, use the System Restore point from Phase 0.

## Summary

Most of the confusing behaviour has an ordinary explanation. Dev mode counts only base frames, so "FG on = 30s" was probably half the picture. The NVIDIA App's "Off" usually means "not overriding" rather than "disabled". And ~100 FPS on a 5080 can still stutter because the spikes come from the main thread, not the GPU.

The two cheapest, best-evidenced levers, **Terrain Pre-Caching on Medium** and a **lower Glass Cockpit Refresh Rate**, target that bottleneck directly. The duplicate Ramp instance and overlay apps cost nothing to rule out. If the iniBuilds A330 flies the same Helsinki approach smoothly after Phases 1–3 and the A350 V2 does not, the PC is not the problem. The aircraft is two days old and measurably heavier, and the fix will come from iniBuilds hotfixes rather than from Windows or BIOS changes. In that case, stop at Phase 5, keep the log, and hold off on the High-risk steps.

---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
