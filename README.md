# Monster Hunter Blockbench Assets (`MH-blockbench-assets`)

[![License: CC BY-SA 4.0](https://img.shields.io/badge/Assets%20License-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE) [![License: Apache 2.0](https://img.shields.io/badge/Block--DSL%20License-Apache%202.0-blue.svg)](LICENSE-APACHE)

A curated, categorized collection of **`307` animated Blockbench 5 (`.bbmodel`) creatures**, **`220` SyncCraft Block-DSL (`.blockdsl`) source definitions**, and **`633` final studio renders** covering **Monster Hunter (`MHGU` → `MHW: Iceborne` → `MHR: Sunbreak` → `MH Wilds: Ascendance`)** plus the original **Antigravity × Gemini 4 Neon Reflection Trio** and the **`v43.0` Pixel-Composer-Parity `Generate -> Iterate -> Simulate -> Animate` TexGraph v5, Baked PBR Format, Colossal-Wing Dragon & Blockbench 5 PBR Plugin Showcase** — built with [SyncCraft](https://github.com/BaiTian6641/SyncCraft) and the `blockbench-sculpted-style` (`v37`–`v43.0`) pipeline.

> **Complete Four-Era Checklist:** See **[`FULL_ROSTER_MHGU_TO_ASCENDANCE.md`](FULL_ROSTER_MHGU_TO_ASCENDANCE.md)** for the species-by-species tracker across `MHGU`, `MHW: Iceborne`, `MHR: Sunbreak`, and `MH Wilds: Ascendance` (`100%` canonical Small Monsters + `100%` canonical non-collab Endemic Life & Village Mascots/Buddies).

Every entity folder contains:
- **Final `.bbmodel`** — Losslessly JSON-minified Blockbench 5 file with embedded `32 px/block` hand-painted textures (`64x` focal eyes) and verified in-place animations (`6–18` clips each).
- **Final `.blockdsl`** — Complete parametric SyncCraft Block-DSL source (geometry, rig, muscles, kinematics, and behavior clips).
- **`renders/`** — Curated final turnaround (`T2`), head/wing close-up, variant showcase, and animation filmstrip renders.

---

## Collection Overview

| Category | Families | Exported `.bbmodel` Models | `.blockdsl` Sources | Final Renders |
|---|---:|---:|---:|---:|
| **[Antigravity × Gemini 4 Neon Originals](#antigravity--gemini-4-neon-originals)** (`antigravity_gemini4_originals/`) | 3 | **4** | 3 | 15 |
| **[Large Monsters & Elder Dragons](#large-monsters--elder-dragons)** (`large_monsters/`) | 8 | **9** | 8 | 33 |
| **[Small Monsters](#small-monsters)** (`small_monsters/`) | 59 | **91** | 80 | 198 |
| **[Endemic Life & Village Companions](#endemic-life)** (`endemic_life/`) | 129 | **203** | 129 | 387 |
| **Total** | **199** | **`307`** | **`220`** | **`633`** |

---

## Antigravity × Gemini 4 Neon Originals

Three original signature creatures authored as an artistic self-reflection of **Antigravity × Gemini 4 Neon** across all three Monster Hunter scale tiers (Elder Dragon, Small Entity, and Endemic Life):

| Original Creature | Tier & Score | Reflection Concept | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Aethelion, the Neon Gravity-Weaver v6 (Elder Dragon)](antigravity_gemini4_originals/aethelion/)** | v43.0 Soaring Attached Celestial Wings + 3D Muscle Armor + Baked PBR Format + Gradient Eyes + UV v3 (96.9%) | Elder Dragon — Rebuilt monumental soaring cathedral wings (~370u span, ~2.3x body length) with 5 physically attached full-chord Twin-Spectrum Cyan/Magenta celestial membranes (0.00u floating gaps, 100% dorsal/ventral aligned, curved brushed-gold astrolabe tendon ribs, backlit SSS 0.88, 0 collisions, 0 Z-fight, G1-G14 PASS, 8020/8020 wing continuity PASS), 3D muscle-fitted obsidian armor (`anatomical_muscle_scales_pbr`), bilateral non-standard cyan-to-gold gradient eyes, interlocking tight UV v3 atlas (~97% padded), Baked Studio Albedo (`_baked.png`, `_baked.bbmodel`, `.synccraft.pbr.json`), LabPBR 1.3 + Bedrock MER + synchronized 8-frame animated PBR flipbooks. | 354/354 | 16/16 | [<img src="antigravity_gemini4_originals/aethelion/renders/aethelion_turnaround.png" width="220"/>](antigravity_gemini4_originals/aethelion/renders/aethelion_turnaround.png) |
| **[Gravlynx (Zero-G Neon Lynx)](antigravity_gemini4_originals/gravlynx/)** | v39.4 Original Small Monster / Companion (9.96/10) | Small Entity — Agile obsidian-and-cyan lynx with hovering orbital shoulder crescents and luminous star-tuft ears, leaping effortlessly across gravity wells. | 149 | 8 | [<img src="antigravity_gemini4_originals/gravlynx/renders/gravlynx_turnaround.png" width="220"/>](antigravity_gemini4_originals/gravlynx/renders/gravlynx_turnaround.png) |
| **[Lumenorb (Neon Prism Sprite)](antigravity_gemini4_originals/lumenorb/)** | v39.4 Original Endemic Life (9.93/10) | Endemic Life — Floating prismatic crystal wisp with dual counter-orbiting aurora rings and twin diamond-petal wings pulsing with Gemini 4 Neon starlight. | 71 | 6 | [<img src="antigravity_gemini4_originals/lumenorb/renders/lumenorb_turnaround.png" width="220"/>](antigravity_gemini4_originals/lumenorb/renders/lumenorb_turnaround.png) |

---

## Industry-Standard Procedural Texture Engine & Commercial Studio (`synccraft studio` v52.0 / `TexGraph v16` · `230` Typed Nodes · 3D Multi-Material PBR Painting Layers · Curve/Spline Editor · AST-Sandboxed `script_expr` & `.syncpack` Marketplace · Multi-Asset Batch Bakery · 30–60 FPS GPU Ring Playback · Blockbench 5 Live SSE Bridge · `.syncmat` & MaterialX 1.38) & Blockbench 5 Plugin (`texgraph_showcase/`)

Built with SyncCraft `v52.0`'s **Commercial 5-Pane Interactive Node-Graph & WebGL 3D Lookdev PBR Workstation (`synccraft studio`, featuring Interactive 3D Multi-Material PBR Painting Layers `paint_layer_stack`, Interactive Fritsch-Carlson Monotone Cubic Spline Curve Editor `Curves`, AST-Sandboxed Vectorized Shader Script Node `script_expr`, 4-Pack `.syncpack` Node Macro Marketplace `Packs (4)`, Multi-Asset Batch Bakery CLI `synccraft batch-bake` & Studio Queue Modal `Batch`, 6×–83× Vectorized Mesh Baker + SHA-256 Disk Cache, Strict 1-to-1 `Open` File Loader & Persistent File Logging, zero-lag 30–60 FPS GPU WebGL Ring-Buffer playback, Double-Sided Two-Pass Beer-Lambert Crystal/Glass PBR, `Shift+Drag` / `☀ Light` HDRI & light orbit + 3D sun ray gizmo, Split Wipe `◧`, 360° Turntable GIF `🎬`, 2D `UV Wire`, Compound Subgraph Collapse `Ctrl+G`, Smart Magnetic Socket Auto-Snapping & Drop-on-Wire Splice, CTM 47-Tile / Wang 16-Tile Batch Generator, Blockbench 5 Live SSE Bridge `BB5`, GPU Color-ID 3D/2D Click-to-Pick UV Masking `🎯`, Box-Select Marquee + Comment Frames `Ctrl+J` + Reroute Dots, `.syncmat` Presets & ASWF MaterialX 1.38 / OpenPBR `.mtlx` export)**, **`TexGraph v16` (`230` typed atomic nodes across `24` categories with `100.0%` GUI Schema v4.0 & `0` preview fallbacks)**, **Milestone `v12` AI-Assisted Human-in-the-Loop Pipeline**, **3D Ray-Traced Precomputed Shadow / Bent-Normal / Thickness & UV-Edge Adjacency Solver**, **12-Channel Shared Special PBR Export (`synccraft.pbr.bundle/2.0`)**, **Declarative `.texdsl` Language**, and standalone **[Blockbench 5 PBR Texture Rebuilder & Live Link Plugin v2.0.0](plugins/synccraft_pbr_rebuilder/synccraft_pbr_rebuilder.js)**:

| Showcase | Highlights | Visual Preview |
|---|---|---|
| **[SyncCraft Studio v52.0 (`v16`) — 230-Node Commercial Pro Workstation: 3D Multi-Material PBR Paint Layers, Fritsch-Carlson Curve/Spline Editor, AST-Sandboxed `script_expr` & `.syncpack` Marketplace, Multi-Asset Batch Bakery](texgraph_showcase/v12_ai_studio_and_dragonborn/)** | **Live `1440×900` Real-Browser E2E + Exhaustive Security/Concurrency Stress Verified (`0` console/page/HTTP errors, zero topbar/timeline/curve clipping, `65/65` tests in `21.3s`, `230/230` typed nodes):** **Interactive 3D Multi-Material PBR Painting Layers (`paint_layer_stack`)** painting synchronized Albedo/Roughness/Metallic/Height-to-Normal/Emissive across 7 curated presets & non-destructive layers; **Interactive Curve / Spline Graph Editor (`Curves`)** with overshoot-free Fritsch-Carlson monotone cubic splines, linear & step tracks; **AST-Sandboxed `script_expr`** (zero `eval`/`exec`, 12/12 injection vectors blocked) + **4-Pack `.syncpack` Marketplace (`Packs (4)`)** with 1-click `+ Spawn` & save/import; and **Multi-Asset Batch Bakery (`synccraft batch-bake` + Studio `Batch` Modal)** baking `5/5` flagship assets into full `PBR v2.0 + MaterialX (.mtlx)` bundles with QA audits & `batch_bakery_report.json` ([v16 3D Multi-Material PBR Paint Layers on Kaelith](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_01_3d_pbr_paint_layers.png), [v16 Interactive Fritsch-Carlson Curve/Spline Graph Editor](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_02_curve_spline_editor.png), [v16 `.syncpack` Marketplace & Live AST-Sandboxed `script_expr`](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_03_syncpack_and_script_node.png), [v16 Multi-Asset Batch Bakery Queue Modal (`5/5 DONE`)](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_04_batch_bakery_queue.png)) | [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_01_3d_pbr_paint_layers.png" width="175"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_01_3d_pbr_paint_layers.png) [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_03_syncpack_and_script_node.png" width="160"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v16_03_syncpack_and_script_node.png) |
| **[SyncCraft Studio v51.1 (`v15.1`) — 228-Node Commercial Workstation, 6×–83× Faster Vectorized Mesh Baker + Cache, Zero-Glitch Epoch Guards, Strict 1-to-1 Project Open, Persistent File Log, 30–60 FPS GPU Ring, Double-Sided Crystal, Blender Math, 3D Brush, Subgraphs, CTM47 & BB5 Live SSE](texgraph_showcase/v12_ai_studio_and_dragonborn/)** | **Live `1440×900` Real-Browser E2E & Anti-Glitch Stress Verified (`0` console/page/HTTP errors, zero clipping, `58/58` tests in `18.3s`, `228/228` typed nodes):** **`5.7×` faster cold / `82.9×` faster cached `.bbmodel` loading** (vectorized NumPy baker + SHA-256 LRU & disk `.npz` cache), strict **monotonic `workspace_epoch` / `eval_seq` / WebGL `_texSlotGen`** anti-glitch pipeline, **1-to-1 Open File** (`.syncproj`/`.texdsl`/`.texgraph.json`/`.bbmodel`), **rotating `~/.synccraft/logs/synccraft_studio.log`** + UI **File Tail / Download .log**, zero-lag **30–60 FPS GPU Ring Playback**, **Double-Sided Beer-Lambert Crystal PBR** + 3-tier floor grid + X/Z axes, **`Shift+Drag` / `☀ Light` Orbit**, **Split Wipe (`◧`)**, **360° Turntable GIF (`🎬`)**, **2D `UV Wire`**, **3D/2D `🖌 Brush` Masks**, **14 Blender Math/Utility Nodes**, **Magnetic Wire Auto-Snap/Splice**, **Compound Subgraphs (`Ctrl+G`)**, **CTM 47-Tile / Wang 16 Export**, and **Blockbench 5 Live SSE Link (`v2.0.0`)** ([v15.1 Hardened Workstation + Open + Persistent File Log](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_1_hardened_and_file_log.png), [v15 Double-Sided Amethyst Crystal + Bright Grid + 30fps GPU Ring](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_01_crystal_grid_30fps.png), [v15 Live Split Before/After Channel Wipe + Light Orbit](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_02_split_wipe_and_light.png), [v15 Direct 3D Brush Mask Painting on Kaelith](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_03_3d_brush_mask.png), [v15 Compound Subgraph Group + Blender Math/Utility Previews](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_04_compound_group_math.png), [v15 CTM 47-Tile Connected Tileset Export Modal](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_05_ctm47_export.png)) | [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_1_hardened_and_file_log.png" width="175"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_1_hardened_and_file_log.png) [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_01_crystal_grid_30fps.png" width="160"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v15_01_crystal_grid_30fps.png) |
| **[SyncCraft Studio v50.0 (`v14`) — 211-Node Commercial Workstation, 3D Click-to-Pick UV Masking, HDRI+Clearcoat+Bloom Lookdev, Marquee/Frames/Reroutes, `.syncmat` Presets & ASWF MaterialX 1.38 (`.mtlx`)](texgraph_showcase/v12_ai_studio_and_dragonborn/)** | **Live `1440×900` Real-Browser E2E Verified (`0` console/page/HTTP errors, zero clipping, `QA 100/100`, `211/211` typed nodes):** 6 procedural **HDRI Lighting Rigs** + blurred sky backdrop (`Env`) + **Clearcoat GGX** + **FBO Emissive Bloom** + Chromatic Glass/Crystal Refraction + SSS; **GPU Color-ID 3D `🎯 Pick Part` & 2D UV Picking** auto-spawning `mask_uv_part` in 1 click; **Box-Select Marquee**, **Comment Frames (`Ctrl+J`)**, **Reroute Dots** (double-click wire), **Live Animated Swatches (`▶ Live`) & Live Animated Canvas Cards**, **Reusable `.syncmat` Preset Drawer (`6` built-in + user save/import)**, and **XML-validated ASWF MaterialX 1.38 / OpenPBR (`.mtlx`) Export** ([v14 Kaelith Cyber Neon HDRI + Clearcoat + Bloom](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_01_kaelith_hdri_bloom.png), [v14 GPU 3D Click-to-Pick Part Mask (`chest_core`)](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_02_3d_pick_part_mask.png), [v14 `.syncmat` Drawer + Comment Frames + Aged Brass 3D](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_03_syncmat_frames_brass.png), [v14 ASWF MaterialX 1.38 / OpenPBR Export Modal](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_04_mtlx_openpbr_export.png), [v14 Wire Reroute Dot & Live Graph](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_05_reroute_dot_wire.png)) | [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_01_kaelith_hdri_bloom.png" width="175"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_01_kaelith_hdri_bloom.png) [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_02_3d_pick_part_mask.png" width="160"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v14_02_3d_pick_part_mask.png) |
| **[SyncCraft Studio v49.3 (`v13`) — 210-Node Library, Seed-Adjustable Noises, 3D Smart Masks, Brass/Glass/Crystal PBR & Live Animated Browser (`synccraft studio`)](texgraph_showcase/v12_ai_studio_and_dragonborn/)** | **Live Real-Browser E2E Verified (`0` console/HTTP errors, `QA 100/100`):** `20` seed-adjustable Noise nodes + `21` Geometric Patterns + `8` 3D Model/UV Smart Masks + full Metal/Plastic/Glass/Crystal PBR sequencer + Live 8-Frame Animated Previews (`▶ LIVE ANIM`), Direct Node `✕` Delete Corner, Right-Click Context Menus & Clickable 3D Part Chips ([v13 20-Noise Browser + Live Animated Caustic Preview](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_01_anim_noise_browser.png), [v13 Brass & Transparent Crystal 3D + Clickable Part Chips](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_02_brass_crystal_3d_masks.png), [v13 Floating Node Context Menu & Brass Seed Control](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_03_context_menu_and_brass.png), [v13 Polished Studio Workstation & Live Playback](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_04_brass_crystal_polished.png)) | [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_01_anim_noise_browser.png" width="175"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_01_anim_noise_browser.png) [<img src="texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_04_brass_crystal_polished.png" width="160"/>](texgraph_showcase/v12_ai_studio_and_dragonborn/studio_v13_04_brass_crystal_polished.png) |
| **[Kaelith, the Chrono-Amethyst Artificer Dragonborn — Flagship Character (Silvery-White D&D Time Dragon × Amethyst Dragon × Antigravity × Gemini 4)](texgraph_showcase/kaelith_chrono_dragonborn/)** | **Built strictly under `SKILL.md` `§6.2–§6.5d` & `W1–W3 / T1–T2 / A1–A2`:** Master dragon head & **2-segment S-curved dragon neck** with **sculpted masseter jaw-hinge cushions**, **deep-hinged 4-step lower mandible**, **ventral champagne V-keel**, **backward-swept Time-Dragon chin blade**, and **zero-extrusion recessed Cyan→Amethyst→Gold gradient eyes** (`head_W/H=0.94`, `eye_vs_cranium=-0.26u`), `174` sculpted cuboids, `77` bones, **`0` SAT collisions**, **`G1–G14` ALL PASS**, **`verify_bbmodel_ground.py` PASS**. Upgraded `v14` [`.texdsl`](texgraph_showcase/kaelith_chrono_dragonborn/kaelith_chrono_dragonborn.texdsl) showcases **Brushed Celestial Brass (`mat_brass` + `material_weathering`)**, **Royal Velvet Coat (`mat_velvet_silk` + border-exact gold hem)** & **Faceted Royal Amethyst Horn Tines & Tail Crystals (`mat_crystal_gem`)** via `material_region_apply` (`QA 100/100`, `PASS_V39_3`, `lum_step=7.67`, `jump25=5.23%`, `glow=2.09%`), unified [`.syncproj`](texgraph_showcase/kaelith_chrono_dragonborn/kaelith_chrono_dragonborn.syncproj), and **4 contrasting QA-100 Chronal Variants** ([8-Panel Turnaround](texgraph_showcase/kaelith_chrono_dragonborn/T2_turnaround.png), [Head, Neck & Jaw Close-Up](texgraph_showcase/kaelith_chrono_dragonborn/T2_head_closeup.png), [4-Variant Showcase](texgraph_showcase/kaelith_chrono_dragonborn/kaelith_4variants_showcase.png), [A2 Filmstrip](texgraph_showcase/kaelith_chrono_dragonborn/A2_filmstrip.png), [Animated Eye/Rune GIF](texgraph_showcase/kaelith_chrono_dragonborn/kaelith_3d_animated_eyes_runes.gif)) | [<img src="texgraph_showcase/kaelith_chrono_dragonborn/T2_head_closeup.png" width="175"/>](texgraph_showcase/kaelith_chrono_dragonborn/T2_head_closeup.png) [<img src="texgraph_showcase/kaelith_chrono_dragonborn/T2_turnaround.png" width="160"/>](texgraph_showcase/kaelith_chrono_dragonborn/T2_turnaround.png) |
| **[SyncCraft Studio v48.0 (`v11`) — Commercial 5-Pane Interactive Node-Graph & WebGL 3D PBR Workstation](texgraph_showcase/v11_synccraft_studio/)** | **Initial Commercial Release (`0` console/HTTP errors):** Zero-dependency local workstation featuring live **WebGL 3D `.bbmodel` GGX PBR Stage**, **2D Nearest-Neighbor 3×3 Tile Canvas + Eyedropper**, **Infinite Node Graph Canvas** (`@pass` frames, color+shape sockets, cubic Bézier wires, Minimap, fuzzy `Tab`/`⌘K` Palette, centered Sugiyama layout), **Schema v4.0 Auto-Inspector (`144/144` nodes)**, **Animation Timeline**, **Bidirectional `.texdsl` Live Compiler**, and **Multi-Engine PBR v2.0 Export** ([3D Monolith Launch](texgraph_showcase/v11_synccraft_studio/studio_01_monolith_3d_pbr.png), [Connected Block 3×3 Tile](texgraph_showcase/v11_synccraft_studio/studio_03_connected_wall_3x3.png)) | [<img src="texgraph_showcase/v11_synccraft_studio/studio_01_monolith_3d_pbr.png" width="175"/>](texgraph_showcase/v11_synccraft_studio/studio_01_monolith_3d_pbr.png) [<img src="texgraph_showcase/v11_synccraft_studio/studio_03_connected_wall_3x3.png" width="160"/>](texgraph_showcase/v11_synccraft_studio/studio_03_connected_wall_3x3.png) |
| **[TexGraph v10 Seamless UV-Edge Geometric Solver, Connected Block Edges & 12-Ch Precomputed Shadow Special PBR](texgraph_showcase/v10_seamless_and_shadow_pbr/)** | **12-Panel Commercial Verification Sheet:** Row 1 proves **2D UV Seam Break (Before) → `triplanar_project` (UE 5.7 dithered) + `uv_seam_heal` (2,440 solved 3D edge pairs) + 3D Ray-Traced Overhang Shadow + Thickness** on a 5-box Temple Monolith; Row 2 proves **`block_edge_transition` connected 3×3 multi-block walls** (Moss Overhang, Forged Metal Frame, Arcane Glow Circuit, Carved Timber Bevel); Row 3 proves **True 3D Ray-Traced Shadow Map, Hemisphere Bent Normal, Ray-Traced Volume Thickness & 12-Ch Precomputed Shadow Special PBR** on the **Ironjaw Orc Warlord** + full `synccraft.pbr.bundle/2.0` (`_orm`, `_maskmap`, `_mer`, `_n`, `_s`, `_shadow`, `_bent_normal`, `_thickness`, `_baked`) & [`texgraph_node_schema.json`](texgraph_showcase/texgraph_node_schema.json) (**Schema `v4.0`**, `144/144` typed params!) | [<img src="texgraph_showcase/v10_seamless_and_shadow_pbr/v10_seamless_uv_and_shadow_pbr_sheet.png" width="340"/>](texgraph_showcase/v10_seamless_and_shadow_pbr/v10_seamless_uv_and_shadow_pbr_sheet.png) |
| **[TexGraph v9 Composable Pixel Composer Multi-Node `.texdsl` Suite & v8→v9 Expert Craft Upgrade](texgraph_showcase/v9_pixel_composer_suite/)** | **6 genuinely composable multi-node `.texdsl` graphs (`38–159` atomic nodes each!)** benchmarked directly against Hytale Chest, Wackyblocks Mech Armor, MakhamDev Fire (12f animated GIF) & Foliage Bush, Le Lu Shiny Arcane Gem (8f hold-frame GIF), and CMZW Seamless Turing Coral Stone — PLUS direct **v8→v9 Before/After Expert Craft Comparison** proving elimination of uniform 4-sided box frames, neon-lime blur & flat chests in favor of crisp 2–4 px directional pixel clusters, chipped bevels & Hytale 3D baked emissive bounce ([Pixel Composer Node-Graph Sheet](texgraph_showcase/v9_pixel_composer_suite/v9_pixel_composer_node_graphs_sheet.png), [v8→v9 Before/After Sheet](texgraph_showcase/v9_pixel_composer_suite/v9_expert_before_after_sheet.png), [Animated Flame GIF](texgraph_showcase/v9_pixel_composer_suite/outputs/pixel_composer_stylized_flame/animated/pixel_composer_stylized_flame.gif), [Animated Gem GIF](texgraph_showcase/v9_pixel_composer_suite/outputs/shiny_arcane_gem_animated/animated/shiny_arcane_gem_animated.gif)) | [<img src="texgraph_showcase/v9_pixel_composer_suite/v9_pixel_composer_node_graphs_sheet.png" width="175"/>](texgraph_showcase/v9_pixel_composer_suite/v9_pixel_composer_node_graphs_sheet.png) [<img src="texgraph_showcase/v9_pixel_composer_suite/v9_expert_before_after_sheet.png" width="160"/>](texgraph_showcase/v9_pixel_composer_suite/v9_expert_before_after_sheet.png) |
| **[Ironjaw Orc Warlord v9 — 100% `.texdsl` 7-Material Animated PBR Boss + 3D Emissive Bounce](texgraph_showcase/ironjaw_orc_warlord/)** | Original `84`-box sculpted Blockbench 5 Orc Warlord (`0` collisions, `min_y = 0.000`, `400×208` tight UV, **`QA 100/100`**) textured 100% via [`ironjaw_orc_warlord.texdsl`](texgraph_showcase/ironjaw_orc_warlord/ironjaw_orc_warlord.texdsl): Everbloom sage-olive pixel-clustered skin + scars + subtle ritual warpaint, **anti-wireframe broken-bevel forged steel** with battle chips & rivets, stitched leather harness, crimson embroidered loincloth, timber-wolf pelt mantle, ivory tusks, **Hytale 3D `bake_emissive_bounce`** from eyes & axe runes, and **8-frame `.mcmeta` hold-frame animated blinking ember eyes** ([3D Animated GIF](texgraph_showcase/ironjaw_orc_warlord/orc_3d_animated_eyes_runes.gif), [4× Face/Blink Macro](texgraph_showcase/ironjaw_orc_warlord/orc_face_and_gear_macro.png), [Multi-Pass Sheet](texgraph_showcase/ironjaw_orc_warlord/ironjaw_orc_warlord_multipass.png), [Inspector](texgraph_showcase/ironjaw_orc_warlord/ironjaw_orc_warlord_inspector.html)) | [<img src="texgraph_showcase/ironjaw_orc_warlord/orc_turnaround.png" width="175"/>](texgraph_showcase/ironjaw_orc_warlord/orc_turnaround.png) [<img src="texgraph_showcase/ironjaw_orc_warlord/orc_face_and_gear_macro.png" width="160"/>](texgraph_showcase/ironjaw_orc_warlord/orc_face_and_gear_macro.png) |
| **[TexGraph v9 Part-Aware `.texdsl` 3D Entity Suite — 8/8 `100/100` QA + Pixel Clusters + 3D GI Bounce](texgraph_showcase/v8_texdsl_suite/)** | All 8 real 3D creatures (**Husky Wolf, Red Fox, Barn Owl, Solar Phoenix, Emperor Scorpion, Reef Fish, Cobalt Dart Frog, Obsidian Magma Golem**) upgraded to crisp 2–4 px directional pixel clusters, ray-marched `heightmap_shadow` roof-tile overlaps, scalloped speckled Barn Owl breast plumage & 3D `bake_emissive_bounce` in clean 30-line [`.texdsl` programs](texgraph_showcase/v8_texdsl_suite/programs/): **8/8 `100/100` QA** ([Full-Body Sheet](texgraph_showcase/v8_texdsl_suite/v8_part_aware_3d_entities_sheet.png), [4× Face/Eye Macro Proof](texgraph_showcase/v8_texdsl_suite/v8_entity_face_eye_macro_sheet.png)) | [<img src="texgraph_showcase/v8_texdsl_suite/v8_part_aware_3d_entities_sheet.png" width="175"/>](texgraph_showcase/v8_texdsl_suite/v8_part_aware_3d_entities_sheet.png) [<img src="texgraph_showcase/v8_texdsl_suite/v8_entity_face_eye_macro_sheet.png" width="160"/>](texgraph_showcase/v8_texdsl_suite/v8_entity_face_eye_macro_sheet.png) |
| **[TexGraph v7 Multi-Domain Industry Suite — Seamless Blocks, Parametric SDF Items, Real Animals & Live 3D Entities](texgraph_showcase/v7_industry_suite/)** | Full 4-sheet multi-domain benchmark: **Seamless World Blocks** ([Cobblestone, Mossy Cobble, Oak Bark, Deepslate Prism Ore, Caustic Water, Ruin Stone](texgraph_showcase/v7_industry_suite/sheet_1_blocks_tiling_pbr.png)), **Parametric SDF + Directional Selout Items** ([8/8 `100/100` QA at `32×32`](texgraph_showcase/v7_industry_suite/sheet_2_items_forge.png)), **Real-Life Animal & Fantasy Creature Bio Swatches** ([Husky, Red Fox, Snow Leopard, Barn Owl, Scorpion Chitin, Reef Fish, Poison Dart Frog, Magma Golem, Phoenix](texgraph_showcase/v7_industry_suite/sheet_3_bio_swatches_pbr.png)), **Live 3D Blockbench Entities** ([8 real `.bbmodel` creatures painted procedurally](texgraph_showcase/v7_industry_suite/sheet_4_3d_entities_live.png)) + packed [`studio_tilesheet_atlas.png`](texgraph_showcase/v7_industry_suite/studio_tilesheet_atlas.png) | [<img src="texgraph_showcase/v7_industry_suite/sheet_4_3d_entities_live.png" width="175"/>](texgraph_showcase/v7_industry_suite/sheet_4_3d_entities_live.png) [<img src="texgraph_showcase/v7_industry_suite/sheet_2_items_forge.png" width="160"/>](texgraph_showcase/v7_industry_suite/sheet_2_items_forge.png) |
| **[Colossal Normal-Wing Dragon — Dual-Layer `0.5u` Wings, Organic Painterly Scales & Baked PBR](texgraph_showcase/colossal_wing_dragon/)** | Monumental `431u` wingspan (`1.96×` body length) with `0.5u` dual-layer dorsal/ventral wing slabs, orthogonal 3D bay projection, organic domain-warped scales, fluid-sim molten chest core, `0` collisions, `G1–G14` PASS, **`97.0%` tight UV v3**, Baked Studio Albedo (`_baked.bbmodel`) + [`colossal_dragon_inspector.html`](texgraph_showcase/colossal_wing_dragon/renders/colossal_dragon_inspector.html) | [<img src="texgraph_showcase/colossal_wing_dragon/renders/colossal_dragon_turnaround.png" width="175"/>](texgraph_showcase/colossal_wing_dragon/renders/colossal_dragon_turnaround.png) [<img src="texgraph_showcase/colossal_wing_dragon/renders/colossal_dragon_macro_and_baked.png" width="160"/>](texgraph_showcase/colossal_wing_dragon/renders/colossal_dragon_macro_and_baked.png) |
| **[Aethelion v7 — Dual-Layer `0.5u` Cathedral Wings, Organic Painterly Scales, Gradient Eyes & Baked PBR](antigravity_gemini4_originals/aethelion/)** | Soaring `378.5u` dual-layer `0.5u` cathedral wings (`2.35×` body length) buried `-0.77u..-2.29u` inside every spar (`99.2%–100.0%` dorsal/ventral parity, `0` collisions, `0` Z-fight, `G1–G14` PASS, `8020/8020` continuity PASS), organic painterly hide, bilateral gradient eyes, **`96.8%` padded UV v3**, Baked PBR bundle (`aethelion_baked.bbmodel`) + [`aethelion_texgraph_inspector.html`](antigravity_gemini4_originals/aethelion/aethelion_texgraph_inspector.html) | [<img src="antigravity_gemini4_originals/aethelion/renders/aethelion_turnaround.png" width="175"/>](antigravity_gemini4_originals/aethelion/renders/aethelion_turnaround.png) [<img src="antigravity_gemini4_originals/aethelion/renders/aethelion_wing_macro.png" width="160"/>](antigravity_gemini4_originals/aethelion/renders/aethelion_wing_macro.png) |
| **[Pixel-Composer VFX & Special Membrane Suite (`Generate -> Iterate -> Simulate -> Animate`)](texgraph_showcase/)** | `arcane_ember_vfx` (4-Pass `iterate_inline` + `fluid_smoke_sim` + `particle_sim` + `feedback_loop` + `wiggler` driver + 16-frame animated `.mcmeta` PBR flipbook — [`arcane_ember_vfx_multipass.png`](texgraph_showcase/arcane_ember_vfx_multipass.png)), upgraded `dragon_wing_membrane` (`64×64` arched tendons/pleats/tatters/SSS — [`dragon_wing_membrane_pbr_sheet.png`](texgraph_showcase/dragon_wing_membrane_pbr_sheet.png)), `temple_carved_stone`, `neon_hex_conduit`, `molten_dragon_scales`, `stylized_wood_and_foliage`, `aethelion_prism_blade` + [`texgraph_node_schema.json`](texgraph_showcase/texgraph_node_schema.json) (`v4.0`, `144` typed nodes) | [<img src="texgraph_showcase/arcane_ember_vfx_multipass.png" width="150"/>](texgraph_showcase/arcane_ember_vfx_multipass.png) [<img src="texgraph_showcase/dragon_wing_membrane_pbr_sheet.png" width="190"/>](texgraph_showcase/dragon_wing_membrane_pbr_sheet.png) |
| **[Rhenoplos v3 — Smooth-to-Pixel Hybrid Before/After + Tight UV v3 + Full PBR](texgraph_showcase/rhenoplos_before_after/)** | `512×512 (29.2%)` → **`464×208 (94.4% padded, 2.7× smaller)`**, silky sunlit olive-sage hide + calm chunky terracotta plates + clean ivory crest + amber gradient eyes + full LabPBR 1.3 + [`rhenoplos_inspector.html`](texgraph_showcase/rhenoplos_before_after/rhenoplos_inspector.html) | [<img src="texgraph_showcase/rhenoplos_before_after/rhenoplos_BEFORE.png" width="135"/>](texgraph_showcase/rhenoplos_before_after/rhenoplos_BEFORE.png) [<img src="texgraph_showcase/rhenoplos_before_after/rhenoplos_AFTER.png" width="135"/>](texgraph_showcase/rhenoplos_before_after/rhenoplos_AFTER.png) |
| **[Blockbench 5 PBR Texture Rebuilder Plugin (`plugins/synccraft_pbr_rebuilder/`)](plugins/synccraft_pbr_rebuilder/README.md)** | Install `synccraft_pbr_rebuilder.js` directly in Blockbench 5 (`File -> Plugins -> Load Plugin from File`) to import `.synccraft.pbr.json` / LabPBR 1.3 / Bedrock MER bundles, toggle live Three.js `MeshStandardMaterial` PBR preview, and rebuild/bake studio lighting into textures offline with `Undo`! | [`synccraft_pbr_rebuilder.js`](plugins/synccraft_pbr_rebuilder/synccraft_pbr_rebuilder.js) |

---

## Large Monsters & Elder Dragons

| Monster | Class | Status / Tier | Models | Elements | Clips | Preview |
|---|---|---|---:|---:|---:|---|
| **[Valstrax & Crimson Glow Valstrax](large_monsters/elder_dragons/valstrax/)** | `elder_dragons` | v39.3 Wing-Fixed + Jet Propulsion (A3) | 2 | 392/392 | 18/18 | [<img src="large_monsters/elder_dragons/valstrax/renders/valstrax_turnaround.png" width="220"/>](large_monsters/elder_dragons/valstrax/renders/valstrax_turnaround.png) |
| **[Primordial Malzeno](large_monsters/elder_dragons/primordial_malzeno/)** | `elder_dragons` | v38.6 Epic Boss | 1 | 302 | 18 | [<img src="large_monsters/elder_dragons/primordial_malzeno/renders/primordial_malzeno_turnaround.png" width="220"/>](large_monsters/elder_dragons/primordial_malzeno/renders/primordial_malzeno_turnaround.png) |
| **[Malzeno](large_monsters/elder_dragons/malzeno/)** | `elder_dragons` | v37 Polish Epic Boss | 1 | 347 | 18 | [<img src="large_monsters/elder_dragons/malzeno/renders/malzeno_turnaround.png" width="220"/>](large_monsters/elder_dragons/malzeno/renders/malzeno_turnaround.png) |
| **[White Fatalis](large_monsters/elder_dragons/white_fatalis/)** | `elder_dragons` | v37 Polish Epic Boss | 1 | 398 | 18 | [<img src="large_monsters/elder_dragons/white_fatalis/renders/white_fatalis_turnaround.png" width="220"/>](large_monsters/elder_dragons/white_fatalis/renders/white_fatalis_turnaround.png) |
| **[Legiana](large_monsters/flying_wyverns/legiana/)** | `flying_wyverns` | v38 Epic Boss | 1 | 293 | 8 | [<img src="large_monsters/flying_wyverns/legiana/renders/legiana_turnaround.png" width="220"/>](large_monsters/flying_wyverns/legiana/renders/legiana_turnaround.png) |
| **[Zinogre](large_monsters/fanged_wyverns/zinogre/)** | `fanged_wyverns` | v37 Polish Epic Boss | 1 | 526 | 16 | [<img src="large_monsters/fanged_wyverns/zinogre/renders/zinogre_turnaround.png" width="220"/>](large_monsters/fanged_wyverns/zinogre/renders/zinogre_turnaround.png) |
| **[Lagiacrus](large_monsters/leviathans/lagiacrus/)** | `leviathans` | v38 Epic Boss | 1 | 306 | 8 | [<img src="large_monsters/leviathans/lagiacrus/renders/lagiacrus_turnaround.png" width="220"/>](large_monsters/leviathans/lagiacrus/renders/lagiacrus_turnaround.png) |
| **[Arch-Tempered Wiggler (Wiggler x Fatalis)](large_monsters/special_bosses/arch_tempered_wiggler/)** | `special_bosses` | v39 Special Crossover Boss | 1 | 300 | 14 | [<img src="large_monsters/special_bosses/arch_tempered_wiggler/renders/at_wiggler_turnaround.png" width="220"/>](large_monsters/special_bosses/arch_tempered_wiggler/renders/at_wiggler_turnaround.png) |

---

## Small Monsters

Organized by Monster Hunter biological class (`11` classes, `59` family directories, `91` exported species & biome morphs — **100% of canonical species upgraded to `v39.3`/`v39.4`**).

### Bird Wyverns (`small_monsters/bird_wyverns/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Velociprey / Genprey / Ioprey / Giaprey](small_monsters/bird_wyverns/velociprey_pack/)** | v39.3 Certified | `velociprey.bbmodel`, `genprey.bbmodel`, `ioprey.bbmodel`, `giaprey.bbmodel` | 174/177/181/175 | 8/8/8/8 | [Turnaround / Showcase](small_monsters/bird_wyverns/velociprey_pack/renders/quartet_v39_T2_showcase.png) |
| **[Jaggi / Jaggia / Baggi / Wroggi](small_monsters/bird_wyverns/jaggi_pack/)** | v39.3 Certified | `jaggi.bbmodel`, `jaggia.bbmodel`, `baggi.bbmodel`, `wroggi.bbmodel` | 143/136/137/135 | 8/8/8/8 | [Turnaround / Showcase](small_monsters/bird_wyverns/jaggi_pack/renders/quartet_A2_peak_showcase.png) |
| **[Izuchi](small_monsters/bird_wyverns/izuchi/)** | v39.3 Certified | `izuchi.bbmodel` | 147 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/izuchi/renders/duo_t2_showcase.png) |
| **[Maccao](small_monsters/bird_wyverns/maccao/)** | v39.4 Certified | `maccao.bbmodel` | 156 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/maccao/renders/maccao_t2_8panel.png) |
| **[Boggi](small_monsters/bird_wyverns/boggi/)** | v39.4 Certified | `boggi.bbmodel` | 174 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/boggi/renders/boggi_t2_8panel.png) |
| **[Talioth](small_monsters/bird_wyverns/talioth/)** | v39.3 Certified | `talioth.bbmodel` | 151 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/talioth/renders/talioth_t2_8panel.png) |
| **[Gargwa](small_monsters/bird_wyverns/gargwa/)** | v39.3 Certified | `gargwa.bbmodel` | 151 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/gargwa/renders/gargwa_T2_8panel.png) |
| **[Seikret & Guardian Seikret](small_monsters/bird_wyverns/seikret/)** | v39.3 Certified | `seikret.bbmodel`, `guardian_seikret.bbmodel` | 171/179 | 8/8 | [Turnaround / Showcase](small_monsters/bird_wyverns/seikret/renders/variants_T2_showcase.png) |
| **[Porkeplume](small_monsters/bird_wyverns/porkeplume/)** | v39.3 Certified | `porkeplume.bbmodel` | 157 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/porkeplume/renders/t2_starburst_showcase.png) |

### Herbivores (`small_monsters/herbivores/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Aptonoth & Apceros](small_monsters/herbivores/aptonoth_apceros/)** | v39.3 Certified | `aptonoth.bbmodel`, `apceros.bbmodel` | 146/168 | 8/8 | [Turnaround / Showcase](small_monsters/herbivores/aptonoth_apceros/renders/duo_t2_showcase.png) |
| **[Larinoth](small_monsters/herbivores/larinoth/)** | v39.4 Certified | `larinoth.bbmodel` | 163 | 8 | [Turnaround / Showcase](small_monsters/herbivores/larinoth/renders/t2_8panel.png) |
| **[Moofah](small_monsters/herbivores/moofah/)** | v39.3 Certified | `moofah.bbmodel` | 142 | 8 | [Turnaround / Showcase](small_monsters/herbivores/moofah/renders/moofah_T2_8panel.png) |
| **[Mosswine](small_monsters/herbivores/mosswine/)** | v39.4 Certified | `mosswine.bbmodel` | 146 | 8 | [Turnaround / Showcase](small_monsters/herbivores/mosswine/renders/mosswine_t2_8panel.png) |
| **[Gowngoat](small_monsters/herbivores/gowngoat/)** | v39.4 Certified | `gowngoat.bbmodel` | 149 | 8 | [Turnaround / Showcase](small_monsters/herbivores/gowngoat/renders/gowngoat_t2_8panel.png) |
| **[Dalthydon](small_monsters/herbivores/dalthydon/)** | v39.4 Certified | `dalthydon.bbmodel` | 147 | 8 | [Turnaround / Showcase](small_monsters/herbivores/dalthydon/renders/dalthydon_t2_8panel.png) |
| **[Alpha Rafma](small_monsters/herbivores/alpha_rafma/)** | v39.3 Certified | `alpha_rafma.bbmodel` | 138 | 8 | [Turnaround / Showcase](small_monsters/herbivores/alpha_rafma/renders/rafma_T2_8panel.png) |
| **[Slagtoth (Green & Brown)](small_monsters/herbivores/slagtoth/)** | v39.3 Certified | `slagtoth_green.bbmodel`, `slagtoth_brown.bbmodel` | 151/151 | 8/8 | [Turnaround / Showcase](small_monsters/herbivores/slagtoth/renders/variants_T2_showcase.png) |
| **[Popo](small_monsters/herbivores/popo/)** | v39.4 Certified | `popo.bbmodel` | 121 | 6 | [Turnaround / Showcase](small_monsters/herbivores/popo/renders/popo_t2_turnaround.png) |
| **[Kelbi](small_monsters/herbivores/kelbi/)** | v39.4 Certified | `kelbi.bbmodel` | 57 | 6 | [Turnaround / Showcase](small_monsters/herbivores/kelbi/renders/kelbi_t2_turnaround.png) |
| **[Anteka](small_monsters/herbivores/anteka/)** | v39.4 Certified | `anteka.bbmodel` | 117 | 6 | [Turnaround / Showcase](small_monsters/herbivores/anteka/renders/anteka_t2_8panel.png) |
| **[Rhenoplos](small_monsters/herbivores/rhenoplos/)** | v39.4 Certified | `rhenoplos.bbmodel` | 118 | 6 | [Turnaround / Showcase](small_monsters/herbivores/rhenoplos/renders/rhenoplos_T2_8panel.png) |
| **[Kestodon (Male & Female)](small_monsters/herbivores/kestodon/)** | v39.4 Certified | `kestodon_male.bbmodel`, `kestodon_female.bbmodel` | 125/119 | 6/6 | [Turnaround / Showcase](small_monsters/herbivores/kestodon/renders/kestodon_dual_t2_showcase.png) |
| **[Gastodon](small_monsters/herbivores/gastodon/)** | v39.4 Certified | `gastodon.bbmodel` | 108 | 6 | [Turnaround / Showcase](small_monsters/herbivores/gastodon/renders/gastodon_t2_8panel.png) |
| **[Ceratonoth (Male & Female)](small_monsters/herbivores/ceratonoth/)** | v39.4 Certified | `ceratonoth_male.bbmodel`, `ceratonoth_female.bbmodel` | 98/85 | 6/6 | [Turnaround / Showcase](small_monsters/herbivores/ceratonoth/renders/ceratonoth_dual_t2_showcase.png) |

### Wingdrakes (`small_monsters/wingdrakes/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Remobra](small_monsters/wingdrakes/remobra/)** | v39.3 Wing-Fixed | `remobra.bbmodel` | 169 | 8 | [Turnaround / Showcase](small_monsters/wingdrakes/remobra/renders/remobra_T2_8panel.png) |
| **[Mernos & Barnos](small_monsters/wingdrakes/mernos_barnos/)** | v39.3 Wing-Fixed | `mernos.bbmodel`, `barnos.bbmodel` | 161/174 | 8/8 | [Turnaround / Showcase](small_monsters/wingdrakes/mernos_barnos/renders/variants_A2_focal_motion_proof.png) |
| **[Noios & Raphinos](small_monsters/wingdrakes/noios_raphinos/)** | v39.3 Wing-Fixed | `noios.bbmodel`, `raphinos.bbmodel` | 169/162 | 8/8 | [Turnaround / Showcase](small_monsters/wingdrakes/noios_raphinos/renders/variants_A2_focal_motion_proof.png) |
| **[Cortos](small_monsters/wingdrakes/cortos/)** | v39.3 Wing-Fixed | `cortos.bbmodel` | 173 | 8 | [Turnaround / Showcase](small_monsters/wingdrakes/cortos/renders/cortos_T2_8panel.png) |
| **[Harpios & Baunos](small_monsters/wingdrakes/harpios_baunos/)** | v39.3 Wing-Fixed | `harpios.bbmodel`, `baunos.bbmodel` | 173/169 | 8/8 | [Turnaround / Showcase](small_monsters/wingdrakes/harpios_baunos/renders/variants_A2_focal_motion_proof.png) |

### Fanged Wyverns (`small_monsters/fanged_wyverns/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Jagras & Girros](small_monsters/fanged_wyverns/jagras_girros/)** | v39.3 Certified | `jagras.bbmodel`, `girros.bbmodel` | 163/165 | 8/8 | [Turnaround / Showcase](small_monsters/fanged_wyverns/jagras_girros/renders/variants_A2_action_showcase.png) |
| **[Shamos](small_monsters/fanged_wyverns/shamos/)** | v39.3 Certified | `shamos.bbmodel` | 153 | 8 | [Turnaround / Showcase](small_monsters/fanged_wyverns/shamos/renders/variants_T2_showcase.png) |
| **[Wulg](small_monsters/fanged_wyverns/wulg/)** | v39.3 Certified | `wulg.bbmodel` | 193 | 8 | [Turnaround / Showcase](small_monsters/fanged_wyverns/wulg/renders/variants_T2_showcase.png) |

### Fanged Beasts (`small_monsters/fanged_beasts/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Blango](small_monsters/fanged_beasts/blango/)** | v39.3 Certified | `blango.bbmodel` | 156 | 8 | [Turnaround / Showcase](small_monsters/fanged_beasts/blango/renders/blango_T2_8panel.png) |
| **[Conga](small_monsters/fanged_beasts/conga/)** | v39.3 Certified | `conga.bbmodel` | 158 | 8 | [Turnaround / Showcase](small_monsters/fanged_beasts/conga/renders/conga_T2_8panel.png) |
| **[Bombadgy](small_monsters/fanged_beasts/bombadgy/)** | v39.3 Certified | `bombadgy.bbmodel` | 187 | 8 | [Turnaround / Showcase](small_monsters/fanged_beasts/bombadgy/renders/bombadgy_T2_8panel.png) |
| **[Bullfango](small_monsters/fanged_beasts/bullfango/)** | v39.4 Certified | `bullfango.bbmodel` | 84 | 6 | [Turnaround / Showcase](small_monsters/fanged_beasts/bullfango/renders/bullfango_t2_8panel.png) |

### Leviathans And Amphibians (`small_monsters/leviathans_and_amphibians/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Kranodath](small_monsters/leviathans_and_amphibians/kranodath/)** | v39.3 Certified | `kranodath.bbmodel` | 170 | 9 | [Turnaround / Showcase](small_monsters/leviathans_and_amphibians/kranodath/renders/kranodath_T2_8panel.png) |
| **[Gelidron](small_monsters/leviathans_and_amphibians/gelidron/)** | v39.3 Certified | `gelidron.bbmodel` | 152 | 8 | [Turnaround / Showcase](small_monsters/leviathans_and_amphibians/gelidron/renders/gelidron_T2_8panel.png) |
| **[Ludroth & Uroktor](small_monsters/leviathans_and_amphibians/ludroth_uroktor/)** | v39.3 Certified | `ludroth.bbmodel`, `uroktor.bbmodel` | 184/170 | 8/8 | [Turnaround / Showcase](small_monsters/leviathans_and_amphibians/ludroth_uroktor/renders/variants_T2_showcase.png) |
| **[Zamite](small_monsters/leviathans_and_amphibians/zamite/)** | v39.3 Certified | `zamite.bbmodel` | 180 | 8 | [Turnaround / Showcase](small_monsters/leviathans_and_amphibians/zamite/renders/zamite_A2_rest_8panel.png) |
| **[Gajios](small_monsters/leviathans_and_amphibians/gajios/)** | v39.3 Certified | `gajios.bbmodel` | 227 | 8 | [Turnaround / Showcase](small_monsters/leviathans_and_amphibians/gajios/renders/gajios_T2_turnaround.png) |

### Piscine Wyverns (`small_monsters/piscine_wyverns/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Delex](small_monsters/piscine_wyverns/delex/)** | v39.3 Certified | `delex.bbmodel` | 143 | 8 | [Turnaround / Showcase](small_monsters/piscine_wyverns/delex/renders/delex_T2_8panel.png) |
| **[Cephalos](small_monsters/piscine_wyverns/cephalos/)** | v39.3 Certified | `cephalos.bbmodel` | 182 | 8 | [Turnaround / Showcase](small_monsters/piscine_wyverns/cephalos/renders/cephalos_T2_8panel.png) |
| **[Gajau](small_monsters/piscine_wyverns/gajau/)** | v39.3 Certified | `gajau.bbmodel` | 144 | 8 | [Turnaround / Showcase](small_monsters/piscine_wyverns/gajau/renders/gajau_t2_8panel.png) |
| **[Piragill](small_monsters/piscine_wyverns/piragill/)** | v39.3 Certified | `piragill.bbmodel` | 204 | 8 | [Turnaround / Showcase](small_monsters/piscine_wyverns/piragill/renders/piragill_t2_8panel.png) |

### Carapaceons (`small_monsters/carapaceons/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Hermitaur & Ceanataur](small_monsters/carapaceons/hermitaur_ceanataur/)** | v39.3 Certified | `hermitaur.bbmodel`, `ceanataur.bbmodel` | 149/161 | 8/8 | [Turnaround / Showcase](small_monsters/carapaceons/hermitaur_ceanataur/renders/variants_T2_showcase.png) |

### Neopterons (`small_monsters/neopterons/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Vespoid & Bnahabra](small_monsters/neopterons/vespoid_bnahabra/)** | v39.3 Certified | `vespoid.bbmodel`, `bnahabra.bbmodel` | 114/108 | 8/8 | [Turnaround / Showcase](small_monsters/neopterons/vespoid_bnahabra/renders/variants_T2_showcase.png) |
| **[Hornetaur](small_monsters/neopterons/hornetaur/)** | v39.3 Certified | `hornetaur.bbmodel` | 146 | 8 | [Turnaround / Showcase](small_monsters/neopterons/hornetaur/renders/hornetaur_t2_turnaround.png) |
| **[Altaroth (5 Biome Morphs)](small_monsters/neopterons/altaroth/)** | v39.3 Certified | `altaroth_gold.bbmodel`, `altaroth_blue.bbmodel`, `altaroth_green.bbmodel`, `altaroth_red.bbmodel`, `altaroth_white.bbmodel` | 132/132/132/132/132 | 8/8/8/8/8 | [Turnaround / Showcase](small_monsters/neopterons/altaroth/renders/altaroth_T2_morphs_showcase.png) |
| **[Konchu (4 Biome Morphs)](small_monsters/neopterons/konchu/)** | v39.3 Certified | `konchu_yellow.bbmodel`, `konchu_blue.bbmodel`, `konchu_green.bbmodel`, `konchu_red.bbmodel` | 128/128/128/128 | 8/8/8/8 | [Turnaround / Showcase](small_monsters/neopterons/konchu/renders/konchu_T2_morphs_showcase.png) |
| **[Bulaqchi & Comaqchi](small_monsters/neopterons/bulaqchi_comaqchi/)** | v39.3 Certified | `bulaqchi.bbmodel`, `comaqchi.bbmodel` | 131/108 | 8/8 | [Turnaround / Showcase](small_monsters/neopterons/bulaqchi_comaqchi/renders/pair_A2_species_peak_showcase.png) |
| **[Great Thunderbug](small_monsters/neopterons/great_thunderbug/)** | v39.4 Certified | `great_thunderbug.bbmodel` | 101 | 8 | [Turnaround / Showcase](small_monsters/neopterons/great_thunderbug/renders/great_thunderbug_t2_8panel.png) |

### Temnocerans (`small_monsters/temnocerans/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Rachnoid & Pyrantula](small_monsters/temnocerans/rachnoid_pyrantula/)** | v39.3 Certified | `rachnoid.bbmodel`, `pyrantula.bbmodel` | 148/177 | 8/8 | [Turnaround / Showcase](small_monsters/temnocerans/rachnoid_pyrantula/renders/variants_A2_rest_showcase.png) |
| **[Nerscylla Hatchling](small_monsters/temnocerans/nerscylla_hatchling/)** | v39.3 Certified | `nerscylla_hatchling.bbmodel` | 142 | 8 | [Turnaround / Showcase](small_monsters/temnocerans/nerscylla_hatchling/renders/nerscylla_T2_8panel.png) |

### Lynians (`small_monsters/lynians/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Felyne & Melynx](small_monsters/lynians/felyne_melynx/)** | v39.3 Certified | `felyne.bbmodel`, `melynx.bbmodel` | 103/127 | 8/8 | [Turnaround / Showcase](small_monsters/lynians/felyne_melynx/renders/variants_T2_showcase.png) |
| **[Gajalaka & Boaboa](small_monsters/lynians/gajalaka_boaboa/)** | v39.3 Certified | `gajalaka.bbmodel`, `boaboa.bbmodel` | 124/99 | 8/8 | [Turnaround / Showcase](small_monsters/lynians/gajalaka_boaboa/renders/gajalaka_boaboa_T2B_showcase.png) |
| **[Grimalkyne (4 New World Tribes)](small_monsters/lynians/grimalkyne/)** | v39.4 Certified | `grimalkyne_bugtrapper.bbmodel`, `grimalkyne_protector.bbmodel`, `grimalkyne_trouper.bbmodel`, `grimalkyne_plunderer.bbmodel` | 142/142/142/142 | 8/8/8/8 | [Turnaround / Showcase](small_monsters/lynians/grimalkyne/renders/variants_T2_heads.png) |
| **[Wild Shakalaka](small_monsters/lynians/shakalaka/)** | v39.3 Certified | `shakalaka.bbmodel` | 112 | 8 | [Turnaround / Showcase](small_monsters/lynians/shakalaka/renders/shakalaka_A2_focal_showcase.png) |
| **[Wudwud](small_monsters/lynians/wudwud/)** | v39.3 Certified | `wudwud.bbmodel` | 153 | 8 | [Turnaround / Showcase](small_monsters/lynians/wudwud/renders/wudwud_a2_turnaround.png) |

---

## Endemic Life

Organized by game track (`129` creature families, `203` exported species, rare color variants & village companions, `6+` clips each).

### Monster Hunter: World & Iceborne (`endemic_life/mhw_iceborne/`) — `33` Families / `53` Models

<details>
<summary>Expand full mhw_iceborne table (33 families, 53 models)</summary>

| Creature Family | Exported `.bbmodel` Files | Elements | Clips | Preview |
|---|---|---:|---:|---|
| [Andangler](endemic_life/mhw_iceborne/andangler/) | `andangler.bbmodel` | 52 | 6 | [Render](endemic_life/mhw_iceborne/andangler/renders/T2_8panel.png) |
| [Augurfly](endemic_life/mhw_iceborne/augurfly/) | `augurfly.bbmodel` | 67 | 6 | [Render](endemic_life/mhw_iceborne/augurfly/renders/T2_8panel.png) |
| [Blissbill (2 Variants)](endemic_life/mhw_iceborne/blissbill/) | `blissbill.bbmodel`, `stonebill.bbmodel` | 62 | 6 | [Render](endemic_life/mhw_iceborne/blissbill/renders/variants_T2_showcase.png) |
| [Blue Diva](endemic_life/mhw_iceborne/blue_diva/) | `blue_diva.bbmodel` | 69 | 6 | [Render](endemic_life/mhw_iceborne/blue_diva/renders/T2_8panel.png) |
| [Bristly Crake](endemic_life/mhw_iceborne/bristly_crake/) | `bristly_crake.bbmodel` | 61 | 6 | [Render](endemic_life/mhw_iceborne/bristly_crake/renders/T2_8panel.png) |
| [Carrier Ant](endemic_life/mhw_iceborne/carrier_ant/) | `carrier_ant.bbmodel` | 67 | 6 | [Render](endemic_life/mhw_iceborne/carrier_ant/renders/T2_8panel.png) |
| [Climbing Joyperch](endemic_life/mhw_iceborne/climbing_joyperch/) | `climbing_joyperch.bbmodel` | 48 | 6 | [Render](endemic_life/mhw_iceborne/climbing_joyperch/renders/climbing_joyperch_T2_8panel.png) |
| [Cobalt Flutterfly (2 Variants)](endemic_life/mhw_iceborne/cobalt_flutterfly/) | `cobalt_flutterfly.bbmodel`, `phantom_flutterfly.bbmodel` | 56 | 6 | [Render](endemic_life/mhw_iceborne/cobalt_flutterfly/renders/variants_T2_showcase.png) |
| [Copper Calappa (2 Variants)](endemic_life/mhw_iceborne/copper_calappa/) | `copper_calappa.bbmodel`, `gold_calappa.bbmodel` | 70 | 6 | [Render](endemic_life/mhw_iceborne/copper_calappa/renders/variants_T2_showcase.png) |
| [Crowned Prawn](endemic_life/mhw_iceborne/crowned_prawn/) | `crowned_prawn.bbmodel` | 60 | 6 | [Render](endemic_life/mhw_iceborne/crowned_prawn/renders/A2_static_8panel.png) |
| [Duffel Penguin](endemic_life/mhw_iceborne/duffel_penguin/) | `duffel_penguin.bbmodel` | 78 | 6 | [Render](endemic_life/mhw_iceborne/duffel_penguin/renders/T2_8panel.png) |
| [Elegant Coralbird (2 Variants)](endemic_life/mhw_iceborne/elegant_coralbird/) | `dapper_coralbird.bbmodel`, `elegant_coralbird.bbmodel` | 66 | 6 | [Render](endemic_life/mhw_iceborne/elegant_coralbird/renders/variants_T2_showcase.png) |
| [Flying Meduso](endemic_life/mhw_iceborne/flying_meduso/) | `flying_meduso.bbmodel` | 62 | 6 | [Render](endemic_life/mhw_iceborne/flying_meduso/renders/T2_8panel.png) |
| [Forest Gekko (4 Variants)](endemic_life/mhw_iceborne/forest_gekko/) | `arrowhead_gekko.bbmodel`, `forest_gekko.bbmodel`, `moonlight_gekko.bbmodel`, `wildspire_gekko.bbmodel` | 74 | 6 | [Render](endemic_life/mhw_iceborne/forest_gekko/renders/variants_T2_showcase.png) |
| [Grandfather Mantagrell](endemic_life/mhw_iceborne/grandfather_mantagrell/) | `grandfather_mantagrell.bbmodel` | 110 | 6 | [Render](endemic_life/mhw_iceborne/grandfather_mantagrell/renders/T2_8panel.png) |
| [Hopguppy](endemic_life/mhw_iceborne/hopguppy/) | `hopguppy.bbmodel` | 32 | 6 | [Render](endemic_life/mhw_iceborne/hopguppy/renders/hopguppy_t2_8panel.png) |
| [Iron Helmcrab (4 Variants)](endemic_life/mhw_iceborne/iron_helmcrab/) | `emerald_helmcrab.bbmodel`, `gold_helmcrab.bbmodel`, `iron_helmcrab.bbmodel`, `soldier_helmcrab.bbmodel` | 67 | 6 | [Render](endemic_life/mhw_iceborne/iron_helmcrab/renders/variants_T2_showcase.png) |
| [King Marlin](endemic_life/mhw_iceborne/king_marlin/) | `king_marlin.bbmodel` | 60 | 6 | [Render](endemic_life/mhw_iceborne/king_marlin/renders/king_marlin_t2_turnaround.png) |
| [Moly (7 Variants)](endemic_life/mhw_iceborne/moly/) | `fluffy_moly.bbmodel`, `frosty_moly.bbmodel`, `moly.bbmodel`, `mossy_moly.bbmodel`, `rocky_moly.bbmodel`, `rowdy_moly.bbmodel`, `spiny_moly.bbmodel` | 71 | 6 | [Render](endemic_life/mhw_iceborne/moly/renders/variants_T2_showcase.png) |
| [Moofy](endemic_life/mhw_iceborne/moofy/) | `moofy.bbmodel` | 57 | 6 | [Render](endemic_life/mhw_iceborne/moofy/renders/T2_8panel.png) |
| [Moon Slug](endemic_life/mhw_iceborne/moon_slug/) | `moon_slug.bbmodel` | 63 | 6 | [Render](endemic_life/mhw_iceborne/moon_slug/renders/T2_8panel.png) |
| [Pearlspring Macaque (2 Variants)](endemic_life/mhw_iceborne/pearlspring_macaque/) | `goldspring_macaque.bbmodel`, `pearlspring_macaque.bbmodel` | 109 | 6 | [Render](endemic_life/mhw_iceborne/pearlspring_macaque/renders/variants_T2_showcase.png) |
| [Poogie](endemic_life/mhw_iceborne/poogie/) | `poogie.bbmodel` | 46 | 6 | [Render](endemic_life/mhw_iceborne/poogie/renders/poogie_t2_turnaround.png) |
| [Revolture](endemic_life/mhw_iceborne/revolture/) | `revolture.bbmodel` | 104 | 6 | [Render](endemic_life/mhw_iceborne/revolture/renders/T2_8panel.png) |
| [Scavantula](endemic_life/mhw_iceborne/scavantula/) | `scavantula.bbmodel` | 69 | 6 | [Render](endemic_life/mhw_iceborne/scavantula/renders/T2_8panel.png) |
| [Sealords Crestfish](endemic_life/mhw_iceborne/sealords_crestfish/) | `sealords_crestfish.bbmodel` | 96 | 6 | [Render](endemic_life/mhw_iceborne/sealords_crestfish/renders/T2_8panel.png) |
| [Shepherd Hare (2 Variants)](endemic_life/mhw_iceborne/shepherd_hare/) | `pilot_hare.bbmodel`, `shepherd_hare.bbmodel` | 71 | 6 | [Render](endemic_life/mhw_iceborne/shepherd_hare/renders/variants_T2_showcase.png) |
| [Shiny Gold Helmcrab](endemic_life/mhw_iceborne/shiny_gold_helmcrab/) | `shiny_gold_helmcrab.bbmodel` | 52 | 6 | [Render](endemic_life/mhw_iceborne/shiny_gold_helmcrab/renders/shiny_gold_helmcrab_t2_turnaround.png) |
| [Sporepuff](endemic_life/mhw_iceborne/sporepuff/) | `sporepuff.bbmodel` | 42 | 6 | [Render](endemic_life/mhw_iceborne/sporepuff/renders/sporepuff_t2_turnaround.png) |
| [Tsuchinoko](endemic_life/mhw_iceborne/tsuchinoko/) | `tsuchinoko.bbmodel` | 56 | 6 | [Render](endemic_life/mhw_iceborne/tsuchinoko/renders/T2_8panel.png) |
| [Wiggler (2 Variants)](endemic_life/mhw_iceborne/wiggler/) | `wiggler_queen.bbmodel`, `wiggler.bbmodel` | 64 | 6 | [Render](endemic_life/mhw_iceborne/wiggler/renders/variants_T2_showcase.png) |
| [Woodland Pteryx (2 Variants)](endemic_life/mhw_iceborne/woodland_pteryx/) | `forest_pteryx.bbmodel`, `woodland_pteryx.bbmodel` | 79 | 6 | [Render](endemic_life/mhw_iceborne/woodland_pteryx/renders/variants_T2_showcase.png) |
| [Wintermoon Nettle](endemic_life/mhw_iceborne/wintermoon_nettle/) | `wintermoon_nettle.bbmodel` | 120 | 6 | [Render](endemic_life/mhw_iceborne/wintermoon_nettle/renders/wintermoon_nettle_T2_8panel.png) |

</details>

### Monster Hunter Rise & Sunbreak (`endemic_life/mhr_sunbreak/`) — `36` Families / `58` Models

<details>
<summary>Expand full mhr_sunbreak table (36 families, 58 models)</summary>

| Creature Family | Exported `.bbmodel` Files | Elements | Clips | Preview |
|---|---|---:|---:|---|
| [Antidobra](endemic_life/mhr_sunbreak/antidobra/) | `antidobra.bbmodel` | 65 | 6 | [Render](endemic_life/mhr_sunbreak/antidobra/renders/T2_8panel.png) |
| [Aurortle](endemic_life/mhr_sunbreak/aurortle/) | `aurortle.bbmodel` | 69 | 6 | [Render](endemic_life/mhr_sunbreak/aurortle/renders/aurortle_t2_turnaround.png) |
| [Brewhare](endemic_life/mhr_sunbreak/brewhare/) | `brewhare.bbmodel` | 53 | 6 | [Render](endemic_life/mhr_sunbreak/brewhare/renders/T2_8panel.png) |
| [Clothfly (2 Variants)](endemic_life/mhr_sunbreak/clothfly/) | `butterflame.bbmodel`, `clothfly.bbmodel` | 58 | 6 | [Render](endemic_life/mhr_sunbreak/clothfly/renders/butterflame_T2_8panel.png) |
| [Cohoot](endemic_life/mhr_sunbreak/cohoot/) | `cohoot.bbmodel` | 83 | 6 | [Render](endemic_life/mhr_sunbreak/cohoot/renders/cohoot_t2_8panel.png) |
| [Cutterfly](endemic_life/mhr_sunbreak/cutterfly/) | `cutterfly.bbmodel` | 69 | 6 | [Render](endemic_life/mhr_sunbreak/cutterfly/renders/cutterfly_t2_turnaround.png) |
| [Echobat](endemic_life/mhr_sunbreak/echobat/) | `echobat.bbmodel` | 58 | 6 | [Render](endemic_life/mhr_sunbreak/echobat/renders/T2_8panel.png) |
| [Elemental Blight Beetle (4 Variants)](endemic_life/mhr_sunbreak/elemental_blight_beetle/) | `firebeetle.bbmodel`, `mudbeetle.bbmodel`, `snowbeetle.bbmodel`, `thunderbeetle.bbmodel` | 73 | 6 | [Render](endemic_life/mhr_sunbreak/elemental_blight_beetle/renders/firebeetle_T2_8panel.png) |
| [Escuregot](endemic_life/mhr_sunbreak/escuregot/) | `escuregot.bbmodel` | 66 | 6 | [Render](endemic_life/mhr_sunbreak/escuregot/renders/T2_8panel.png) |
| [Felicicrow (2 Variants)](endemic_life/mhr_sunbreak/felicicrow/) | `felicicrow.bbmodel`, `fortune_owl.bbmodel` | 68 | 6 | [Render](endemic_life/mhr_sunbreak/felicicrow/renders/variants_T2_showcase.png) |
| [Gargolda](endemic_life/mhr_sunbreak/gargolda/) | `gargolda.bbmodel` | 99 | 6 | [Render](endemic_life/mhr_sunbreak/gargolda/renders/T2_8panel.png) |
| [Giganha](endemic_life/mhr_sunbreak/giganha/) | `giganha.bbmodel` | 43 | 6 | [Render](endemic_life/mhr_sunbreak/giganha/renders/giganha_t2_8panel.png) |
| [Golden Spiribug](endemic_life/mhr_sunbreak/golden_spiribug/) | `golden_spiribug.bbmodel` | 66 | 6 | [Render](endemic_life/mhr_sunbreak/golden_spiribug/renders/t2_8panel.png) |
| [Great Wirebug](endemic_life/mhr_sunbreak/great_wirebug/) | `great_wirebug.bbmodel` | 86 | 6 | [Render](endemic_life/mhr_sunbreak/great_wirebug/renders/t2_8panel.png) |
| [Gustcrab](endemic_life/mhr_sunbreak/gustcrab/) | `gustcrab.bbmodel` | 76 | 6 | [Render](endemic_life/mhr_sunbreak/gustcrab/renders/gustcrab_t2_8panel.png) |
| [Lampsquid (5 Variants)](endemic_life/mhr_sunbreak/lampsquid/) | `golden_lampsquid.bbmodel`, `green_lampsquid.bbmodel`, `lampsquid.bbmodel`, `spearsquid.bbmodel`, `yellow_lampsquid.bbmodel` | 57 | 6 | [Render](endemic_life/mhr_sunbreak/lampsquid/renders/golden_lampsquid_T2_8panel.png) |
| [Lanternbug](endemic_life/mhr_sunbreak/lanternbug/) | `lanternbug.bbmodel` | 77 | 6 | [Render](endemic_life/mhr_sunbreak/lanternbug/renders/t2_8panel.png) |
| [Monksnail](endemic_life/mhr_sunbreak/monksnail/) | `monksnail.bbmodel` | 119 | 6 | [Render](endemic_life/mhr_sunbreak/monksnail/renders/T2_8panel.png) |
| [Palamute](endemic_life/mhr_sunbreak/palamute/) | `palamute.bbmodel` | 102 | 6 | [Render](endemic_life/mhr_sunbreak/palamute/renders/palamute_t2_turnaround.png) |
| [Peepersects](endemic_life/mhr_sunbreak/peepersects/) | `peepersects.bbmodel` | 57 | 6 | [Render](endemic_life/mhr_sunbreak/peepersects/renders/t2_8panel.png) |
| [Pincercrab](endemic_life/mhr_sunbreak/pincercrab/) | `pincercrab.bbmodel` | 56 | 6 | [Render](endemic_life/mhr_sunbreak/pincercrab/renders/pincercrab_T2_8panel.png) |
| [Poisontoad (3 Variants)](endemic_life/mhr_sunbreak/poisontoad/) | `blastoad.bbmodel`, `poisontoad.bbmodel`, `thorny_toad.bbmodel` | 56 | 6 | [Render](endemic_life/mhr_sunbreak/poisontoad/renders/variants_T2_showcase.png) |
| [Quetzalcobra](endemic_life/mhr_sunbreak/quetzalcobra/) | `quetzalcobra.bbmodel` | 96 | 6 | [Render](endemic_life/mhr_sunbreak/quetzalcobra/renders/T2_8panel.png) |
| [Regalfin](endemic_life/mhr_sunbreak/regalfin/) | `regalfin.bbmodel` | 85 | 6 | [Render](endemic_life/mhr_sunbreak/regalfin/renders/T2_8panel.png) |
| [Regitrice (2 Variants)](endemic_life/mhr_sunbreak/regitrice/) | `hellbill.bbmodel`, `regitrice.bbmodel` | 98 | 6 | [Render](endemic_life/mhr_sunbreak/regitrice/renders/variants_T2_showcase.png) |
| [Rock Lizard (3 Variants)](endemic_life/mhr_sunbreak/rock_lizard/) | `boulder_lizard.bbmodel`, `rock_lizard.bbmodel`, `scale_lizard.bbmodel` | 76 | 6 | [Render](endemic_life/mhr_sunbreak/rock_lizard/renders/boulder_lizard_T2_8panel.png) |
| [Slicercrab](endemic_life/mhr_sunbreak/slicercrab/) | `slicercrab.bbmodel` | 77 | 6 | [Render](endemic_life/mhr_sunbreak/slicercrab/renders/T2_8panel.png) |
| [Snow Faced Fox](endemic_life/mhr_sunbreak/snow_faced_fox/) | `snow_faced_fox.bbmodel` | 115 | 6 | [Render](endemic_life/mhr_sunbreak/snow_faced_fox/renders/T2_8panel.png) |
| [Spiribird (5 Variants)](endemic_life/mhr_sunbreak/spiribird/) | `orange_spiribird.bbmodel`, `prism_spiribird.bbmodel`, `red_spiribird.bbmodel`, `spiribird.bbmodel`, `yellow_spiribird.bbmodel` | 50 | 6 | [Render](endemic_life/mhr_sunbreak/spiribird/renders/variants_T2_showcase.png) |
| [Starburst Bug (2 Variants)](endemic_life/mhr_sunbreak/starburst_bug/) | `gilded_spiribug.bbmodel`, `starburst_bug.bbmodel` | 61 | 6 | [Render](endemic_life/mhr_sunbreak/starburst_bug/renders/gilded_spiribug_T2_8panel.png) |
| [Stinkmink](endemic_life/mhr_sunbreak/stinkmink/) | `stinkmink.bbmodel` | 72 | 6 | [Render](endemic_life/mhr_sunbreak/stinkmink/renders/T2_8panel.png) |
| [Trapbug](endemic_life/mhr_sunbreak/trapbug/) | `trapbug.bbmodel` | 62 | 6 | [Render](endemic_life/mhr_sunbreak/trapbug/renders/T2_8panel.png) |
| [Tricktoad](endemic_life/mhr_sunbreak/tricktoad/) | `tricktoad.bbmodel` | 58 | 6 | [Render](endemic_life/mhr_sunbreak/tricktoad/renders/t2_8panel.png) |
| [Wailnard](endemic_life/mhr_sunbreak/wailnard/) | `wailnard.bbmodel` | 62 | 6 | [Render](endemic_life/mhr_sunbreak/wailnard/renders/T2_8panel.png) |
| [Wirebug (3 Variants)](endemic_life/mhr_sunbreak/wirebug/) | `gold_wirebug.bbmodel`, `ruby_wirebug.bbmodel`, `wirebug.bbmodel` | 54 | 6 | [Render](endemic_life/mhr_sunbreak/wirebug/renders/variants_T2_showcase.png) |
| [Puppet Spider (2 Variants)](endemic_life/mhr_sunbreak/puppet_spider/) | `marionette_spider.bbmodel`, `puppet_spider.bbmodel` | 102 | 6 | [Render](endemic_life/mhr_sunbreak/puppet_spider/renders/variants_T2_showcase.png) |

</details>

### Monster Hunter Wilds & Ascendance (`endemic_life/mh_wilds_ascendance/`) — `60` Families / `92` Models

<details>
<summary>Expand full mh_wilds_ascendance table (60 families, 92 models)</summary>

| Creature Family | Exported `.bbmodel` Files | Elements | Clips | Preview |
|---|---|---:|---:|---|
| [Bitterbug](endemic_life/mh_wilds_ascendance/bitterbug/) | `bitterbug.bbmodel` | 77 | 6 | [Render](endemic_life/mh_wilds_ascendance/bitterbug/renders/bitterbug_T2_8panel.png) |
| [Blind Perch](endemic_life/mh_wilds_ascendance/blind_perch/) | `blind_perch.bbmodel` | 55 | 6 | [Render](endemic_life/mh_wilds_ascendance/blind_perch/renders/blind_perch_T2_8panel.png) |
| [Blink Angler](endemic_life/mh_wilds_ascendance/blink_angler/) | `blink_angler.bbmodel` | 32 | 6 | [Render](endemic_life/mh_wilds_ascendance/blink_angler/renders/blink_angler_T2_8panel.png) |
| [Bowfin (2 Variants)](endemic_life/mh_wilds_ascendance/bowfin/) | `gravid_bowfin.bbmodel`, `virid_bowfin.bbmodel` | 23 | 6 | [Render](endemic_life/mh_wilds_ascendance/bowfin/renders/variants_T2_duo.png) |
| [Burst Arowana](endemic_life/mh_wilds_ascendance/burst_arowana/) | `burst_arowana.bbmodel` | 46 | 6 | [Render](endemic_life/mh_wilds_ascendance/burst_arowana/renders/burst_arowana_t2_turnaround.png) |
| [Curlmot](endemic_life/mh_wilds_ascendance/curlmot/) | `curlmot.bbmodel` | 46 | 6 | [Render](endemic_life/mh_wilds_ascendance/curlmot/renders/curlmot_T2_8panel.png) |
| [Dapperwing (2 Variants)](endemic_life/mh_wilds_ascendance/dapperwing/) | `dapperwing.bbmodel`, `dazzlewing.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/dapperwing/renders/dapperwing_T2_8panel.png) |
| [Dark Hornet](endemic_life/mh_wilds_ascendance/dark_hornet/) | `dark_hornet.bbmodel` | 65 | 6 | [Render](endemic_life/mh_wilds_ascendance/dark_hornet/renders/dark_hornet_t2_turnaround.png) |
| [Downy Crake](endemic_life/mh_wilds_ascendance/downy_crake/) | `downy_crake.bbmodel` | 68 | 6 | [Render](endemic_life/mh_wilds_ascendance/downy_crake/renders/downy_crake_T2_8panel.png) |
| [Dung Beetle (3 Variants)](endemic_life/mh_wilds_ascendance/dung_beetle/) | `bomb_beetle.bbmodel`, `dung_beetle.bbmodel`, `rime_beetle.bbmodel` | 56 | 6 | [Render](endemic_life/mh_wilds_ascendance/dung_beetle/renders/variants_T2_trio.png) |
| [Emperor Hopper (2 Variants)](endemic_life/mh_wilds_ascendance/emperor_hopper/) | `emperor_hopper.bbmodel`, `tyrant_hopper.bbmodel` | 58 | 6 | [Render](endemic_life/mh_wilds_ascendance/emperor_hopper/renders/variants_T2_duo.png) |
| [Escunite (2 Variants)](endemic_life/mh_wilds_ascendance/escunite/) | `escunite.bbmodel`, `grand_escunite.bbmodel` | 54 | 6 | [Render](endemic_life/mh_wilds_ascendance/escunite/renders/escunite_variants_t2_showcase.png) |
| [Flashbug](endemic_life/mh_wilds_ascendance/flashbug/) | `flashbug.bbmodel` | 72 | 6 | [Render](endemic_life/mh_wilds_ascendance/flashbug/renders/flashbug_T2_8panel.png) |
| [Flashfly Omenfly (2 Variants)](endemic_life/mh_wilds_ascendance/flashfly_omenfly/) | `flashfly.bbmodel`, `omenfly.bbmodel` | 49 | 6 | [Render](endemic_life/mh_wilds_ascendance/flashfly_omenfly/renders/flashfly_T2_8panel.png) |
| [Florashell Crab (3 Variants)](endemic_life/mh_wilds_ascendance/florashell_crab/) | `crudeshell_crab.bbmodel`, `curioshell_crab.bbmodel`, `florashell_crab.bbmodel` | 81 | 6 | [Render](endemic_life/mh_wilds_ascendance/florashell_crab/renders/variants_T2_showcase.png) |
| [Gandron](endemic_life/mh_wilds_ascendance/gandron/) | `gandron.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/gandron/renders/gandron_T2_8panel.png) |
| [Gastronome Tuna](endemic_life/mh_wilds_ascendance/gastronome_tuna/) | `gastronome_tuna.bbmodel` | 70 | 6 | [Render](endemic_life/mh_wilds_ascendance/gastronome_tuna/renders/gastronome_tuna_t2_turnaround.png) |
| [Gawkie](endemic_life/mh_wilds_ascendance/gawkie/) | `gawkie.bbmodel` | 58 | 6 | [Render](endemic_life/mh_wilds_ascendance/gawkie/renders/gawkie_T2_8panel.png) |
| [Gloom Gekko (2 Variants)](endemic_life/mh_wilds_ascendance/gloom_gekko/) | `gloom_gekko.bbmodel`, `smokeshroud_gekko.bbmodel` | 61 | 6 | [Render](endemic_life/mh_wilds_ascendance/gloom_gekko/renders/variants_T2_duo.png) |
| [Godbug](endemic_life/mh_wilds_ascendance/godbug/) | `godbug.bbmodel` | 83 | 6 | [Render](endemic_life/mh_wilds_ascendance/godbug/renders/godbug_T2_turnaround.png) |
| [Goldenfry](endemic_life/mh_wilds_ascendance/goldenfry/) | `goldenfry.bbmodel` | 48 | 6 | [Render](endemic_life/mh_wilds_ascendance/goldenfry/renders/goldenfry_t2_turnaround.png) |
| [Goliath Squid](endemic_life/mh_wilds_ascendance/goliath_squid/) | `goliath_squid.bbmodel` | 43 | 6 | [Render](endemic_life/mh_wilds_ascendance/goliath_squid/renders/goliath_squid_T2_8panel.png) |
| [Great Trevally](endemic_life/mh_wilds_ascendance/great_trevally/) | `great_trevally.bbmodel` | 53 | 6 | [Render](endemic_life/mh_wilds_ascendance/great_trevally/renders/great_trevally_t2_turnaround.png) |
| [Gunpowderfish](endemic_life/mh_wilds_ascendance/gunpowderfish/) | `gunpowderfish.bbmodel` | 30 | 6 | [Render](endemic_life/mh_wilds_ascendance/gunpowderfish/renders/T2_8panel.png) |
| [Hercudrome (3 Variants)](endemic_life/mh_wilds_ascendance/hercudrome/) | `gold_hercudrome.bbmodel`, `hercudrome.bbmodel`, `prism_hercudrome.bbmodel` | 78 | 6 | [Render](endemic_life/mh_wilds_ascendance/hercudrome/renders/variants_T2_trio.png) |
| [Hymstrigian (2 Variants)](endemic_life/mh_wilds_ascendance/hymstrigian/) | `amstrigian.bbmodel`, `hymstrigian.bbmodel` | 59 | 6 | [Render](endemic_life/mh_wilds_ascendance/hymstrigian/renders/variants_T2_showcase.png) |
| [Jewel Scarab (2 Variants)](endemic_life/mh_wilds_ascendance/jewel_scarab/) | `jewel_scarab.bbmodel`, `regal_jewel_scarab.bbmodel` | 66 | 6 | [Render](endemic_life/mh_wilds_ascendance/jewel_scarab/renders/variants_T2_showcase.png) |
| [Khezu Whelp](endemic_life/mh_wilds_ascendance/khezu_whelp/) | `khezu_whelp.bbmodel` | 49 | 6 | [Render](endemic_life/mh_wilds_ascendance/khezu_whelp/renders/khezu_whelp_T2_8panel.png) |
| [Landlight Shrimp (2 Variants)](endemic_life/mh_wilds_ascendance/landlight_shrimp/) | `landlight_shrimp.bbmodel`, `pink_landlight_shrimp.bbmodel` | 60 | 6 | [Render](endemic_life/mh_wilds_ascendance/landlight_shrimp/renders/variants_T2_duo.png) |
| [Leaflugger Ant](endemic_life/mh_wilds_ascendance/leaflugger_ant/) | `leaflugger_ant.bbmodel` | 61 | 6 | [Render](endemic_life/mh_wilds_ascendance/leaflugger_ant/renders/t2_8panel.png) |
| [Mantle Bug (3 Variants)](endemic_life/mh_wilds_ascendance/mantle_bug/) | `chillmantle_bug.bbmodel`, `heatmantle_bug.bbmodel`, `vigormantle_bug.bbmodel` | 48 | 6 | [Render](endemic_life/mh_wilds_ascendance/mantle_bug/renders/variants_T2_trio.png) |
| [Mimiphyta](endemic_life/mh_wilds_ascendance/mimiphyta/) | `mimiphyta.bbmodel` | 80 | 6 | [Render](endemic_life/mh_wilds_ascendance/mimiphyta/renders/mimiphyta_T2_8panel.png) |
| [Myenmao](endemic_life/mh_wilds_ascendance/myenmao/) | `myenmao.bbmodel` | 53 | 6 | [Render](endemic_life/mh_wilds_ascendance/myenmao/renders/myenmao_T2_8panel.png) |
| [Myriads](endemic_life/mh_wilds_ascendance/myriads/) | `myriads.bbmodel` | 40 | 6 | [Render](endemic_life/mh_wilds_ascendance/myriads/renders/t2_8panel.png) |
| [Nothpecker](endemic_life/mh_wilds_ascendance/nothpecker/) | `nothpecker.bbmodel` | 64 | 6 | [Render](endemic_life/mh_wilds_ascendance/nothpecker/renders/nothpecker_T2_8panel.png) |
| [Nu Yaya](endemic_life/mh_wilds_ascendance/nu_yaya/) | `nu_yaya.bbmodel` | 56 | 6 | [Render](endemic_life/mh_wilds_ascendance/nu_yaya/renders/nu_yaya_T2_8panel.png) |
| [Pallbug](endemic_life/mh_wilds_ascendance/pallbug/) | `pallbug.bbmodel` | 55 | 6 | [Render](endemic_life/mh_wilds_ascendance/pallbug/renders/pallbug_T2_8panel.png) |
| [Paratoad (3 Variants)](endemic_life/mh_wilds_ascendance/paratoad/) | `nitrotoad.bbmodel`, `paratoad.bbmodel`, `sleeptoad.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/paratoad/renders/variants_T2_showcase.png) |
| [Parexus (2 Variants)](endemic_life/mh_wilds_ascendance/parexus/) | `glass_parexus.bbmodel`, `pink_parexus.bbmodel` | 47 | 6 | [Render](endemic_life/mh_wilds_ascendance/parexus/renders/T2_variants_showcase.png) |
| [Petricanths](endemic_life/mh_wilds_ascendance/petricanths/) | `petricanths.bbmodel` | 103 | 6 | [Render](endemic_life/mh_wilds_ascendance/petricanths/renders/petricanths_T2_8panel.png) |
| [Pillopod (2 Variants)](endemic_life/mh_wilds_ascendance/pillopod/) | `gillopod.bbmodel`, `pillopod.bbmodel` | 25 | 6 | [Render](endemic_life/mh_wilds_ascendance/pillopod/renders/variants_T2_duo.png) |
| [Platinumfish (2 Variants)](endemic_life/mh_wilds_ascendance/platinumfish/) | `goldenfish.bbmodel`, `platinumfish.bbmodel` | 43 | 6 | [Render](endemic_life/mh_wilds_ascendance/platinumfish/renders/platinumfish_goldenfish_T2_showcase.png) |
| [Quatreflies (2 Variants)](endemic_life/mh_wilds_ascendance/quatreflies/) | `petalfly.bbmodel`, `quatreflies.bbmodel` | 37 | 6 | [Render](endemic_life/mh_wilds_ascendance/quatreflies/renders/variants_T2_duo.png) |
| [Rufflizard (3 Variants)](endemic_life/mh_wilds_ascendance/rufflizard/) | `azure_rufflizard.bbmodel`, `ember_rufflizard.bbmodel`, `rufflizard.bbmodel` | 84 | 6 | [Render](endemic_life/mh_wilds_ascendance/rufflizard/renders/variants_T2_showcase.png) |
| [Scalebat (2 Variants)](endemic_life/mh_wilds_ascendance/scalebat/) | `gold_scalebat.bbmodel`, `scalebat.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/scalebat/renders/variants_T2_duo.png) |
| [Scarlet Joyperch](endemic_life/mh_wilds_ascendance/scarlet_joyperch/) | `scarlet_joyperch.bbmodel` | 66 | 6 | [Render](endemic_life/mh_wilds_ascendance/scarlet_joyperch/renders/scarlet_joyperch_T2_8panel.png) |
| [Solanaria](endemic_life/mh_wilds_ascendance/solanaria/) | `solanaria.bbmodel` | 53 | 6 | [Render](endemic_life/mh_wilds_ascendance/solanaria/renders/solanaria_t2_8panel.png) |
| [Sparklerjelly (2 Variants)](endemic_life/mh_wilds_ascendance/sparklerjelly/) | `peony_sparklerjelly.bbmodel`, `sparklerjelly.bbmodel` | 37 | 6 | [Render](endemic_life/mh_wilds_ascendance/sparklerjelly/renders/variants_T2_duo.png) |
| [Speartuna](endemic_life/mh_wilds_ascendance/speartuna/) | `speartuna.bbmodel` | 29 | 6 | [Render](endemic_life/mh_wilds_ascendance/speartuna/renders/speartuna_T2_8panel.png) |
| [Starduster](endemic_life/mh_wilds_ascendance/starduster/) | `starduster.bbmodel` | 28 | 6 | [Render](endemic_life/mh_wilds_ascendance/starduster/renders/starduster_T2_8panel.png) |
| [Sushifish (3 Variants)](endemic_life/mh_wilds_ascendance/sushifish/) | `bomb_arowana.bbmodel`, `sushifish.bbmodel`, `whetfish.bbmodel` | 23 | 6 | [Render](endemic_life/mh_wilds_ascendance/sushifish/renders/variants_T2_duo.png) |
| [Thunderbug](endemic_life/mh_wilds_ascendance/thunderbug/) | `thunderbug.bbmodel` | 56 | 6 | [Render](endemic_life/mh_wilds_ascendance/thunderbug/renders/thunderbug_t2_turnaround.png) |
| [Tracktail Lizard](endemic_life/mh_wilds_ascendance/tracktail_lizard/) | `tracktail_lizard.bbmodel` | 88 | 6 | [Render](endemic_life/mh_wilds_ascendance/tracktail_lizard/renders/tracktail_lizard_T2_8panel.png) |
| [Vaporonid](endemic_life/mh_wilds_ascendance/vaporonid/) | `vaporonid.bbmodel` | 44 | 6 | [Render](endemic_life/mh_wilds_ascendance/vaporonid/renders/vaporonid_T2_8panel.png) |
| [Vigorwasp (3 Variants)](endemic_life/mh_wilds_ascendance/vigorwasp/) | `giant_vigorwasp.bbmodel`, `purewasp.bbmodel`, `vigorwasp.bbmodel` | 59 | 6 | [Render](endemic_life/mh_wilds_ascendance/vigorwasp/renders/variants_T2_showcase.png) |
| [Wedge Beetle](endemic_life/mh_wilds_ascendance/wedge_beetle/) | `wedge_beetle.bbmodel` | 79 | 6 | [Render](endemic_life/mh_wilds_ascendance/wedge_beetle/renders/t2_turnaround.png) |
| [Wiggly Litchi](endemic_life/mh_wilds_ascendance/wiggly_litchi/) | `wiggly_litchi.bbmodel` | 49 | 6 | [Render](endemic_life/mh_wilds_ascendance/wiggly_litchi/renders/wiggly_litchi_t2_8panel.png) |
| [Windrustler (2 Variants)](endemic_life/mh_wilds_ascendance/windrustler/) | `black_windrustler.bbmodel`, `windrustler.bbmodel` | 81 | 6 | [Render](endemic_life/mh_wilds_ascendance/windrustler/renders/variants_T2_showcase.png) |
| [Xu Yo](endemic_life/mh_wilds_ascendance/xu_yo/) | `xu_yo.bbmodel` | 48 | 6 | [Render](endemic_life/mh_wilds_ascendance/xu_yo/renders/xu_yo_t2_turnaround.png) |
| [Sandstar](endemic_life/mh_wilds_ascendance/sandstar/) | `sandstar.bbmodel` | 76 | 6 | [Render](endemic_life/mh_wilds_ascendance/sandstar/renders/sandstar_T2_8panel.png) |

</details>

---

## Tooling & Skill Sync

All assets in this repository were authored and verified using:
- **SyncCraft (`v20` + `texgraph` v5 + Baked PBR + Blockbench 5 PBR Plugin + Semantic UV v3) & `blockbench-sculpted-style` (`v43.0`)**: [https://github.com/BaiTian6641/SyncCraft](https://github.com/BaiTian6641/SyncCraft)
- Full machine-readable index: [`CATALOG.json`](CATALOG.json)

## Licensing & Fan-Art Notice

- **3D Models (`.bbmodel`), Embedded Textures & Renders (`.png`):** Licensed under **[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE)** (or, at your option for compatibility with SyncCraft projects, **[Apache License 2.0](LICENSE-APACHE)**).
- **Block-DSL Source Files (`.blockdsl`) & Metadata:** Licensed under **[Apache License 2.0](LICENSE-APACHE)**.
- **Third-Party IP Disclaimer:** *Monster Hunter* and all associated creature designs, names, and trademarks are the property of **CAPCOM Co., Ltd.** These stylized voxel/Blockbench fan creations are non-commercial community assets created independently with original geometry, textures, and animations.
