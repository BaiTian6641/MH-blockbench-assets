# PROJECT_GOAL.md — Kaelith, the Chrono-Amethyst Artificer Dragonborn

> **Created under `skills/blockbench-sculpted-style/SKILL.md` (v48.0) formal workflow.**
> Re-read at the start of every pass (`W1 -> W2 -> W3 -> T1 -> T2 -> A1 -> A2`).

---

## 1. Owner's Direct Requests (Verbatim)
- *"consider build a dragonborn for example show case character, rather than orc, I don't like orc. As for dragonborn design, you could reference from DND to build a imaginary dragonbron: Time dragonborn, combine with amethyst and yourself elements(antigravity and gemini 4). Perhaps as Artificer."*
- *"follow the skill defined workflow when you build block model."*

---

## 2. Classification & Concept Paragraph (`§1.5` & `§5.0`)
- **Domain × Mood × Temperament:** **`D3` Heroic Fantasy Character / Stylized Humanoid-Draconic Showcase (`tier: hero`, `~170–220` sculpted cuboids)** × **`M2` Arcane Regal / Cosmic Luminance** × **Balanced Noble Authority** (confident furrowed draconic brow, piercing non-standard Cyan→Amethyst→Gold gradient eyes, zero brutish monster snarl at rest, 100% closed flush bite).
- **Concept ("The Living Chronometer of Amethyst Gravity"):** Kaelith is an upright noble Dragonborn Artificer whose ancestry fuses the **D&D 5e Time Dragon** (*Planescape: Morte's Planar Parade* — sleek streamlined slate-charcoal scales, dark hourglass orbital eye mask, sweeping upturned `CONCAVE_UP` brass-veined timeline horns) with the **D&D 5e Amethyst Dragon** (*Fizban's Treasury of Dragons* — translucent royal-amethyst crystalline scales, three telekinetically levitating amethyst crown prisms, crystalline dorsal tail spines) and **Antigravity × Gemini 4** celestial-neon artificer engineering (a floating concentric dual-plane brass-and-cyan celestial astrolabe ring halo suspended behind the shoulders, matched dark-steel & brass Chrono-Gauntlets with cyan/amethyst gravity emitters, and a tall gold-trimmed midnight-indigo Artificer trench coat with symmetrical chrono-vial bandolier straps). Kaelith strides with poised digitigrade balance, counterweighted by a tapered amethyst-spined tail, manipulating localized time and zero-G fields through rotating astrolabe rings and floating crystals.

### Design Axes (`§5.0`)
- **Stance:** Upright noble digitigrade biped (`min_y = 0.000`, symmetric `mirror_x` rest pose; zero-G astrolabe & crown prisms hovering cleanly via `detached=true`).
- **Mass:** Heroic V-tapered upper torso (`chest:waist ~ 1.55`), framed by wide stiff high collar and flared trench coat skirts opening in front to showcase armored greaves and digitigrade clawed feet.
- **Neck & Head Carriage:** Regal S-postured medium-long draconic neck (`champagne-gold` segmented ventral throat scutes visible in open V-collar) carrying a sleek, narrow, deep draconic wedge skull (`head_L/H ~ 1.48`, `head_W/H ~ 0.90`, `snout_ahead_of_eye ~ 45%`).
- **Limbs:** Muscular upper arms in indigo coat sleeves transitioning into sculpted dark-steel & celestial-brass Chrono-Gauntlets with articulated 4-digit clawed hands; digitigrade legs with pointed steel knee-cops, sculpted greaves, and wide 4-toe splayed draconic feet (`toe_in`, `toe_mid` `1.25×` longest, `toe_out`, inner `dewclaw`).
- **Wings:** None — replaced by the **Antigravity × Gemini-4 Floating Concentric Astrolabe Ring Halo** suspended symmetrically behind the upper back, giving an unmistakable cosmic Artificer silhouette from Front, 3/4, Side, and Top!
- **Tail:** Muscular 5-segment tapered dragon tail curving gracefully back and `CONCAVE_UP` at the tip, faceted with champagne ventral scutes and glowing royal-amethyst crystalline dorsal fin blades.
- **Signature Placement:** Three-point vertical focal triangle visible immediately from Dead-Front & Hero 3/4: (1) floating amethyst crystal crown + upturned timeline horns + Cyan-Amethyst-Gold recessed eyes, (2) glowing chrono-vial chest harness framed by the floating celestial astrolabe halo, (3) twin glowing cyan/amethyst Chrono-Gauntlet emitters.
- **Material Language (`100%` `.texdsl` PBR):** Sleek slate-violet dragon scales, warm champagne-gold ventral scutes, dark hourglass orbital mask, midnight-indigo woven trench coat with gold embroidery trim, brushed celestial brass, forged dark gunmetal steel, stitched dark leather harness/belt, and selective `<= 4%` glowing Cyan/Amethyst/Gold arcane accents.

