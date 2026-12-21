<img src="../brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# Lock the base frame rate, cut passengers first

Research notes, written Dec 20, 2026. Findings are community reports unless marked as measured.

**Summary:** most of this PC's settings already match what owners of 16 GB RTX 5080/4080 cards and X3D CPUs run at airliner hubs. **TLOD 175, OLOD 170, textures High, pre-caching High, scenery High and MSFS traffic Off/Low** sit in the community middle ([AVSIM](https://www.avsim.com/forums/topic/660872-airliner-settings-in-2024/); [MSFS Forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700)). The setup differs from theirs in five places, and all five cost frame-time on the ground:

- **Characters on High.** Passengers loaded at High can cost a full airliner **45–50% FPS** and cause **~600 ms** spikes while they spawn ([MSFS Forums](https://forums.flightsimulator.com/t/massive-performance-impact-when-spawning-passengers/742395)).
- **Raytraced shadows on.** Measured at about **12% FPS**, and they add about **4 ms of CPU time**, not just GPU ([MSFS Forums, SU4](https://forums.flightsimulator.com/t/msfs-2024-graphic-settings-overview-in-2026/757241)).
- **Depth of field and motion blur on Ultra.** Almost nobody on a similar rig runs them; every settings list found has them Off.
- **TAA render scale 120.** That is 1.44× the pixels of native. Posters at 1440p run TAA at 100–105.
- **Uncapped 3X frame generation with a Dynamic Settings target of 85.** 5080 owners who run uncapped frame gen report microstutter. The smoothest reports come from a **low, locked base frame rate multiplied up by frame gen**.

More expensive hardware does not fix this. The 7800X3D in this PC is the same CPU many RTX 5090 owners use, and they also see **roughly 18–45 FPS native at payware hubs** in heavy add-on airliners ([AVSIM](https://www.avsim.com/forums/topic/679715-msfs2024-performance-with-rtx5090-7800x3d/)).

The plan: keep the clouds and most visuals, cut the five items above, lock the frame rate, then put the freed headroom back into clouds (Ultra).

**Confidence.** Nearly all of the evidence is anecdotal forum posts: one rig, one scenario each. The only systematic per-setting measurement was made on SU4 (Feb 2026), with a 5070 Ti at 4K in the Fenix at KJFK. This PC is on SU7.4 (1.9.37.0, released 16 Dec 2026), so every percentage is a direction, not a promise.

## The rule set (quick reference)

| # | Rule | Why |
|---|---|---|
| R1 | **On the ground at hubs the sim is CPU-limited (main thread), not GPU-limited.** Settings that cost CPU time matter most: characters, traffic, TLOD, RT shadows, glass cockpit, the pilot's own Ramp aircraft. | Going 4080 → 5090 at the same CPU-heavy settings gained only ~5% ([AVSIM](https://www.avsim.com/forums/topic/679715-msfs2024-performance-with-rtx5090-7800x3d/page/2/)) |
| R2 | **GPU-only settings are where headroom is spent.** Clouds, shadow maps, contact shadows, reflections and AO can stay high, because the GPU has room while the CPU waits. | Clouds cost ~3–6% FPS from High to Ultra and use no extra VRAM (measured, SU4) |
| R3 | **Keep VRAM under ~90% of 16 GB.** In order, the things that fill it are TLOD, texture resolution, photogrammetry, frame gen (≥1 GB), render scale, and the A380/A350 cabins. | A 5080 at Ultra got "lack of resources" warnings ([MSFS Forums](https://forums.flightsimulator.com/t/msfs-2024-vr-performance-investigation-on-a-high-end-pc-multi-monitor-ssw-and-vram-observations/770342)) |
| R4 | **Output FPS = base cap × frame gen multiplier, and it must stay under 144.** Choose the base that holds at the *worst* airport flown. | A locked 30×2 or 38×2 was reported smoother than a swinging ~80 ([MSFS Forums](https://forums.flightsimulator.com/t/performance-boost-for-strong-hardware-g-sync-off-multi-frame-generation-msfs-2025/727473?page=13)) |
| R5 | **Use one frame limiter and one V-Sync, never two.** Keep V-Sync in the NVIDIA app and Off in the sim. | In-sim V-Sync combined with DLSS frame gen has caused stutter since SU6.1 ([MSFS Forums](https://forums.flightsimulator.com/t/su6-1-vsync-nvidia-dlss-framegen-causing-huge-frame-rate-degredation/775582)) |
| R6 | **The Dynamic Settings target should sit just below the base cap, not at the output FPS.** | GimbalAxis targets 25 against a 30 cap ([MSFS Forums](https://forums.flightsimulator.com/t/help-with-settings-msfs2024/777292)). No source confirms whether the target counts generated frames, so this is inference. |
| R7 | **Judge by frame-time smoothness when panning in the cockpit, not by average FPS.** | 60 FPS at higher TLOD beats 200 FPS at lower TLOD, according to a 5090 tester ([MSFS Forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700)) |
| R8 | **Make one change per flight, on the same test route and gate each time, and write down the old value first.** | Otherwise there is no way to tell which change helped |
| R9 | **Aircraft-side fixes come only from the aircraft's EFB, its options or iniManager. Never edit sim or aircraft files.** | The pilot's hard rule |

## This PC's settings vs what similar rigs run

The **Similar rigs** column is the range seen in posted settings from 5080/4080/5070 Ti + X3D owners, with 4090/5090 owners for context. **M** means measured (one tester, SU4, Fenix at KJFK on a 5070 Ti at 4K, unless another source is noted). **A** means anecdotal. To revert any row, set it back to the current value. All rows are in Options › Graphics or Traffic, plus the NVIDIA app.

| Setting | This PC | Similar rigs run | Suggested | Reason · cost · risk |
|---|---|---|---|---|
| **Characters quantity / variety / quality** | High / High / High | Off–Low (A) | **Quantity Low (or Off), Quality Low**, Variety any | Biggest main-thread lever in an airliner with passengers: about −45–50% in a full A320 (A) ([MSFS Forums](https://forums.flightsimulator.com/t/massive-performance-impact-when-spawning-passengers/742395)). The A380/A350 carry far more passengers (an extrapolation). Cost: emptier cabin and terminal. Low risk. Passenger weight is still simulated. |
| **Raytraced shadows** | On | Mostly Off (A) | **Off** | −12% FPS and +4 ms CPU (M). Cost: softer cockpit shadows. Low risk. |
| **Depth of field** | Ultra | Off in every list found (A) | **Off** | No measured cost. Blurs the distant scene in the cockpit. Low risk, instant to try. |
| **Motion blur** | Ultra | Off in every list found (A) | **Off** (A/B test it) | No measured cost. Some pilots like blur when panning, so judge it on the test flight. |
| **Anti-aliasing / render scale** | TAA 120 | TAA 100–105 or DLAA (A) | **TAA 100, then 110** if the displays look too soft | 120 is 1.44× native pixels, costing GPU and VRAM. It also leaves less GPU room for frame gen. No source measured 100 vs 120. TAA stays: users report DLSS and DLAA ghosting on PFD/ND numbers too ([AVSIM](https://www.avsim.com/forums/topic/677458-msfs2024-dlss-beats-taa/)). |
| **FidelityFX sharpening** | 100 | Not reported | **Keep** (raise it if RS drops to 100) | No data. Purely a matter of taste. |
| **Frame generation** | DLSS 3X, uncapped | 2X with a locked 30–45 base. Some 5090 owners run 3X/4X (A) | **Keep 3X or 2X, but lock the base** (see the frame pacing section) | Uncapped frame gen on a 5080 produced microstutter (A). FG adds ≥1 GB VRAM and does nothing for main-thread time ([flightsim.to](https://flightsim.to/guides/the-complete-msfs-2024-performance-optimization-guide-more-fps-less-stutter-better-flights)). |
| **Max frame rate (in-sim)** | None | 30–60 base (A) | **40** (hubs) or **47** (medium airports) | A locked base frame rate is the most-endorsed fix for smoothness. |
| **V-Sync** | NVIDIA app On, sim Off | Same (A) | **Keep** | Matches the sourced G-SYNC recipe, and it fixed the tearing on this PC. |
| **Dynamic Settings** | On, target 85 | Off, or a target just below the base cap (A) | **Off for the baseline test**, then **On with a target of 35** against a 40 cap | A target of 85 is probably above what the base can reach at a hub, so the sim keeps lowering detail (inference). |
| **Terrain LOD** | 175 | 150–200 at the gate; 300–400 only with a 30–40 lock or dynamic LOD (A) | **Keep 175**; 150 if the main thread stays high | Largest single setting in the test: 400 → 100 gave +26% FPS and −2.7 GB VRAM (M). Ground detail looks blurry below ~200. |
| **Object LOD** | 170 | 100–200 (A) | **Keep**, or 150 | Measured under 1% at an airport (M). Another ranking puts it higher (A). |
| **Off-screen pre-caching** | High | High–Ultra (A) | **Test Medium** | No FPS change and ~0.7 GB VRAM between Ultra and Medium (M). The tester felt High slightly reduces stutter. A same-rig A350 user, however, saw 30–35 ms main-thread spikes at High/Ultra that Medium fixed ([MSFS Forums](https://forums.flightsimulator.com/t/msfs-2024-severe-mainthread-stutters-in-cruise-flight-caused-by-terrain-pre-caching-high-ultra-especially-near-dense-terrain-photogrammetry-areas/769897)). Settle it on the test flight. |
| **Displacement mapping** | On | Off (A) | **Off** | About −10% FPS (M). Barely visible from an airliner cockpit. |
| **Buildings** | High | High | **Keep** | No measurable cost (M). |
| **Trees** | High | High (one user runs Low) | **Keep** | ~5% at an airport, but −20 FPS over dense forest (A). |
| **Plants / rocks** | High | Medium (A) | Medium (optional) | About −3%. Hard to see from a widebody. |
| **Grass** | High | Medium–High | Medium (optional) | Ultra → Medium gave +2.7% (M). |
| **Volumetric clouds** | High | **Ultra in most lists** (A) | **Keep High; try Ultra once the cuts above are done** | Costs the GPU only: 3–6% from High to Ultra, no VRAM (M). Medium looks bad. One 5090 VR user saw a CPU hit over London (A) ([MSFS Forums](https://forums.flightsimulator.com/t/5090-performance-and-benchmark-corner/705810)). |
| **Texture resolution** | High | High (A) | **Keep**; Medium only if VRAM is above 90% (A380) | Ultra → Medium saves ~2 GB VRAM and looks "nearly invisible" at 4K (M). |
| **Anisotropic filtering** | 16x | 16x | **Keep** | Not measured. Cheap on modern GPUs. |
| **Water waves** | High | Medium (A) | Medium | +3.3%, mostly CPU time (M). |
| **Shadow maps** | 1536 | 1536–2048 | **Keep** (2048 is free) | No measurable cost (M). |
| **Terrain shadows** | 512 | 512–1024 | **Keep** | Turning 1024 off gained only +2.7% (M). 2048 cost −15% ([launch-era test](https://forums.flightsimulator.com/t/fs2024-graphics-settings-and-performance-guide-11-20-2024/667840)). |
| **Contact shadows** | High | High–Ultra | **Keep** | No real cost (M). |
| **Windshield effects** | High | Medium (A) | **Medium** | High → Medium gave +6.9% FPS (M). Slightly less rain detail. |
| **Ambient occlusion** | Ultra | High (A) | **High** | Ultra → Medium gave +3.7% (M). High keeps the depth. |
| **Cubemap reflections** | 256 | 192–256 | **Keep**, or 192 | About 3–4% at the top setting (M). |
| **Raymarched reflections** | High | High | **Keep** | Negligible (M). |
| **Light shafts** | High | Not reported | **Keep** | No data. |
| **VFX particles** | High | Not reported | **Keep** | No data. |
| **Glass cockpit refresh** | High | Low–Medium (A) | **Medium** | Only 1.5% in one test (M). However, Asobo reproduced High pushing the render thread to 40–50 ms in display-heavy cockpits ([DevSupport](https://devsupport.flightsimulator.com/t/coherent-has-a-massive-performance-impact-on-fs24/11311)). The Fenix's custom displays may ignore this setting ([Fly Away Simulation](https://flyawaysimulation.com/ask/answers/best-fenix-a320-settings-msfs-2024/)). |
| **Airport services / parked aircraft / aircraft traffic** | Off–Low | Off–Low/Medium (A) | **Keep** | Static aircraft are called an "FPS killer" (A) ([MSFS Forums](https://forums.flightsimulator.com/t/msfs-2024-static-airplanes/667044)). |
| **Road traffic** | Medium | Low–Off (A) | **Low** | CPU cost, and not visible from the gate. |
| **Sea traffic** | Medium | Low–Off (A) | **Low/Off** | CPU cost. |
| **Fauna** | Medium | Off (A) | **Off** | Called "bug-level" ([flightsim.to](https://flightsim.to/guides/the-complete-msfs-2024-performance-optimization-guide-more-fps-less-stutter-better-flights)). It was also a partial fix in the landing-stutter thread. |
| **Ramp (the pilot's injector)** | ~90 aircraft | No equivalent data | **Test ~40–50 at hubs** | Measured on this PC: 15–20% of base FPS. No outside source measures per-aircraft main-thread cost. |

## Per-aircraft: the cabin is the hidden setting

The three aircraft load this PC very differently. The **iniBuilds A380** is the VRAM risk: a review run on a 9800X3D + RTX 5080 called it "one stressed graphics card" and listed high VRAM use as a downside ([msfsaddons](https://msfsaddons.com/2026/09/18/inibuilds-a380-airliner-review-4-engines-2-floors-and-one-stressed-graphics-card/)). The **A350** has historically been the main-thread risk: in one VR test on SU3 it averaged **27 ms CPU frame time against 14.7 ms** for the Fenix A321 ([iniBuilds forum](https://forum.inibuilds.com/topic/30721-a350-msfs-2024-vr-performance-comparison-bad-cpu-frametimes)). On a 7800X3D, the new V2 measured **28.3 ms main thread and 15.3 GB of GPU memory** ([iniBuilds forum](https://forum.inibuilds.com/topic/43400-bad-performance-on-a380-and-a350v2/)), which is effectively the whole card. The **Fenix** is the lightest of the three. Its v3.1 patch improved VRAM by up to about 1 GB and fixed a stutter when STEP ALT is set to ALT/FIX ([simFlight](https://www.simflight.com/2026/11/16/fenix-a320-v3-1-patch-1-update/)).

The aircraft-side options below are all toggles in the aircraft's own menus or iniManager. None of them edit files.

| Aircraft | Option | Where | Notes |
|---|---|---|---|
| **A380** | **Performance Mode** (hides the cabin while the cockpit door is closed) | EFB / aircraft options | The biggest free VRAM win. Keep the door closed. |
| **A380** | Simpler cabin instead of the full Emirates-style cabin | Aircraft selection | Lower load. |
| **A380** | Reduced Texture Pack | **iniManager** (iniBuilds' official installer) | Costs minor visual detail. This is an official install, but whether it fits the no-modifying-aircraft rule is the pilot's decision, and the pilot would install it by hand. Avoid community downscaled-texture mods. |
| **A350 V2** | **"Lite" cabin** variants; Performance Mode if V2 still has it | Aircraft selection / EFB | Lite cabins are new in V2, released 18 Dec 2026 ([msfsaddons](https://msfsaddons.com/2026/12/18/inibuilds-a350-v2-out-now-free-upgrade-msfs-2024/)). No outside FPS tests exist yet. |
| **A350 V2** | Install the latest hotfix | iniManager › Update | Expect hotfixes in the first weeks after release. The first flight after an update does not count, because the aircraft recompiles then. |
| **Fenix** | Keep the EFB display/render options at their defaults | Fenix EFB | Recommended by a third-party guide. Fenix publishes no performance guide. |
| **All** | Do not leave the sim EFB flight-plan page open with "Flight Performance: Auto" | Sim EFB | A reported stutter bug, still open ([MSFS Forums](https://forums.flightsimulator.com/t/pc-major-stuttering-and-fps-drops-when-efb-flight-performance-is-auto/741042)). |

Switching camera views is a known stutter trigger in these heavies: ChasePlane view switching on a 5080 ([MSFS Forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700)), and panel redraw when zooming out in the A380. That bears directly on the stutter seen when looking around the cockpit.

## Realistic expectations: 5090 owners hit the same wall

Owners of the fastest GPUs share this CPU, and with heavy airliners at payware hubs their numbers look similar (all anecdotal):

- **RTX 5090 + 7800X3D:** about **18 FPS at the gate** in the iFly 737 at CYYZ with traffic, GPU drawing only ~150 W. The owner concluded the system was CPU-limited (SU3) ([AVSIM](https://www.avsim.com/forums/topic/679715-msfs2024-performance-with-rtx5090-7800x3d/)).
- **9950X3D + 5090 in the iniBuilds A350:** about **20 FPS at KORD with a ~45 ms main thread**. The *Low* graphics preset still gave only ~30 FPS (SU3) ([MSFS Forums](https://forums.flightsimulator.com/t/low-fps-with-high-end-system/743218)).
- **5080 + 9850X3D at 1440p:** about **60 FPS with 2X frame gen** in the A350 at KJFK and the A380 at KEWR, but with microstutter ([MSFS Forums](https://forums.flightsimulator.com/t/high-end-but-stutters-for-5080-9850x3d-users-what-are-your-settings-or-close-to-my-specs-please-help/774700)). This is the closest match to this setup.

Smooth reports of 60–120 FPS almost always involve frame generation, a cap, default scenery, or a tool such as AutoFPS dropping TLOD to 50 on the ground. One "all Ultra" 5090 claim turned out to be exactly that ([AVSIM p.2](https://www.avsim.com/forums/topic/679715-msfs2024-performance-with-rtx5090-7800x3d/page/2/)).

So plan on a **native base of roughly 35–45 at heavy hubs** (an inference for this rig) and more at medium airports. The sim version moves these numbers too. SU7.2 benchmarked **3–5% slower than SU6** ([MSFS Forums](https://forums.flightsimulator.com/t/msfs-2024-su-7-2-benchmark-results/781016/1)). SU7 brought reports of VRAM creeping up during a session and of stutter on view switches ([MSFS Forums](https://forums.flightsimulator.com/t/msfs2024-su7-causes-severe-loss-of-fps-and-stuttering/778957)). SU7.4 fixed jerky movement of injected AI aircraft and other SimObjects, which users confirmed ([MSFS Forums](https://forums.flightsimulator.com/t/stuttery-ai-traffic-after-7-3/782661?page=3)).

## Frame pacing recipes for a 144 Hz G-SYNC panel

Every recipe keeps **G-SYNC on, NVIDIA app V-Sync On, in-sim V-Sync Off**, with **one cap in total**. The in-sim Max Frame Rate caps base frames: a 30 cap with 2X gives 60 ([MSFS Forums](https://forums.flightsimulator.com/t/help-with-settings-msfs2024/777292)). Nobody has posted the exact 144 Hz numbers below for a 5080. They are derived from the "base × multiplier stays under refresh" logic that the 5090 and 4090 owners use.

| Recipe | In-sim max FPS | FG | Output | Dynamic target | When to use |
|---|---|---|---|---|---|
| **A: Hub lock** (start here) | 40 | 3X | 120 | 35 | Heavy hubs in the A380/A350. A base of 40 is achievable there. |
| **B: High lock** | 47 | 3X | 141 | 42 | Medium airports and the Fenix. 47 stays just under 144, so G-SYNC stays in range (inference). |
| **C: Low-artifact lock** | 45–60 | 2X | 90–120 | cap −5 | If 3X shows smearing on PFD/ND numbers while panning. |
| **D: Diagnostic** | 48 | Off | 48 | Off | Shows what the CPU can hold. Compare the feel against A. |

If the in-sim cap misbehaves with frame gen (reported in October 2026, per the SU6.1 thread above), remove it. Then use the NVIDIA app's Max Frame Rate at the *output* value instead (for example 120), never both. This fallback is unverified for the installed driver. Uncapped 3X/4X with G-SYNC switched off worked for some 5090 owners, but a 7800X3D + 4090 owner found it "horrendous" ([MSFS Forums p.13](https://forums.flightsimulator.com/t/performance-boost-for-strong-hardware-g-sync-off-multi-frame-generation-msfs-2025/727473?page=13)). Since G-SYNC fixed the tearing on this PC, that approach is not recommended here.

## Test order: one change per flight

Fly the same test every time: the A350 or A380 at the same heavy-hub gate, pushback, taxi, takeoff, plus a short approach. Pan around the cockpit for 30 seconds at the gate. Keep the dev-mode FPS panel open: it shows base frames and whether the sim is "limited by main thread", and it shows VRAM.

| # | Change | What is being tested |
|---|---|---|
| 1 | Characters → Quantity Low/Off, Quality Low | Main thread at the gate |
| 2 | Raytraced shadows → Off | CPU + GPU |
| 3 | Frame cap Recipe A (40 × 3X) + Dynamic target 35 (or Off) | Frame-time smoothness when panning |
| 4 | Glass cockpit → Medium | Render thread |
| 5 | Pre-caching → Medium | Spikes vs pop-in |
| 6 | Ramp → ~45 aircraft at hubs | Main thread |
| 7 | DoF Off, then motion blur Off (two flights) | Look and feel when panning |
| 8 | Displacement Off; windshield Medium; AO High; water Medium | GPU headroom |
| 9 | TAA render scale 100, then 110 | GPU/VRAM vs display sharpness |
| 10 | Fauna Off; road/sea Low | Small CPU gains |
| 11 | **Spend:** clouds → Ultra; try Recipe B at medium airports | Get the visuals back |

Keep a change if panning feels smoother or main-thread spikes drop. If it does neither, revert it.

## Summary

Most common advice aims at GPU sliders, but similar-rig evidence says ground smoothness on this PC is decided by a handful of **CPU-side items**: passengers, RT shadows, glass cockpit refresh, the pilot's own parked-aircraft count, and an unlocked frame-gen pipeline. Fixing those frees the GPU for the visuals that matter most. Clouds can likely go to **Ultra** at no real cost once RT shadows and displacement are off, because clouds use no extra VRAM and only a few percent of GPU.

Two unknowns remain. The first is whether the Dynamic Settings target counts generated frames. The second is how the **A350 V2 and A380** behave after their first hotfixes, since no outside tests exist yet. The pilot's own test log on SU7.4 will be better evidence than anything posted so far.

---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
