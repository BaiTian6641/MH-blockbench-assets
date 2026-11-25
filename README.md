# Monster Hunter Blockbench Assets (`MH-blockbench-assets`)

[![License: CC BY-SA 4.0](https://img.shields.io/badge/Assets%20License-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE) [![License: Apache 2.0](https://img.shields.io/badge/Block--DSL%20License-Apache%202.0-blue.svg)](LICENSE-APACHE)

A curated, categorized collection of **`248` animated Blockbench 5 (`.bbmodel`) Monster Hunter creatures**, **`168` SyncCraft Block-DSL (`.blockdsl`) source definitions**, and **`465` final studio renders** built with [SyncCraft](https://github.com/BaiTian6641/SyncCraft) and the `blockbench-sculpted-style` (`v37`–`v39.4`) pipeline.

Every entity folder contains:
- **Final `.bbmodel`** — Losslessly JSON-minified Blockbench 5 file with embedded `32 px/block` hand-painted textures (`64x` focal eyes) and verified in-place animations (`6–18` clips each).
- **Final `.blockdsl`** — Complete parametric SyncCraft Block-DSL source (geometry, rig, muscles, kinematics, and behavior clips).
- **`renders/`** — Curated final turnaround (`T2`), head/wing close-up, variant showcase, and animation filmstrip renders.

---

## Collection Overview

| Category | Families | Exported `.bbmodel` Models | `.blockdsl` Sources | Final Renders |
|---|---:|---:|---:|---:|
| **[Large Monsters & Elder Dragons](#large-monsters--elder-dragons)** (`large_monsters/`) | 8 | **9** | 8 | 33 |
| **[Small Monsters](#small-monsters)** (`small_monsters/`) | 49 | **80** | 72 | 168 |
| **[Endemic Life](#endemic-life)** (`endemic_life/`) | 88 | **159** | 88 | 264 |
| **Total** | **145** | **`248`** | **`168`** | **`465`** |

> 📋 **Full Multi-Era Coverage (`MHGU` → `MHW: Iceborne` → `MHR: Sunbreak` → `MH Wilds: Ascendance`):** See **[`FULL_ROSTER_MHGU_TO_ASCENDANCE.md`](FULL_ROSTER_MHGU_TO_ASCENDANCE.md)** for the complete species-by-species checklist of all Small Monsters and Endemic Life (marking built vs. remaining species across all four eras).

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

Organized by Monster Hunter biological class (`11` classes, `49` family directories, `80` exported species & biome morphs).

### Bird Wyverns (`small_monsters/bird_wyverns/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Velociprey / Genprey / Ioprey / Giaprey](small_monsters/bird_wyverns/velociprey_pack/)** | v39.3 Certified | `velociprey.bbmodel`, `genprey.bbmodel`, `ioprey.bbmodel`, `giaprey.bbmodel` | 174/177/181/175 | 8/8/8/8 | [Turnaround / Showcase](small_monsters/bird_wyverns/velociprey_pack/renders/quartet_v39_T2_showcase.png) |
| **[Jaggi / Jaggia / Baggi / Wroggi](small_monsters/bird_wyverns/jaggi_pack/)** | v39.3 Certified | `jaggi.bbmodel`, `jaggia.bbmodel`, `baggi.bbmodel`, `wroggi.bbmodel` | 143/136/137/135 | 8/8/8/8 | [Turnaround / Showcase](small_monsters/bird_wyverns/jaggi_pack/renders/quartet_A2_peak_showcase.png) |
| **[Izuchi](small_monsters/bird_wyverns/izuchi/)** | v39.3 Certified | `izuchi.bbmodel` | 147 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/izuchi/renders/duo_t2_showcase.png) |
| **[Talioth](small_monsters/bird_wyverns/talioth/)** | v39.3 Certified | `talioth.bbmodel` | 151 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/talioth/renders/talioth_t2_8panel.png) |
| **[Gargwa](small_monsters/bird_wyverns/gargwa/)** | v39.3 Certified | `gargwa.bbmodel` | 151 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/gargwa/renders/gargwa_T2_8panel.png) |
| **[Seikret & Guardian Seikret](small_monsters/bird_wyverns/seikret/)** | v39.3 Certified | `seikret.bbmodel`, `guardian_seikret.bbmodel` | 171/179 | 8/8 | [Turnaround / Showcase](small_monsters/bird_wyverns/seikret/renders/variants_T2_showcase.png) |
| **[Porkeplume](small_monsters/bird_wyverns/porkeplume/)** | v39.3 Certified | `porkeplume.bbmodel` | 157 | 8 | [Turnaround / Showcase](small_monsters/bird_wyverns/porkeplume/renders/t2_starburst_showcase.png) |

### Herbivores (`small_monsters/herbivores/`)

| Family / Species | Status | Models (`.bbmodel`) | Elements | Clips | Preview |
|---|---|---|---:|---:|---|
| **[Aptonoth & Apceros](small_monsters/herbivores/aptonoth_apceros/)** | v39.3 Certified | `aptonoth.bbmodel`, `apceros.bbmodel` | 146/168 | 8/8 | [Turnaround / Showcase](small_monsters/herbivores/aptonoth_apceros/renders/duo_t2_showcase.png) |
| **[Moofah](small_monsters/herbivores/moofah/)** | v39.3 Certified | `moofah.bbmodel` | 142 | 8 | [Turnaround / Showcase](small_monsters/herbivores/moofah/renders/moofah_T2_8panel.png) |
| **[Alpha Rafma](small_monsters/herbivores/alpha_rafma/)** | v39.3 Certified | `alpha_rafma.bbmodel` | 138 | 8 | [Turnaround / Showcase](small_monsters/herbivores/alpha_rafma/renders/rafma_T2_8panel.png) |
| **[Slagtoth (Green & Brown)](small_monsters/herbivores/slagtoth/)** | v39.3 Certified | `slagtoth_green.bbmodel`, `slagtoth_brown.bbmodel` | 151/151 | 8/8 | [Turnaround / Showcase](small_monsters/herbivores/slagtoth/renders/variants_T2_showcase.png) |
| **[Popo](small_monsters/herbivores/popo/)** | v39.1 Pre-Swarm | `popo.bbmodel` | 87 | 8 | [Turnaround / Showcase](small_monsters/herbivores/popo/renders/popo_T2_8panel.png) |
| **[Kelbi & Anteka](small_monsters/herbivores/kelbi_anteka/)** | v39.1 Pre-Swarm | `kelbi.bbmodel`, `anteka.bbmodel` | 69/73 | 8/8 | [Turnaround / Showcase](small_monsters/herbivores/kelbi_anteka/renders/variants_T2_showcase.png) |
| **[Rhenoplos](small_monsters/herbivores/rhenoplos/)** | v39.1 Pre-Swarm | `rhenoplos.bbmodel` | 109 | 8 | [Turnaround / Showcase](small_monsters/herbivores/rhenoplos/renders/rhenoplos_T2_8panel.png) |
| **[Kestodon (Male/Female) & Gastodon](small_monsters/herbivores/kestodon_gastodon/)** | v39.1 Pre-Swarm | `kestodon_male.bbmodel`, `kestodon_female.bbmodel`, `gastodon.bbmodel` | 89/89/89 | 8/8/8 | [Turnaround / Showcase](small_monsters/herbivores/kestodon_gastodon/renders/variants_T2_showcase.png) |
| **[Ceratonoth (Male & Female)](small_monsters/herbivores/ceratonoth/)** | v39.1 Pre-Swarm | `ceratonoth_male.bbmodel`, `ceratonoth_female.bbmodel` | 86/75 | 8/8 | [Turnaround / Showcase](small_monsters/herbivores/ceratonoth/renders/variants_T2_showcase.png) |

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
| **[Bullfango](small_monsters/fanged_beasts/bullfango/)** | v39.1 Pre-Swarm | `bullfango.bbmodel` | 82 | 8 | [Turnaround / Showcase](small_monsters/fanged_beasts/bullfango/renders/bullfango_T2_8panel.png) |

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
| **[Wild Shakalaka](small_monsters/lynians/shakalaka/)** | v39.3 Certified | `shakalaka.bbmodel` | 112 | 8 | [Turnaround / Showcase](small_monsters/lynians/shakalaka/renders/shakalaka_A2_focal_showcase.png) |
| **[Wudwud](small_monsters/lynians/wudwud/)** | v39.3 Certified | `wudwud.bbmodel` | 153 | 8 | [Turnaround / Showcase](small_monsters/lynians/wudwud/renders/wudwud_a2_turnaround.png) |

---

## Endemic Life

Organized by game track (`88` creature families, `159` exported species & rare color variants, `6` clips each).

### Monster Hunter: World & Iceborne (`endemic_life/mhw_iceborne/`) — `26` Families / `46` Models

<details>
<summary>Expand full mhw_iceborne table (26 families, 46 models)</summary>

| Creature Family | Exported `.bbmodel` Files | Elements | Clips | Preview |
|---|---|---:|---:|---|
| [Andangler](endemic_life/mhw_iceborne/andangler/) | `andangler.bbmodel` | 52 | 6 | [Render](endemic_life/mhw_iceborne/andangler/renders/T2_8panel.png) |
| [Augurfly](endemic_life/mhw_iceborne/augurfly/) | `augurfly.bbmodel` | 67 | 6 | [Render](endemic_life/mhw_iceborne/augurfly/renders/T2_8panel.png) |
| [Blissbill (2 Variants)](endemic_life/mhw_iceborne/blissbill/) | `blissbill.bbmodel`, `stonebill.bbmodel` | 62 | 6 | [Render](endemic_life/mhw_iceborne/blissbill/renders/variants_T2_showcase.png) |
| [Blue Diva](endemic_life/mhw_iceborne/blue_diva/) | `blue_diva.bbmodel` | 69 | 6 | [Render](endemic_life/mhw_iceborne/blue_diva/renders/T2_8panel.png) |
| [Bristly Crake](endemic_life/mhw_iceborne/bristly_crake/) | `bristly_crake.bbmodel` | 61 | 6 | [Render](endemic_life/mhw_iceborne/bristly_crake/renders/T2_8panel.png) |
| [Carrier Ant](endemic_life/mhw_iceborne/carrier_ant/) | `carrier_ant.bbmodel` | 67 | 6 | [Render](endemic_life/mhw_iceborne/carrier_ant/renders/T2_8panel.png) |
| [Cobalt Flutterfly (2 Variants)](endemic_life/mhw_iceborne/cobalt_flutterfly/) | `cobalt_flutterfly.bbmodel`, `phantom_flutterfly.bbmodel` | 56 | 6 | [Render](endemic_life/mhw_iceborne/cobalt_flutterfly/renders/variants_T2_showcase.png) |
| [Copper Calappa (2 Variants)](endemic_life/mhw_iceborne/copper_calappa/) | `copper_calappa.bbmodel`, `gold_calappa.bbmodel` | 70 | 6 | [Render](endemic_life/mhw_iceborne/copper_calappa/renders/variants_T2_showcase.png) |
| [Crowned Prawn](endemic_life/mhw_iceborne/crowned_prawn/) | `crowned_prawn.bbmodel` | 60 | 6 | [Render](endemic_life/mhw_iceborne/crowned_prawn/renders/A2_static_8panel.png) |
| [Duffel Penguin](endemic_life/mhw_iceborne/duffel_penguin/) | `duffel_penguin.bbmodel` | 78 | 6 | [Render](endemic_life/mhw_iceborne/duffel_penguin/renders/T2_8panel.png) |
| [Elegant Coralbird (2 Variants)](endemic_life/mhw_iceborne/elegant_coralbird/) | `dapper_coralbird.bbmodel`, `elegant_coralbird.bbmodel` | 66 | 6 | [Render](endemic_life/mhw_iceborne/elegant_coralbird/renders/variants_T2_showcase.png) |
| [Flying Meduso](endemic_life/mhw_iceborne/flying_meduso/) | `flying_meduso.bbmodel` | 62 | 6 | [Render](endemic_life/mhw_iceborne/flying_meduso/renders/T2_8panel.png) |
| [Forest Gekko (4 Variants)](endemic_life/mhw_iceborne/forest_gekko/) | `arrowhead_gekko.bbmodel`, `forest_gekko.bbmodel`, `moonlight_gekko.bbmodel`, `wildspire_gekko.bbmodel` | 74 | 6 | [Render](endemic_life/mhw_iceborne/forest_gekko/renders/variants_T2_showcase.png) |
| [Grandfather Mantagrell](endemic_life/mhw_iceborne/grandfather_mantagrell/) | `grandfather_mantagrell.bbmodel` | 110 | 6 | [Render](endemic_life/mhw_iceborne/grandfather_mantagrell/renders/T2_8panel.png) |
| [Iron Helmcrab (4 Variants)](endemic_life/mhw_iceborne/iron_helmcrab/) | `emerald_helmcrab.bbmodel`, `gold_helmcrab.bbmodel`, `iron_helmcrab.bbmodel`, `soldier_helmcrab.bbmodel` | 67 | 6 | [Render](endemic_life/mhw_iceborne/iron_helmcrab/renders/variants_T2_showcase.png) |
| [Moly (7 Variants)](endemic_life/mhw_iceborne/moly/) | `fluffy_moly.bbmodel`, `frosty_moly.bbmodel`, `moly.bbmodel`, `mossy_moly.bbmodel`, `rocky_moly.bbmodel`, `rowdy_moly.bbmodel`, `spiny_moly.bbmodel` | 71 | 6 | [Render](endemic_life/mhw_iceborne/moly/renders/variants_T2_showcase.png) |
| [Moon Slug](endemic_life/mhw_iceborne/moon_slug/) | `moon_slug.bbmodel` | 63 | 6 | [Render](endemic_life/mhw_iceborne/moon_slug/renders/T2_8panel.png) |
| [Pearlspring Macaque (2 Variants)](endemic_life/mhw_iceborne/pearlspring_macaque/) | `goldspring_macaque.bbmodel`, `pearlspring_macaque.bbmodel` | 109 | 6 | [Render](endemic_life/mhw_iceborne/pearlspring_macaque/renders/variants_T2_showcase.png) |
| [Revolture](endemic_life/mhw_iceborne/revolture/) | `revolture.bbmodel` | 104 | 6 | [Render](endemic_life/mhw_iceborne/revolture/renders/T2_8panel.png) |
| [Scavantula](endemic_life/mhw_iceborne/scavantula/) | `scavantula.bbmodel` | 69 | 6 | [Render](endemic_life/mhw_iceborne/scavantula/renders/T2_8panel.png) |
| [Sealords Crestfish](endemic_life/mhw_iceborne/sealords_crestfish/) | `sealords_crestfish.bbmodel` | 96 | 6 | [Render](endemic_life/mhw_iceborne/sealords_crestfish/renders/T2_8panel.png) |
| [Shepherd Hare (2 Variants)](endemic_life/mhw_iceborne/shepherd_hare/) | `pilot_hare.bbmodel`, `shepherd_hare.bbmodel` | 71 | 6 | [Render](endemic_life/mhw_iceborne/shepherd_hare/renders/variants_T2_showcase.png) |
| [Tsuchinoko](endemic_life/mhw_iceborne/tsuchinoko/) | `tsuchinoko.bbmodel` | 56 | 6 | [Render](endemic_life/mhw_iceborne/tsuchinoko/renders/T2_8panel.png) |
| [Wiggler (2 Variants)](endemic_life/mhw_iceborne/wiggler/) | `wiggler_queen.bbmodel`, `wiggler.bbmodel` | 64 | 6 | [Render](endemic_life/mhw_iceborne/wiggler/renders/variants_T2_showcase.png) |
| [Woodland Pteryx (2 Variants)](endemic_life/mhw_iceborne/woodland_pteryx/) | `forest_pteryx.bbmodel`, `woodland_pteryx.bbmodel` | 79 | 6 | [Render](endemic_life/mhw_iceborne/woodland_pteryx/renders/variants_T2_showcase.png) |
| [Wintermoon Nettle](endemic_life/mhw_iceborne/wintermoon_nettle/) | `wintermoon_nettle.bbmodel` | 120 | 6 | [Render](endemic_life/mhw_iceborne/wintermoon_nettle/renders/wintermoon_nettle_T2_8panel.png) |

</details>

### Monster Hunter Rise & Sunbreak (`endemic_life/mhr_sunbreak/`) — `24` Families / `46` Models

<details>
<summary>Expand full mhr_sunbreak table (24 families, 46 models)</summary>

| Creature Family | Exported `.bbmodel` Files | Elements | Clips | Preview |
|---|---|---:|---:|---|
| [Antidobra](endemic_life/mhr_sunbreak/antidobra/) | `antidobra.bbmodel` | 65 | 6 | [Render](endemic_life/mhr_sunbreak/antidobra/renders/T2_8panel.png) |
| [Brewhare](endemic_life/mhr_sunbreak/brewhare/) | `brewhare.bbmodel` | 53 | 6 | [Render](endemic_life/mhr_sunbreak/brewhare/renders/T2_8panel.png) |
| [Clothfly (2 Variants)](endemic_life/mhr_sunbreak/clothfly/) | `butterflame.bbmodel`, `clothfly.bbmodel` | 58 | 6 | [Render](endemic_life/mhr_sunbreak/clothfly/renders/butterflame_T2_8panel.png) |
| [Echobat](endemic_life/mhr_sunbreak/echobat/) | `echobat.bbmodel` | 58 | 6 | [Render](endemic_life/mhr_sunbreak/echobat/renders/T2_8panel.png) |
| [Elemental Blight Beetle (4 Variants)](endemic_life/mhr_sunbreak/elemental_blight_beetle/) | `firebeetle.bbmodel`, `mudbeetle.bbmodel`, `snowbeetle.bbmodel`, `thunderbeetle.bbmodel` | 73 | 6 | [Render](endemic_life/mhr_sunbreak/elemental_blight_beetle/renders/firebeetle_T2_8panel.png) |
| [Escuregot](endemic_life/mhr_sunbreak/escuregot/) | `escuregot.bbmodel` | 66 | 6 | [Render](endemic_life/mhr_sunbreak/escuregot/renders/T2_8panel.png) |
| [Felicicrow (2 Variants)](endemic_life/mhr_sunbreak/felicicrow/) | `felicicrow.bbmodel`, `fortune_owl.bbmodel` | 68 | 6 | [Render](endemic_life/mhr_sunbreak/felicicrow/renders/variants_T2_showcase.png) |
| [Gargolda](endemic_life/mhr_sunbreak/gargolda/) | `gargolda.bbmodel` | 99 | 6 | [Render](endemic_life/mhr_sunbreak/gargolda/renders/T2_8panel.png) |
| [Lampsquid (5 Variants)](endemic_life/mhr_sunbreak/lampsquid/) | `golden_lampsquid.bbmodel`, `green_lampsquid.bbmodel`, `lampsquid.bbmodel`, `spearsquid.bbmodel`, `yellow_lampsquid.bbmodel` | 57 | 6 | [Render](endemic_life/mhr_sunbreak/lampsquid/renders/golden_lampsquid_T2_8panel.png) |
| [Monksnail](endemic_life/mhr_sunbreak/monksnail/) | `monksnail.bbmodel` | 119 | 6 | [Render](endemic_life/mhr_sunbreak/monksnail/renders/T2_8panel.png) |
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
| [Wailnard](endemic_life/mhr_sunbreak/wailnard/) | `wailnard.bbmodel` | 62 | 6 | [Render](endemic_life/mhr_sunbreak/wailnard/renders/T2_8panel.png) |
| [Wirebug (3 Variants)](endemic_life/mhr_sunbreak/wirebug/) | `gold_wirebug.bbmodel`, `ruby_wirebug.bbmodel`, `wirebug.bbmodel` | 54 | 6 | [Render](endemic_life/mhr_sunbreak/wirebug/renders/variants_T2_showcase.png) |
| [Puppet Spider (2 Variants)](endemic_life/mhr_sunbreak/puppet_spider/) | `marionette_spider.bbmodel`, `puppet_spider.bbmodel` | 102 | 6 | [Render](endemic_life/mhr_sunbreak/puppet_spider/renders/variants_T2_showcase.png) |

</details>

### Monster Hunter Wilds & Ascendance (`endemic_life/mh_wilds_ascendance/`) — `38` Families / `67` Models

<details>
<summary>Expand full mh_wilds_ascendance table (38 families, 67 models)</summary>

| Creature Family | Exported `.bbmodel` Files | Elements | Clips | Preview |
|---|---|---:|---:|---|
| [Blink Angler](endemic_life/mh_wilds_ascendance/blink_angler/) | `blink_angler.bbmodel` | 32 | 6 | [Render](endemic_life/mh_wilds_ascendance/blink_angler/renders/blink_angler_T2_8panel.png) |
| [Bowfin (2 Variants)](endemic_life/mh_wilds_ascendance/bowfin/) | `gravid_bowfin.bbmodel`, `virid_bowfin.bbmodel` | 23 | 6 | [Render](endemic_life/mh_wilds_ascendance/bowfin/renders/variants_T2_duo.png) |
| [Curlmot](endemic_life/mh_wilds_ascendance/curlmot/) | `curlmot.bbmodel` | 46 | 6 | [Render](endemic_life/mh_wilds_ascendance/curlmot/renders/curlmot_T2_8panel.png) |
| [Dapperwing (2 Variants)](endemic_life/mh_wilds_ascendance/dapperwing/) | `dapperwing.bbmodel`, `dazzlewing.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/dapperwing/renders/dapperwing_T2_8panel.png) |
| [Downy Crake](endemic_life/mh_wilds_ascendance/downy_crake/) | `downy_crake.bbmodel` | 68 | 6 | [Render](endemic_life/mh_wilds_ascendance/downy_crake/renders/downy_crake_T2_8panel.png) |
| [Dung Beetle (3 Variants)](endemic_life/mh_wilds_ascendance/dung_beetle/) | `bomb_beetle.bbmodel`, `dung_beetle.bbmodel`, `rime_beetle.bbmodel` | 56 | 6 | [Render](endemic_life/mh_wilds_ascendance/dung_beetle/renders/variants_T2_trio.png) |
| [Emperor Hopper (2 Variants)](endemic_life/mh_wilds_ascendance/emperor_hopper/) | `emperor_hopper.bbmodel`, `tyrant_hopper.bbmodel` | 58 | 6 | [Render](endemic_life/mh_wilds_ascendance/emperor_hopper/renders/variants_T2_duo.png) |
| [Flashfly Omenfly (2 Variants)](endemic_life/mh_wilds_ascendance/flashfly_omenfly/) | `flashfly.bbmodel`, `omenfly.bbmodel` | 49 | 6 | [Render](endemic_life/mh_wilds_ascendance/flashfly_omenfly/renders/flashfly_T2_8panel.png) |
| [Florashell Crab (3 Variants)](endemic_life/mh_wilds_ascendance/florashell_crab/) | `crudeshell_crab.bbmodel`, `curioshell_crab.bbmodel`, `florashell_crab.bbmodel` | 81 | 6 | [Render](endemic_life/mh_wilds_ascendance/florashell_crab/renders/variants_T2_showcase.png) |
| [Gandron](endemic_life/mh_wilds_ascendance/gandron/) | `gandron.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/gandron/renders/gandron_T2_8panel.png) |
| [Gawkie](endemic_life/mh_wilds_ascendance/gawkie/) | `gawkie.bbmodel` | 58 | 6 | [Render](endemic_life/mh_wilds_ascendance/gawkie/renders/gawkie_T2_8panel.png) |
| [Gloom Gekko (2 Variants)](endemic_life/mh_wilds_ascendance/gloom_gekko/) | `gloom_gekko.bbmodel`, `smokeshroud_gekko.bbmodel` | 61 | 6 | [Render](endemic_life/mh_wilds_ascendance/gloom_gekko/renders/variants_T2_duo.png) |
| [Goliath Squid](endemic_life/mh_wilds_ascendance/goliath_squid/) | `goliath_squid.bbmodel` | 43 | 6 | [Render](endemic_life/mh_wilds_ascendance/goliath_squid/renders/goliath_squid_T2_8panel.png) |
| [Hercudrome (3 Variants)](endemic_life/mh_wilds_ascendance/hercudrome/) | `gold_hercudrome.bbmodel`, `hercudrome.bbmodel`, `prism_hercudrome.bbmodel` | 78 | 6 | [Render](endemic_life/mh_wilds_ascendance/hercudrome/renders/variants_T2_trio.png) |
| [Hymstrigian (2 Variants)](endemic_life/mh_wilds_ascendance/hymstrigian/) | `amstrigian.bbmodel`, `hymstrigian.bbmodel` | 59 | 6 | [Render](endemic_life/mh_wilds_ascendance/hymstrigian/renders/variants_T2_showcase.png) |
| [Khezu Whelp](endemic_life/mh_wilds_ascendance/khezu_whelp/) | `khezu_whelp.bbmodel` | 49 | 6 | [Render](endemic_life/mh_wilds_ascendance/khezu_whelp/renders/khezu_whelp_T2_8panel.png) |
| [Landlight Shrimp (2 Variants)](endemic_life/mh_wilds_ascendance/landlight_shrimp/) | `landlight_shrimp.bbmodel`, `pink_landlight_shrimp.bbmodel` | 60 | 6 | [Render](endemic_life/mh_wilds_ascendance/landlight_shrimp/renders/variants_T2_duo.png) |
| [Mantle Bug (3 Variants)](endemic_life/mh_wilds_ascendance/mantle_bug/) | `chillmantle_bug.bbmodel`, `heatmantle_bug.bbmodel`, `vigormantle_bug.bbmodel` | 48 | 6 | [Render](endemic_life/mh_wilds_ascendance/mantle_bug/renders/variants_T2_trio.png) |
| [Mimiphyta](endemic_life/mh_wilds_ascendance/mimiphyta/) | `mimiphyta.bbmodel` | 80 | 6 | [Render](endemic_life/mh_wilds_ascendance/mimiphyta/renders/mimiphyta_T2_8panel.png) |
| [Myenmao](endemic_life/mh_wilds_ascendance/myenmao/) | `myenmao.bbmodel` | 53 | 6 | [Render](endemic_life/mh_wilds_ascendance/myenmao/renders/myenmao_T2_8panel.png) |
| [Nothpecker](endemic_life/mh_wilds_ascendance/nothpecker/) | `nothpecker.bbmodel` | 64 | 6 | [Render](endemic_life/mh_wilds_ascendance/nothpecker/renders/nothpecker_T2_8panel.png) |
| [Nu Yaya](endemic_life/mh_wilds_ascendance/nu_yaya/) | `nu_yaya.bbmodel` | 56 | 6 | [Render](endemic_life/mh_wilds_ascendance/nu_yaya/renders/nu_yaya_T2_8panel.png) |
| [Pallbug](endemic_life/mh_wilds_ascendance/pallbug/) | `pallbug.bbmodel` | 55 | 6 | [Render](endemic_life/mh_wilds_ascendance/pallbug/renders/pallbug_T2_8panel.png) |
| [Paratoad (3 Variants)](endemic_life/mh_wilds_ascendance/paratoad/) | `nitrotoad.bbmodel`, `paratoad.bbmodel`, `sleeptoad.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/paratoad/renders/variants_T2_showcase.png) |
| [Petricanths](endemic_life/mh_wilds_ascendance/petricanths/) | `petricanths.bbmodel` | 103 | 6 | [Render](endemic_life/mh_wilds_ascendance/petricanths/renders/petricanths_T2_8panel.png) |
| [Pillopod (2 Variants)](endemic_life/mh_wilds_ascendance/pillopod/) | `gillopod.bbmodel`, `pillopod.bbmodel` | 25 | 6 | [Render](endemic_life/mh_wilds_ascendance/pillopod/renders/variants_T2_duo.png) |
| [Quatreflies (2 Variants)](endemic_life/mh_wilds_ascendance/quatreflies/) | `petalfly.bbmodel`, `quatreflies.bbmodel` | 37 | 6 | [Render](endemic_life/mh_wilds_ascendance/quatreflies/renders/variants_T2_duo.png) |
| [Rufflizard (3 Variants)](endemic_life/mh_wilds_ascendance/rufflizard/) | `azure_rufflizard.bbmodel`, `ember_rufflizard.bbmodel`, `rufflizard.bbmodel` | 84 | 6 | [Render](endemic_life/mh_wilds_ascendance/rufflizard/renders/variants_T2_showcase.png) |
| [Scalebat (2 Variants)](endemic_life/mh_wilds_ascendance/scalebat/) | `gold_scalebat.bbmodel`, `scalebat.bbmodel` | 71 | 6 | [Render](endemic_life/mh_wilds_ascendance/scalebat/renders/variants_T2_duo.png) |
| [Sparklerjelly (2 Variants)](endemic_life/mh_wilds_ascendance/sparklerjelly/) | `peony_sparklerjelly.bbmodel`, `sparklerjelly.bbmodel` | 37 | 6 | [Render](endemic_life/mh_wilds_ascendance/sparklerjelly/renders/variants_T2_duo.png) |
| [Speartuna](endemic_life/mh_wilds_ascendance/speartuna/) | `speartuna.bbmodel` | 29 | 6 | [Render](endemic_life/mh_wilds_ascendance/speartuna/renders/speartuna_T2_8panel.png) |
| [Starduster](endemic_life/mh_wilds_ascendance/starduster/) | `starduster.bbmodel` | 28 | 6 | [Render](endemic_life/mh_wilds_ascendance/starduster/renders/starduster_T2_8panel.png) |
| [Sushifish (4 Variants)](endemic_life/mh_wilds_ascendance/sushifish/) | `bomb_arowana.bbmodel`, `goldenfish.bbmodel`, `sushifish.bbmodel`, `whetfish.bbmodel` | 23 | 6 | [Render](endemic_life/mh_wilds_ascendance/sushifish/renders/variants_T2_duo.png) |
| [Tracktail Lizard](endemic_life/mh_wilds_ascendance/tracktail_lizard/) | `tracktail_lizard.bbmodel` | 88 | 6 | [Render](endemic_life/mh_wilds_ascendance/tracktail_lizard/renders/tracktail_lizard_T2_8panel.png) |
| [Vaporonid](endemic_life/mh_wilds_ascendance/vaporonid/) | `vaporonid.bbmodel` | 44 | 6 | [Render](endemic_life/mh_wilds_ascendance/vaporonid/renders/vaporonid_T2_8panel.png) |
| [Vigorwasp (3 Variants)](endemic_life/mh_wilds_ascendance/vigorwasp/) | `giant_vigorwasp.bbmodel`, `purewasp.bbmodel`, `vigorwasp.bbmodel` | 59 | 6 | [Render](endemic_life/mh_wilds_ascendance/vigorwasp/renders/variants_T2_showcase.png) |
| [Windrustler (2 Variants)](endemic_life/mh_wilds_ascendance/windrustler/) | `black_windrustler.bbmodel`, `windrustler.bbmodel` | 81 | 6 | [Render](endemic_life/mh_wilds_ascendance/windrustler/renders/variants_T2_showcase.png) |
| [Sandstar](endemic_life/mh_wilds_ascendance/sandstar/) | `sandstar.bbmodel` | 76 | 6 | [Render](endemic_life/mh_wilds_ascendance/sandstar/renders/sandstar_T2_8panel.png) |

</details>

---

## Tooling & Skill Sync

All assets in this repository were authored and verified using:
- **SyncCraft (`v20`) & `blockbench-sculpted-style` (`v39.4`)**: [https://github.com/BaiTian6641/SyncCraft](https://github.com/BaiTian6641/SyncCraft)
- **Complete MHGU → MH Wilds: Ascendance Checklist (Built vs. Remaining)**: [`FULL_ROSTER_MHGU_TO_ASCENDANCE.md`](FULL_ROSTER_MHGU_TO_ASCENDANCE.md)
- Full machine-readable index: [`CATALOG.json`](CATALOG.json)

## Licensing & Fan-Art Notice

- **3D Models (`.bbmodel`), Embedded Textures & Renders (`.png`):** Licensed under **[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE)** (or, at your option for compatibility with SyncCraft projects, **[Apache License 2.0](LICENSE-APACHE)**).
- **Block-DSL Source Files (`.blockdsl`) & Metadata:** Licensed under **[Apache License 2.0](LICENSE-APACHE)**.
- **Third-Party IP Disclaimer:** *Monster Hunter* and all associated creature designs, names, and trademarks are the property of **CAPCOM Co., Ltd.** These stylized voxel/Blockbench fan creations are non-commercial community assets created independently with original geometry, textures, and animations.