### "What's New" Check vs. Prior Models (`§5.0`)
1. **Bespoke Dragonborn Humanoid-Artificer Archetype (replacing Ironjaw Orc):** Zero brutish greenskin underbite or hunched ogre torso; sleek aquiline draconic V-snout, upright digitigrade stance, and tailored layered Artificer trench coat.
2. **Zero-G Floating Hard-Surface × Crystal Halo (`detached=true`):** Combines telekinetic Fizban Amethyst crown prisms with a counter-rotating 2-plane Antigravity × Gemini-4 Celestial Astrolabe halo behind the shoulders — distinct from every prior organic winged dragon.
3. **Non-Standard Multi-Hue Gradient Eyes + 8-Material `.texdsl` PBR Stack:** Deeply recessed 4-part orbital mask housing electric Cyan → Amethyst → Celestial Gold gradient slit eyes (`eye_vs_cranium <= 0.00u`), unified with 3D ray-traced `baked_shadow`, `bent_normal`, `thickness` SSS, and Hytale emissive bounce.

---

## 3. Stage 0 Visual Primitives Measurements (`references/vp_zooms/*`)

### 8-Ratio Deep Facial Trait Analysis Table (`§1 #9`)
Measured directly off native-resolution `0.10`-grid crops (`front_head_neck_zoom_grid_edges.png`, `side_head_profile_zoom_grid_edges.png`, `head_closeup_zoom_grid_edges.png`):

| # | Facial Trait Ratio | Measured Ref Value | Target Block-DSL Spec (`head_H = 7.5u`) |
|---|---|---|---|
| 1 | `head_L / head_H` (occiput to nose vs crown to jaw) | `1.50` (`0.45 / 0.30`) | `1.47` (`11.0u / 7.5u`, within `1.2–1.7`) |
| 2 | `head_W / head_H` (cheeks only, no horns/frills) | `0.92` (`0.34 / 0.37`) | `0.90` (`6.75u / 7.5u`, taller than wide) |
| 3 | `snout_ahead_of_eye / head_L` | `0.44` (`44.4%`) | `0.45` (`5.0u / 11.0u`, sleek non-croc snout) |
| 4 | `eye_h / head_h` | `0.16` | `0.16–0.20` (`1.5u / 7.5u`, `<= 0.32` G14) |
| 5 | `eye_l / eye_h` (almond aspect) | `1.8 : 1` | `1.67 : 1` (`2.5u × 1.5u` recessed `uv_scale: 2`) |
| 6 | `eye_vs_cranium` (lateral protrusion) | `<= 0.00u` (recessed) | `-0.10u .. 0.00u` (`<= +0.02u` G14 PASS) |
| 7 | `inter_eye_gap / head_W` | `0.42` | `0.44` (angled `yaw = 18°` visible front & 3/4) |
| 8 | `jaw_depth / head_H` & rest closure | `0.38`, `100%` closed | `0.36` (`2.7u`), `0°` flush closed, `0` exposed teeth |

### 12-Point Proportional Ratio Matrix (`R1–R12`, `§5.1c`)
Scale anchor: **`1 HL = 7.5u` skull height (`11.0u` head length)**; total upright height **`50.0u`** to skull crown (`~57.5u` to crown crystal apex).

| Ratio | Spec Description | Target Value |
|---|---|---|
| `R1` | Rostral Taper (`W_snout_tip / W_cheek`) & Height (`H_tip / H_cranium`) | `W: 0.42` (`3.0 / 7.0`), `H: 0.48` (compound yawed V-rails `±15°`) |
| `R2` | Horn Sweep (`CONCAVE_UP`), Arc/Head, Tip Span | `L_horn / L_head ~ 1.30`, `span ~ 14.5u` (`2.1×` cheeks), wide center crown gap |
| `R3` | Cervical S-Arc & Taper (`L_neck / L_torso`, `W_top / W_base`) | `L_neck = 5.5u`, `W_top 4.5u <= cranium 6.5u`, champagne ventral throat keel |
| `R4` | Thoracic-to-Waist V-Taper (`W_chest / W_waist`) | `10.5u / 7.0u = 1.50` + sloped trapezius/lat gussets (`G5`) |
| `R5` | Forelimb Cascade (`upper : fore : hand`) & Taper | `9.5u : 9.0u : 5.5u`; sculpted Chrono-Gauntlet + emitter nodes (`G8`) |
| `R6` | Hindlimb Digitigrade Z-Cascade (`thigh : shin : ankle : foot`) | `10.0u : 9.5u : 5.0u : 6.0u`; angled knee-cop & greaves (`G8`) |
| `R7` | Back Halo Span / Shoulder Width (replaces wings) | Vertical halo `Ø 18u`, equatorial cyan ring `Ø 21u` (`detached=true`) |
| `R8` | Caudal Taper & Crystalline Spine Progression | `5` segments (`28u` arc), `3.5:1` width taper, `3.0` boxes/bone (`G13`) |
| `R9` | Articulated Extremities & Digit Splay (`hand_l` & `foot_l`) | `4` child digit bones each; `mid_digit = 1.25× outer`; splay `>= 40°` (`G9`) |
| `R10` | Negative-Space Windows | Open sky between horns & 3 crown crystals, inside astrolabe rings, under flared coat hem, between splayed toes/fingers |
| `R11` | Cross-Sectional Variety | V-wedge snout, diamond-chamfered chest, octagonal halo rings, flared A-line coat, triangular amethyst dorsal spines |
| `R12` | Player-View Frontal Authority (`0°` Front & `-36°` 3/4) | Unobstructed glowing Cyan-Amethyst-Gold eyes, champagne V-throat, glowing chest vials, halo framing shoulders, dual gauntlet emitters |

---

## 4. Non-Negotiable Gates Checklist
- [x] `G1–G14` `construct_check.py --tier hero`: **0 FAIL, 0 WARN** (both `.blockdsl` & `.bbmodel`)
- [x] `audit_scene(scene)`: **0 SAT collisions (`passed=True`, `0` contact violations)**
- [x] `min_y = 0.0000` & `verify_bbmodel_ground.py`: **PASS (`0` plunge / hover across all 4 clips)**
- [x] `W1 -> W2 -> W3` distinct visual inspection passes with `>= 3` concrete logged fixes per pass
- [x] `T1` Unlit `25%` Squint Gate -> `T2` `100%` `.texdsl` PBR (`QA = 100/100`, `lum_step = 7.76`, `jump>25 = 8.16%`, `glow = 2.334% <= 4%`, `PASS_V39_3`)
- [x] `W3` & `T2` `0–10` 6-Trait Scorecards: **ALL 6 traits `>= 9.0/10`**
- [x] `A1 -> A2` Biomechanical Filmstrip with verified animated digits, jaw roar, tail S-wave, floating crystals & counter-rotating astrolabe (`in_place: true`)

---

## 5. Pass Log
| Pass | Status | Key Telemetry | Logged Concrete Interventions (`>= 3` per pass) |
|---|---|---|---|
| **Stage 0** | **DONE** | 6 VP zoom plates (`0.10` grid + NMS edges), `MAPPING.md`, `R1–R12` locked | Generated clean 4-view original orthographic turnaround (`kaelith_concept_turnaround.png`), extracted 6 regional zoom+edge plates, resolved rest-pose symmetry (symmetric dual Chrono-Gauntlets + symmetric V-harness chrono-vials + symmetric dual-plane back Astrolabe Halo). |
| **W1** | **DONE** | `167` boxes, `74` bones, `2.23` b/b, `head_L/H=1.68`, `W/H=0.89`, `eye_vs_cranium=-0.34u`, `G2–G14 PASS` (1 sym + `157` SAT collisions) | Visually inspected `W1_head_gate.png` + `W1_turnaround.png`. Logged 7 structural fixes for `W2`: (1) flip `horn_l_1` Z-roll from `-22°` to `+42°` so Time-Dragon horns sweep wide outward & `CONCAVE_UP` framing the 3 floating amethyst crystals; (2) attach `crystal_flank_l` to unrotated `cranium_core` fixing `G1 Symmetry`; (3) flip `collar_wing_l` roll to `+22°` so high collar flares outward cleanly around neck/head; (4) shorten muzzle to `head_L/H ~ 1.48` & carve clean open-jaw clearance for `tongue`/`jaw`; (5) raise `halo_vertical` behind shoulders & compact `halo_equatorial` cleanly behind back (`0` arm/torso clip); (6) split rear coat hem around `tail_1` root so tail emerges cleanly; (7) root `thumb_l` & `dewclaw_l` deeply into palm/foot (`0` disconnected components). |
| **W2** | **DONE** | `165` boxes, `73` bones, `2.25` b/b, `head_L/H=1.54`, `W/H=0.92`, `eye_vs_cranium=-0.32u`, **`G1–G14 ALL PASSED`!** (`85` SAT collisions remaining) | Visually inspected `W2_head_gate.png` + `W2_turnaround.png`. Logged 6 polish & clearance fixes for `W3`: (1) widen Time-Dragon horn lyre sweep (`+50°` roll) & group 3 floating amethyst crown crystals cleanly inside the open horn negative space; (2) close octagon junctions on `halo_equatorial` & `halo_inner` so both astrolabe rings are seamless continuous loops; (3) widen hip stance (`anchor.x=-0.78`) eliminating L-vs-R thigh/foot touch; (4) widen palm & foot spacing (`hand_palm` `3.5u`, `foot_base` `4.0u`) + root `thumb_l`/`dewclaw_l` eliminating all digit/ankle collisions; (5) separate `collar_side` from shoulder, pull `cheek_ridge`/`cheek_frill` out of `cranium_core` swallow, lower `jaw`/`tongue` cleanly beneath `maxilla` & separate `maxilla_ant` L/R; (6) flare split coat tails clear of thighs & `tail_1`. |
| **W3** | **DONE** | `167` boxes, `76` bones, `2.19` b/b, `top10=40.8%`, `head_L/H=1.51`, `eye_vs_cranium=-0.32u`, **`AUDIT PASSED: True (0 collisions, 0 contact violations)`**, **`G1–G14 ALL PASSED`**, `min_y=0.0000` | Visually inspected final `W3_head_gate.png` + `W3_turnaround.png`. Added radial brass compass spokes closing `halo_vertical`, fixed `halo_equatorial` diagonal angles (`±54°`) into a seamless octagonal loop, cleared `collar_side`, `harness_strap`, `cheek_ridge`, `horn_1_core`, `thumb_prox`, `coat_front_hem`, `tail_1_ventral`, and `dewclaw_l` to **0 SAT collisions & 0 contact violations**. **W3 6-Trait Gate:** (1) Silhouette & Sculpted Proportions `9.2/10`, (2) Head Shape & Snout Ratio `9.1/10`, (3) Recessed Eye Integration `9.2/10`, (4) Flush Closed Jaw & Anchored Hinge `9.0/10`, (5) Signature Traits (Time-Dragon horns, floating amethyst crown, dual-plane Astrolabe Halo, Chrono-Gauntlets, 4-toe splayed feet, crystal tail) `9.4/10`, (6) White-Model Structural Hygiene (`G1–G14` + `0` SAT) `9.6/10` — **ALL >= 8.5/10 PASS!** |
| **T1** | **DONE** | `QA=100.0/100`, `lum_step=8.23`, `jump25=8.54%`, `glow=7.10%` (`FAIL_EXCESS_GLOW > 4%`) | Visually inspected `T1_unlit_squint.png`. 60/30/10 macro hierarchy & 25% squint silhouette read cleanly. Logged 3 `T1 -> T2` fixes: (1) add dedicated faceted Royal-Amethyst crystal material for tail spines, horn tines/tips & gauntlet wrists so pure emissive glow concentrates strictly on focal eyes, floating crown prisms, chrono-vials & gauntlet emitters (`glow <= 4.0%`, `PASS_V39_3`); (2) tune `contrast=1.04` keeping `lum_step` comfortably inside `[5.0, 8.5]`; (3) boost silvery-amethyst Time-Dragon scale highlight & crisp Cyan-Amethyst-Gold gradient eye readability. |
| **T2** | **DONE** | **`QA=100.0/100`**, **`PASS_V39_3`** (`lum_step=7.76`, `jump25=8.16%`, `glow=2.334% <= 4%`), 4 QA-100 Chronal Variants, `.syncproj`, animated GIF | Visually inspected `T2_turnaround.png`, `T2_head_closeup.png`, `kaelith_multipass.png` & `kaelith_4variants_showcase.png`. Removed dark nose cap on `snout_tip` for sleek silvery-amethyst draconic snout continuity; verified 9-material `.texdsl` PBR stack + selective focal glow (`2.334%`). **T2 6-Trait Gate:** (1) Silhouette & Sculpted Proportions `9.3/10`, (2) Head Shape & Snout Ratio `9.3/10`, (3) Recessed Gradient Eye Integration `9.4/10`, (4) Flush Closed Jaw & Anchored Hinge `9.2/10`, (5) Signature Time×Amethyst×Antigravity×Gemini-4 Artificer Traits `9.5/10`, (6) `32x` Hand-Painted Pixel-Relief Craft (`lum_step=7.76`, `jump25=8.16%`, `glow=2.33%`) & Palette Fidelity `9.4/10` — **ALL >= 8.5/10 PASS!** |
| **A1–A2** | **DONE** | `4` clips (`idle_chronal`, `walk_stride`, `cast_time_stop`, `artificer_inspect`), `in_place: true`, **`ground_pass=True`**, **`all_zero_warn=True` (`.blockdsl` & `.bbmodel`)** | Visually inspected `A2_filmstrip.png` (16 full-T2 frames across all 4 clips) + verified `verify_bbmodel_ground.py --stance biped` (`HL=[-0.0..0.1]`, `HR=[-0.0..1.5]`, `TAIL_min=12.8..14.6`), moving articulated digits, `+32°` jaw roar in `cast_time_stop`, bobbing crown crystals & counter-rotating dual-plane Astrolabe Halo. |
| **v49.1 Refine (W3/T1/T2/A2)** | **DONE** | Sleek head + zero-extrusion recessed eyes (`eye_vs_cranium=-0.36u`, `0` collisions, `G1–G14` PASS, `ground_pass=True`), **Per-UV / Per-Body-Part Pixel Composer** `.texdsl`, luminous **silvery-white D&D Time-Dragon scales**, **`QA 100/100`**, **`PASS_V39_3`** (`lum_step=7.74`, `jump25=4.95%`, `glow=2.18%`), 4 contrasting QA-100 Chronal Variants | Rebuilt `cranium_core` + `forehead_slope` + `0.5u` `brow_ridge` + narrow `cheek_ridge` + flush angled `0.5u` `eye_surface`; re-authored all 9 materials using `region_base_fill` (border-exact gold coat hems/cuffs) + `region_restrained_noise` (`Inner Area` + `Level In/Out` + 2px pixel clumps) + `region_bevel_and_ao` + `region_composite`; verified in live browser on SyncCraft Studio with 3D auto-rotation disabled by default (`0` console/HTTP errors). |
| **v49.2 Master Dragon Neck/Jaw & Studio Visual Picker** | **DONE** | `174` boxes, `77` bones, **`0` SAT collisions, `0` contact violations**, `head_W/H=0.94`, `eye_vs_cranium=-0.26u`, `G1–G14` PASS, `ground_pass=True`, **`QA 100/100`**, **`PASS_V39_3`** (`lum_step=7.69`, `jump25=4.91%`, `glow=2.09%`), 4/4 QA-100 Variants | Upgraded per `SKILL.md §6.2–§6.5d`: 2-segment S-curved dragon neck (`neck` `-10°` -> `neck_upper` `+20°` -> `head` `-4°` = `+6°` noble gaze + crisp open jawline undercut), rear masseter `jaw_hinge` cushions sealing `+34°` open roars, deep-hinged 4-step lower mandible (`jaw_rear -> jaw_mid -> jaw_chin`) + countershaded ventral `jaw_gular_keel` + backward-swept Time-Dragon `chin_spur` + curved tongue; verified live in upgraded SyncCraft Studio with real 149-node Visual Grid/List Node Picker (`0` console/HTTP errors). |
