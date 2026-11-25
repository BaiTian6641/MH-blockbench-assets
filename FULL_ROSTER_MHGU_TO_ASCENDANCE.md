# Complete Monster Hunter Small Monsters & Endemic Life Roster (`MHGU` → `MHW: Iceborne` → `MHR: Sunbreak` → `MH Wilds: Ascendance`)

This master checklist documents **every Small Monster and Endemic Life species** spanning four mainline eras — **Monster Hunter Generations Ultimate (`MHGU`)**, **Monster Hunter: World & Iceborne (`MHW:I`)**, **Monster Hunter Rise & Sunbreak (`MHR:S`)**, and **Monster Hunter Wilds & Ascendance (`Wilds` / `Ascendance`)** — cross-referenced directly against the exported assets in this repository.

**Status Legend**
- **`[x]` Built** — Final animated `.bbmodel`, `.blockdsl`, and renders are included in this repo (`v38`–`v39.3`).
- **`[~]` Built (Pre-Swarm `v39.1`)** — Exported and verified in this repo; queued for optional future `v39.3` pixel-relief polish.
- **`[ ]` Remaining** — Not yet modeled/exported as an individual asset.

---

## Executive Coverage Summary

| Track | Scope (`MHGU` → `MH Wilds: Ascendance`) | Built in Repo | Remaining | Notes |
|---|---|---:|---:|---|
| **Small Monsters** | **62** unique canonical species *(+ `1` Ascendance pack wyvern `Araketa`)* | **54** *(80 `.bbmodel` incl. morphs + 3 Ascendance critters)* | **8** | Missing: `Maccao`, `Larinoth`, `Mosswine`, `Great Thunderbug`, `Grimalkyne`, `Boggi`, `Gowngoat`, `Dalthydon` *(5 built families are `v39.1` Pre-Swarm)* |
| **Endemic Life — MHW: Iceborne** | **~89** named species *(excl. Great size dupes; incl. 4 crossover bonus)* | **70** *(46 MHW:I-track + 24 shared in Wilds track)* | **19** | Missing mostly secondary reef fish morphs, utility field bugs (`Wedge Beetle`, `Wiggly Litchi`, `Sporepuff`), `Shiny Gold Helmcrab`, and collab bonus (`Cactuar`, `Nekker`) |
| **Endemic Life — MHR: Sunbreak** | **~58** named species *(Permabuffers, 20 Hunting Helpers, Temp Buffers, Rare)* | **50** *(46 MHR:S-track + 4 shared in Wilds track)* | **8** | Missing: `Aurortle`, `Gustcrab`, `Lanternbug`, `Peepersects`, `Cutterfly`, `Golden Spiribug`, `Great Wirebug`, `Cohoot` *(hub pet)* |
| **Endemic Life — MH Wilds & Ascendance** | **~93** named species *(Base Wilds terrestrial + 20 aquatic + TGS 2026 Ascendance reveals)* | **67** | **26** | All 6 Ascendance reveals built (`Curlmot`, `Myenmao`, `Gandron`, `Khezu Whelp`, `Petalfly`, `Gillopod`); missing secondary fish/gathering bugs & `Jewel Scarab`, `Solanaria`, `Xu Yo`, `Escunite` |

---

## PART 1 — Complete Small Monsters Roster (`MHGU` → `MH Wilds: Ascendance`)

Every huntable / interactable Small Monster across all four eras, organized by Monster Hunter biological class.

### 1.1 Bird Wyverns (`15` Species — `13` Built / `2` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Velociprey** | `MHGU`, `MHR:S` | [`small_monsters/bird_wyverns/velociprey_pack/`](small_monsters/bird_wyverns/velociprey_pack/) (`velociprey.bbmodel`) |
| `[x]` | **Genprey** | `MHGU` | [`small_monsters/bird_wyverns/velociprey_pack/`](small_monsters/bird_wyverns/velociprey_pack/) (`genprey.bbmodel`) |
| `[x]` | **Ioprey** | `MHGU` | [`small_monsters/bird_wyverns/velociprey_pack/`](small_monsters/bird_wyverns/velociprey_pack/) (`ioprey.bbmodel`) |
| `[x]` | **Giaprey** | `MHGU` | [`small_monsters/bird_wyverns/velociprey_pack/`](small_monsters/bird_wyverns/velociprey_pack/) (`giaprey.bbmodel`) |
| `[x]` | **Jaggi** | `MHGU`, `MHR:S` | [`small_monsters/bird_wyverns/jaggi_pack/`](small_monsters/bird_wyverns/jaggi_pack/) (`jaggi.bbmodel`) |
| `[x]` | **Jaggia** | `MHGU`, `MHR:S` | [`small_monsters/bird_wyverns/jaggi_pack/`](small_monsters/bird_wyverns/jaggi_pack/) (`jaggia.bbmodel`) |
| `[x]` | **Baggi** | `MHR:S` | [`small_monsters/bird_wyverns/jaggi_pack/`](small_monsters/bird_wyverns/jaggi_pack/) (`baggi.bbmodel`) |
| `[x]` | **Wroggi** | `MHR:S` | [`small_monsters/bird_wyverns/jaggi_pack/`](small_monsters/bird_wyverns/jaggi_pack/) (`wroggi.bbmodel`) |
| `[ ]` | **Maccao** | `MHGU` | *Remaining — bouncy tail-springing pack minion of Great Maccao* |
| `[x]` | **Izuchi** | `MHR:S` | [`small_monsters/bird_wyverns/izuchi/`](small_monsters/bird_wyverns/izuchi/) (`izuchi.bbmodel`) |
| `[ ]` | **Boggi** | `MHR:S` *(Sunbreak)* | *Remaining — goblin-snouted Sunbreak Citadel pack raptor* |
| `[x]` | **Talioth** | `Wilds` | [`small_monsters/bird_wyverns/talioth/`](small_monsters/bird_wyverns/talioth/) (`talioth.bbmodel`) |
| `[x]` | **Gargwa** | `MHGU`, `MHR:S` | [`small_monsters/bird_wyverns/gargwa/`](small_monsters/bird_wyverns/gargwa/) (`gargwa.bbmodel`) |
| `[x]` | **Seikret & Guardian Seikret** | `Wilds` | [`small_monsters/bird_wyverns/seikret/`](small_monsters/bird_wyverns/seikret/) (`seikret.bbmodel`, `guardian_seikret.bbmodel`) |
| `[x]` | **Porkeplume** | `Wilds` | [`small_monsters/bird_wyverns/porkeplume/`](small_monsters/bird_wyverns/porkeplume/) (`porkeplume.bbmodel`) |

> **MH Wilds: Ascendance Note:** **`Araketa`** *(Jetstream Wyvern)* is a new flocking Bird Wyvern introduced in *Ascendance*'s Skybound Eyrie (with compressed-air jet wing organs and an Alpha pack leader — categorized as a Large/Pack Bird Wyvern).

### 1.2 Herbivores (`16` Species — `12` Built / `4` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Aptonoth** | `MHGU`, `MHW:I` | [`small_monsters/herbivores/aptonoth_apceros/`](small_monsters/herbivores/aptonoth_apceros/) (`aptonoth.bbmodel`) |
| `[x]` | **Apceros** | `MHGU`, `MHW:I` | [`small_monsters/herbivores/aptonoth_apceros/`](small_monsters/herbivores/aptonoth_apceros/) (`apceros.bbmodel`) |
| `[~]` | **Popo** | `MHGU`, `MHW:I`, `MHR:S` | [`small_monsters/herbivores/popo/`](small_monsters/herbivores/popo/) *(Pre-Swarm `v39.1`)* |
| `[ ]` | **Larinoth** | `MHGU` | *Remaining — towering long-necked sauropod herbivore* |
| `[~]` | **Kelbi** | `MHGU`, `MHW:I`, `MHR:S` | [`small_monsters/herbivores/kelbi_anteka/`](small_monsters/herbivores/kelbi_anteka/) *(Pre-Swarm `v39.1`)* |
| `[~]` | **Anteka** | `MHGU`, `MHW:I`, `MHR:S` | [`small_monsters/herbivores/kelbi_anteka/`](small_monsters/herbivores/kelbi_anteka/) *(Pre-Swarm `v39.1`)* |
| `[x]` | **Moofah** | `MHGU` | [`small_monsters/herbivores/moofah/`](small_monsters/herbivores/moofah/) (`moofah.bbmodel`) |
| `[ ]` | **Mosswine** | `MHGU`, `MHW:I` | *Remaining — moss-covered mushroom-snuffling pig herbivore* |
| `[~]` | **Rhenoplos** | `MHGU`, `MHR:S` | [`small_monsters/herbivores/rhenoplos/`](small_monsters/herbivores/rhenoplos/) *(Pre-Swarm `v39.1`)* |
| `[x]` | **Slagtoth** *(Green & Brown)* | `MHGU`, `MHR:S` | [`small_monsters/herbivores/slagtoth/`](small_monsters/herbivores/slagtoth/) (`slagtoth_green.bbmodel`, `slagtoth_brown.bbmodel`) |
| `[~]` | **Kestodon** *(Male & Female)* | `MHW:I`, `MHR:S` | [`small_monsters/herbivores/kestodon_gastodon/`](small_monsters/herbivores/kestodon_gastodon/) *(Pre-Swarm `v39.1`)* |
| `[~]` | **Gastodon** | `MHW:I` | [`small_monsters/herbivores/kestodon_gastodon/`](small_monsters/herbivores/kestodon_gastodon/) *(Pre-Swarm `v39.1`)* |
| `[ ]` | **Gowngoat** | `MHR:S` *(Sunbreak)* | *Remaining — long-wooled Citadel alpine goat herbivore* |
| `[~]` | **Ceratonoth** *(Male & Female)* | `Wilds` | [`small_monsters/herbivores/ceratonoth/`](small_monsters/herbivores/ceratonoth/) *(Pre-Swarm `v39.1`)* |
| `[ ]` | **Dalthydon** | `Wilds` | *Remaining — shaggy-flanked Windward Plains / Scarlet Forest herd herbivore* |
| `[x]` | **Rafma / Alpha Rafma** | `Wilds` | [`small_monsters/herbivores/alpha_rafma/`](small_monsters/herbivores/alpha_rafma/) (`alpha_rafma.bbmodel`) |

### 1.3 Wingdrakes & Snake Wyverns (`9` Species — `9` Built / `0` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Remobra** *(Snake Wyvern)* | `MHGU`, `MHR:S` | [`small_monsters/wingdrakes/remobra/`](small_monsters/wingdrakes/remobra/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Mernos** | `MHW:I` | [`small_monsters/wingdrakes/mernos_barnos/`](small_monsters/wingdrakes/mernos_barnos/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Barnos** | `MHW:I` | [`small_monsters/wingdrakes/mernos_barnos/`](small_monsters/wingdrakes/mernos_barnos/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Noios** | `MHW:I` | [`small_monsters/wingdrakes/noios_raphinos/`](small_monsters/wingdrakes/noios_raphinos/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Raphinos** | `MHW:I` | [`small_monsters/wingdrakes/noios_raphinos/`](small_monsters/wingdrakes/noios_raphinos/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Cortos** | `MHW:I` *(Iceborne)* | [`small_monsters/wingdrakes/cortos/`](small_monsters/wingdrakes/cortos/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Harpios** | `Wilds` | [`small_monsters/wingdrakes/harpios_baunos/`](small_monsters/wingdrakes/harpios_baunos/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Baunos** | `Wilds` | [`small_monsters/wingdrakes/harpios_baunos/`](small_monsters/wingdrakes/harpios_baunos/) *(Wing-Fixed `v39.3`)* |
| `[x]` | **Myenmao** *(Cloud-Smoke Wingdrake)* | `Ascendance` | [`endemic_life/mh_wilds_ascendance/myenmao/`](endemic_life/mh_wilds_ascendance/myenmao/) *(Skybound Eyrie reveal)* |

### 1.4 Fanged Wyverns (`4` Species — `4` Built / `0` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Jagras** | `MHW:I`, `MHR:S` | [`small_monsters/fanged_wyverns/jagras_girros/`](small_monsters/fanged_wyverns/jagras_girros/) (`jagras.bbmodel`) |
| `[x]` | **Girros** | `MHW:I` | [`small_monsters/fanged_wyverns/jagras_girros/`](small_monsters/fanged_wyverns/jagras_girros/) (`girros.bbmodel`) |
| `[x]` | **Shamos** | `MHW:I` | [`small_monsters/fanged_wyverns/shamos/`](small_monsters/fanged_wyverns/shamos/) (`shamos.bbmodel`) |
| `[x]` | **Wulg** | `MHW:I` *(Iceborne)* | [`small_monsters/fanged_wyverns/wulg/`](small_monsters/fanged_wyverns/wulg/) (`wulg.bbmodel`) |

### 1.5 Fanged Beasts (`4` Species — `4` Built / `0` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[~]` | **Bullfango** | `MHGU`, `MHR:S` | [`small_monsters/fanged_beasts/bullfango/`](small_monsters/fanged_beasts/bullfango/) *(Pre-Swarm `v39.1`)* |
| `[x]` | **Blango** | `MHGU`, `Wilds` | [`small_monsters/fanged_beasts/blango/`](small_monsters/fanged_beasts/blango/) (`blango.bbmodel`) |
| `[x]` | **Conga** | `MHGU`, `Wilds` | [`small_monsters/fanged_beasts/conga/`](small_monsters/fanged_beasts/conga/) (`conga.bbmodel`) |
| `[x]` | **Bombadgy** | `MHR:S` | [`small_monsters/fanged_beasts/bombadgy/`](small_monsters/fanged_beasts/bombadgy/) (`bombadgy.bbmodel`) |

### 1.6 Leviathans, Amphibians & Flying Wyvern Juveniles (`7` Species — `7` Built / `0` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Ludroth** | `MHGU`, `MHR:S` | [`small_monsters/leviathans_and_amphibians/ludroth_uroktor/`](small_monsters/leviathans_and_amphibians/ludroth_uroktor/) (`ludroth.bbmodel`) |
| `[x]` | **Uroktor** | `MHGU`, `MHR:S` | [`small_monsters/leviathans_and_amphibians/ludroth_uroktor/`](small_monsters/leviathans_and_amphibians/ludroth_uroktor/) (`uroktor.bbmodel`) |
| `[x]` | **Zamite** | `MHGU`, `MHR:S` | [`small_monsters/leviathans_and_amphibians/zamite/`](small_monsters/leviathans_and_amphibians/zamite/) (`zamite.bbmodel`) |
| `[x]` | **Kranodath** *(Brute/Small Wyvern)* | `Wilds` | [`small_monsters/leviathans_and_amphibians/kranodath/`](small_monsters/leviathans_and_amphibians/kranodath/) (`kranodath.bbmodel`) |
| `[x]` | **Gelidron** *(Amphibian)* | `Wilds` | [`small_monsters/leviathans_and_amphibians/gelidron/`](small_monsters/leviathans_and_amphibians/gelidron/) (`gelidron.bbmodel`) |
| `[x]` | **Gajios** *(Leviathan)* | `Wilds` | [`small_monsters/leviathans_and_amphibians/gajios/`](small_monsters/leviathans_and_amphibians/gajios/) (`gajios.bbmodel`) |
| `[x]` | **Gandron** *(Ore-Covered Amphibian)* | `Ascendance` | [`endemic_life/mh_wilds_ascendance/gandron/`](endemic_life/mh_wilds_ascendance/gandron/) *(Ascendance reveal)* |
| `[x]` | **Khezu Whelp** *(Juvenile Flying Wyvern)* | `Ascendance` | [`endemic_life/mh_wilds_ascendance/khezu_whelp/`](endemic_life/mh_wilds_ascendance/khezu_whelp/) *(Ascendance reveal)* |

### 1.7 Piscine Wyverns (`4` Species — `4` Built / `0` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Delex** *(Piscine / Sand Leviathan)* | `MHGU`, `MHR:S` | [`small_monsters/piscine_wyverns/delex/`](small_monsters/piscine_wyverns/delex/) (`delex.bbmodel`) |
| `[x]` | **Cephalos** | `MHGU` | [`small_monsters/piscine_wyverns/cephalos/`](small_monsters/piscine_wyverns/cephalos/) (`cephalos.bbmodel`) |
| `[x]` | **Gajau** | `MHW:I`, `MHR:S`, `Wilds` | [`small_monsters/piscine_wyverns/gajau/`](small_monsters/piscine_wyverns/gajau/) (`gajau.bbmodel`) |
| `[x]` | **Piragill** *(Leviathan / Aquatic)* | `Wilds` | [`small_monsters/piscine_wyverns/piragill/`](small_monsters/piscine_wyverns/piragill/) (`piragill.bbmodel`) |

### 1.8 Carapaceons (`2` Species — `2` Built / `0` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Hermitaur** | `MHGU`, `MHR:S` *(Sunbreak)* | [`small_monsters/carapaceons/hermitaur_ceanataur/`](small_monsters/carapaceons/hermitaur_ceanataur/) (`hermitaur.bbmodel`) |
| `[x]` | **Ceanataur** | `MHGU`, `MHR:S` *(Sunbreak)* | [`small_monsters/carapaceons/hermitaur_ceanataur/`](small_monsters/carapaceons/hermitaur_ceanataur/) (`ceanataur.bbmodel`) |

### 1.9 Neopterons (`8` Species — `7` Built / `1` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Vespoid** | `MHGU`, `MHW:I`, `MHR:S`, `Wilds` | [`small_monsters/neopterons/vespoid_bnahabra/`](small_monsters/neopterons/vespoid_bnahabra/) (`vespoid.bbmodel`) |
| `[x]` | **Bnahabra** *(4 elemental colors)* | `MHGU`, `MHR:S` | [`small_monsters/neopterons/vespoid_bnahabra/`](small_monsters/neopterons/vespoid_bnahabra/) (`bnahabra.bbmodel`) |
| `[x]` | **Hornetaur** | `MHGU`, `MHW:I`, `MHR:S` | [`small_monsters/neopterons/hornetaur/`](small_monsters/neopterons/hornetaur/) (`hornetaur.bbmodel`) |
| `[x]` | **Altaroth** *(5 biome nectar morphs)* | `MHGU`, `MHR:S` | [`small_monsters/neopterons/altaroth/`](small_monsters/neopterons/altaroth/) (`gold/blue/green/red/white`) |
| `[x]` | **Konchu** *(4 biome color morphs)* | `MHGU` | [`small_monsters/neopterons/konchu/`](small_monsters/neopterons/konchu/) (`yellow/blue/green/red`) |
| `[ ]` | **Great Thunderbug** | `MHGU`, `Wilds` | *Remaining — large floating electric Neopteron* |
| `[x]` | **Bulaqchi** | `Wilds` | [`small_monsters/neopterons/bulaqchi_comaqchi/`](small_monsters/neopterons/bulaqchi_comaqchi/) (`bulaqchi.bbmodel`) |
| `[x]` | **Comaqchi** | `Wilds` | [`small_monsters/neopterons/bulaqchi_comaqchi/`](small_monsters/neopterons/bulaqchi_comaqchi/) (`comaqchi.bbmodel`) |

### 1.10 Temnocerans (`3` Species — `3` Built / `0` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Rachnoid** | `MHR:S` | [`small_monsters/temnocerans/rachnoid_pyrantula/`](small_monsters/temnocerans/rachnoid_pyrantula/) (`rachnoid.bbmodel`) |
| `[x]` | **Pyrantula** | `MHR:S` *(Sunbreak)* | [`small_monsters/temnocerans/rachnoid_pyrantula/`](small_monsters/temnocerans/rachnoid_pyrantula/) (`pyrantula.bbmodel`) |
| `[x]` | **Nerscylla Hatchling** | `Wilds` | [`small_monsters/temnocerans/nerscylla_hatchling/`](small_monsters/temnocerans/nerscylla_hatchling/) (`nerscylla_hatchling.bbmodel`) |

### 1.11 Lynians (`7` Tribes/Species — `6` Built / `1` Remaining)
| Status | Species | Games | Repo Asset / Notes |
|---|---|---|---|
| `[x]` | **Felyne** | `MHGU`, `MHW:I`, `MHR:S`, `Wilds` | [`small_monsters/lynians/felyne_melynx/`](small_monsters/lynians/felyne_melynx/) (`felyne.bbmodel`) |
| `[x]` | **Melynx** | `MHGU`, `MHW:I`, `MHR:S` | [`small_monsters/lynians/felyne_melynx/`](small_monsters/lynians/felyne_melynx/) (`melynx.bbmodel`) |
| `[x]` | **Shakalaka** | `MHGU` | [`small_monsters/lynians/shakalaka/`](small_monsters/lynians/shakalaka/) (`shakalaka.bbmodel`) |
| `[x]` | **Gajalaka** | `MHW:I` | [`small_monsters/lynians/gajalaka_boaboa/`](small_monsters/lynians/gajalaka_boaboa/) (`gajalaka.bbmodel`) |
| `[x]` | **Boaboa** | `MHW:I` *(Iceborne)* | [`small_monsters/lynians/gajalaka_boaboa/`](small_monsters/lynians/gajalaka_boaboa/) (`boaboa.bbmodel`) |
| `[ ]` | **Grimalkyne** *(Bugtrapper / Protector / Trouper / Plunderer)* | `MHW:I` | *Remaining — 4 New World native Lynian sub-tribes* |
| `[x]` | **Wudwud** | `Wilds` | [`small_monsters/lynians/wudwud/`](small_monsters/lynians/wudwud/) (`wudwud.bbmodel`) |

---

## PART 2 — Complete Endemic Life Roster (`MHGU` → `MH Wilds: Ascendance`)

> **Deduplication Policy:** Species appearing across multiple games (e.g., `Vigorwasp`, `Paratoad`, `Downy Crake`, `Petricanths`, `Dung Beetle`, `Hercudrome`, `Sushifish`) are exported **once** under their latest modern track (`endemic_life/mh_wilds_ascendance/`) and cross-linked from earlier eras below.

### 2.1 *Monster Hunter Generations Ultimate (`MHGU`)* Era Note
*MHGU* predates the Capture Net "Endemic Life" log introduced in *Monster Hunter: World*. Non-combat wildlife from the `MHGU` era consists of:
- **Village Mascots *(Optional Hub Pets)*:** `[ ]` **Poogie**, `[ ]` **Moofy** *(Bherna Village sheep)*, `[ ]` **Baby Moofah** *(see adult `Moofah` in Small Monsters)*
- **Classic Gathering Bugs & Fish:** Carried forward into the formal Endemic Life logs of *MHW:I*, *MHR:S*, and *MH Wilds* (`Thunderbug`, `Flashbug`, `Bitterbug`, `Godbug`, `Sushifish`, `Whetfish`, `Goldenfish`, `Burst Arowana`, `Bomb Arowana`, `Speartuna`, etc. — tracked below).

---

### 2.2 *Monster Hunter: World & Iceborne (`MHW:I`)* Endemic Life

#### Terrestrial & Treetop Fauna
| Status | Species / Variants | Rare? | Repo Location |
|---|---|---|---|
| `[x]` | **Shepherd Hare**, **Pilot Hare** | Pilot = Rare | [`endemic_life/mhw_iceborne/shepherd_hare/`](endemic_life/mhw_iceborne/shepherd_hare/) |
| `[x]` | **Woodland Pteryx**, **Forest Pteryx** | Forest = Rare | [`endemic_life/mhw_iceborne/woodland_pteryx/`](endemic_life/mhw_iceborne/woodland_pteryx/) |
| `[x]` | **Forest Gekko**, **Wildspire Gekko**, **Moonlight Gekko**, **Arrowhead Gekko** | Moonlight / Arrowhead = Rare | [`endemic_life/mhw_iceborne/forest_gekko/`](endemic_life/mhw_iceborne/forest_gekko/) |
| `[x]` | **Gloom Gekko** | Common | [`endemic_life/mh_wilds_ascendance/gloom_gekko/`](endemic_life/mh_wilds_ascendance/gloom_gekko/) *(Overlap → Wilds)* |
| `[x]` | **Blissbill**, **Stonebill** | Common | [`endemic_life/mhw_iceborne/blissbill/`](endemic_life/mhw_iceborne/blissbill/) |
| `[x]` | **Revolture** | Common | [`endemic_life/mhw_iceborne/revolture/`](endemic_life/mhw_iceborne/revolture/) |
| `[x]` | **Elegant Coralbird**, **Dapper Coralbird** | Dapper = Rare | [`endemic_life/mhw_iceborne/elegant_coralbird/`](endemic_life/mhw_iceborne/elegant_coralbird/) |
| `[x]` | **Blue Diva** | Rare (`Iceborne`) | [`endemic_life/mhw_iceborne/blue_diva/`](endemic_life/mhw_iceborne/blue_diva/) |
| `[x]` | **Downy Crake** | Rare | [`endemic_life/mh_wilds_ascendance/downy_crake/`](endemic_life/mh_wilds_ascendance/downy_crake/) *(Overlap → Wilds)* |
| `[x]` | **Bristly Crake** | Rare | [`endemic_life/mhw_iceborne/bristly_crake/`](endemic_life/mhw_iceborne/bristly_crake/) |
| `[x]` | **Wiggler**, **Wiggler Queen** | Queen = Rare | [`endemic_life/mhw_iceborne/wiggler/`](endemic_life/mhw_iceborne/wiggler/) |
| `[x]` | **Duffel Penguin** | Common (`Iceborne`) | [`endemic_life/mhw_iceborne/duffel_penguin/`](endemic_life/mhw_iceborne/duffel_penguin/) |
| `[x]` | **Pearlspring Macaque**, **Goldspring Macaque** | Goldspring = Rare (`Iceborne`) | [`endemic_life/mhw_iceborne/pearlspring_macaque/`](endemic_life/mhw_iceborne/pearlspring_macaque/) |
| `[x]` | **Moly**, **Mossy**, **Rocky**, **Fluffy**, **Spiny**, **Frosty**, **Rowdy Moly** *(7/7)* | Regional Rares (`Iceborne`) | [`endemic_life/mhw_iceborne/moly/`](endemic_life/mhw_iceborne/moly/) |
| `[x]` | **Tsuchinoko** | Rare | [`endemic_life/mhw_iceborne/tsuchinoko/`](endemic_life/mhw_iceborne/tsuchinoko/) |
| `[x]` | **Paratoad**, **Sleeptoad**, **Nitrotoad** | Common | [`endemic_life/mh_wilds_ascendance/paratoad/`](endemic_life/mh_wilds_ascendance/paratoad/) *(Overlap → Wilds)* |
| `[x]` | **Scalebat**, **Gold Scalebat** | Gold = Rare | [`endemic_life/mh_wilds_ascendance/scalebat/`](endemic_life/mh_wilds_ascendance/scalebat/) *(Overlap → Wilds)* |

#### Arthropods, Crustaceans & Airborne / Utility Critters
| Status | Species / Variants | Rare? | Repo Location |
|---|---|---|---|
| `[x]` | **Iron Helmcrab**, **Emerald Helmcrab**, **Soldier Helmcrab**, **Gold Helmcrab** | Gold = Rare | [`endemic_life/mhw_iceborne/iron_helmcrab/`](endemic_life/mhw_iceborne/iron_helmcrab/) |
| `[ ]` | **Shiny Gold Helmcrab** | Rare | *Remaining variant (golden kulve-taroth carapace morph)* |
| `[x]` | **Copper Calappa**, **Gold Calappa** | Gold = Rare | [`endemic_life/mhw_iceborne/copper_calappa/`](endemic_life/mhw_iceborne/copper_calappa/) |
| `[x]` | **Crowned Prawn** | Common (`Iceborne`) | [`endemic_life/mhw_iceborne/crowned_prawn/`](endemic_life/mhw_iceborne/crowned_prawn/) |
| `[x]` | **Scavantula** | Common | [`endemic_life/mhw_iceborne/scavantula/`](endemic_life/mhw_iceborne/scavantula/) |
| `[x]` | **Carrier Ant** | Common | [`endemic_life/mhw_iceborne/carrier_ant/`](endemic_life/mhw_iceborne/carrier_ant/) |
| `[x]` | **Cobalt Flutterfly**, **Phantom Flutterfly** | Phantom = Rare | [`endemic_life/mhw_iceborne/cobalt_flutterfly/`](endemic_life/mhw_iceborne/cobalt_flutterfly/) |
| `[x]` | **Augurfly** | Common | [`endemic_life/mhw_iceborne/augurfly/`](endemic_life/mhw_iceborne/augurfly/) |
| `[x]` | **Grandfather Mantagrell** | Common | [`endemic_life/mhw_iceborne/grandfather_mantagrell/`](endemic_life/mhw_iceborne/grandfather_mantagrell/) |
| `[x]` | **Flying Meduso** | Common | [`endemic_life/mhw_iceborne/flying_meduso/`](endemic_life/mhw_iceborne/flying_meduso/) |
| `[x]` | **Moon Slug** | Rare (`Iceborne`) | [`endemic_life/mhw_iceborne/moon_slug/`](endemic_life/mhw_iceborne/moon_slug/) |
| `[x]` | **Wintermoon Nettle** | Ultra-Rare (`Iceborne`) | [`endemic_life/mhw_iceborne/wintermoon_nettle/`](endemic_life/mhw_iceborne/wintermoon_nettle/) |
| `[x]` | **Vigorwasp**, **Giant Vigorwasp** | Common | [`endemic_life/mh_wilds_ascendance/vigorwasp/`](endemic_life/mh_wilds_ascendance/vigorwasp/) *(Overlap → Wilds)* |
| `[x]` | **Flashfly**, **Omenfly** | Common | [`endemic_life/mh_wilds_ascendance/flashfly_omenfly/`](endemic_life/mh_wilds_ascendance/flashfly_omenfly/) *(Overlap → Wilds)* |
| `[x]` | **Dung Beetle**, **Bomb Beetle**, **Rime Beetle** | Common | [`endemic_life/mh_wilds_ascendance/dung_beetle/`](endemic_life/mh_wilds_ascendance/dung_beetle/) *(Overlap → Wilds)* |
| `[x]` | **Hercudrome**, **Gold Hercudrome**, **Prism Hercudrome** | Gold/Prism = Rare | [`endemic_life/mh_wilds_ascendance/hercudrome/`](endemic_life/mh_wilds_ascendance/hercudrome/) *(Overlap → Wilds)* |
| `[x]` | **Emperor Hopper**, **Tyrant Hopper** | Common | [`endemic_life/mh_wilds_ascendance/emperor_hopper/`](endemic_life/mh_wilds_ascendance/emperor_hopper/) *(Overlap → Wilds)* |
| `[x]` | **Vaporonid** | Common | [`endemic_life/mh_wilds_ascendance/vaporonid/`](endemic_life/mh_wilds_ascendance/vaporonid/) *(Overlap → Wilds)* |
| `[ ]` | **Wedge Beetle** | Utility (`MHW:I`, `Wilds`) | *Remaining — slinger-grapple perch beetle* |
| `[ ]` | **Wiggly Litchi** | Utility (`MHW:I`, `Wilds`) | *Remaining — stamina-buffing glowing grub* |
| `[ ]` | **Sporepuff** *(+ Vitalily / Poisoncup)* | Field Flora/Critter | *Remaining — stealth smoke puff pod* |

#### Aquatic Life & Fish (`MHW:I`)
| Status | Species / Variants | Rare? | Repo Location |
|---|---|---|---|
| `[x]` | **Andangler** | Common | [`endemic_life/mhw_iceborne/andangler/`](endemic_life/mhw_iceborne/andangler/) |
| `[ ]` | **Hopguppy**, **Climbing Joyperch** | Common | *Remaining small mudskipper / stream fish* |
| `[x]` | **Sealord's Crestfish** | Ultra-Rare (`Iceborne`) | [`endemic_life/mhw_iceborne/sealords_crestfish/`](endemic_life/mhw_iceborne/sealords_crestfish/) |
| `[x]` | **Petricanths** | Ultra-Rare | [`endemic_life/mh_wilds_ascendance/petricanths/`](endemic_life/mh_wilds_ascendance/petricanths/) *(Overlap → Wilds)* |
| `[x]` | **Sushifish**, **Whetfish**, **Goldenfish**, **Bomb Arowana** | Common | [`endemic_life/mh_wilds_ascendance/sushifish/`](endemic_life/mh_wilds_ascendance/sushifish/) *(Overlap → Wilds)* |
| `[ ]` | **Pink Parexus**, **Glass Parexus**, **Platinumfish**, **Goldenfry**, **Burst Arowana**, **Gunpowderfish**, **Gastronome Tuna**, **King Marlin** | Common / Whopper | *Remaining individual fish morphs (shared aquatic pool w/ Wilds)* |

#### Crossover Bonus (`MHW:I` Optional)
| Status | Species | Crossover | Notes |
|---|---|---|---|
| `[ ]` | **Cactuar**, **Cactuar Cutting**, **Flowering Cactuar** | *Final Fantasy XIV* | *Optional collaboration bonus* |
| `[ ]` | **Nekker** | *The Witcher 3* | *Optional collaboration bonus* |

---

### 2.3 *Monster Hunter Rise & Sunbreak (`MHR:S`)* Endemic Life

#### Wirebugs, Permabuffers & Lucky Life
| Status | Species / Variants | Category | Repo Location |
|---|---|---|---|
| `[x]` | **Wirebug**, **Ruby Wirebug**, **Gold Wirebug** | Mobility (`Ruby/Gold` = Sunbreak) | [`endemic_life/mhr_sunbreak/wirebug/`](endemic_life/mhr_sunbreak/wirebug/) |
| `[ ]` | **Great Wirebug** | Mobility | *Remaining — giant anchored launch wirebug* |
| `[x]` | **Green / Red / Orange / Yellow / Prism Spiribird** *(5/5)* | Permabuffers | [`endemic_life/mhr_sunbreak/spiribird/`](endemic_life/mhr_sunbreak/spiribird/) |
| `[x]` | **Gilded Spiribug** | Material / Kamura Points | [`endemic_life/mhr_sunbreak/starburst_bug/`](endemic_life/mhr_sunbreak/starburst_bug/) (`gilded_spiribug.bbmodel`) |
| `[ ]` | **Golden Spiribug** | Material / Zenny | *Remaining — golden zenny-dropping spiribug* |
| `[x]` | **Felicicrow**, **Fortune Owl** | Lucky Life | [`endemic_life/mhr_sunbreak/felicicrow/`](endemic_life/mhr_sunbreak/felicicrow/) |
| `[ ]` | **Cohoot** *(Hub Owl Companion)* | Village Pet | *Remaining — Kamura / Elgado owl companion* |

#### Hunting Helpers (`20` Base Rise + Sunbreak Cage Helpers — `17` Built / `3` Remaining)
| Status | Species | Category | Repo Location |
|---|---|---|---|
| `[x]` | **Puppet Spider**, **Marionette Spider** *(Sunbreak)* | Wyvern Riding / Wall-Slam | [`endemic_life/mhr_sunbreak/puppet_spider/`](endemic_life/mhr_sunbreak/puppet_spider/) |
| `[x]` | **Poisontoad**, **Blastoad**, **Thorny Toad** *(Sunbreak)* | Status / Ensnaring Toads | [`endemic_life/mhr_sunbreak/poisontoad/`](endemic_life/mhr_sunbreak/poisontoad/) |
| `[x]` | **Paratoad**, **Sleeptoad** | Status Toads | [`endemic_life/mh_wilds_ascendance/paratoad/`](endemic_life/mh_wilds_ascendance/paratoad/) *(Overlap → Wilds)* |
| `[x]` | **Firebeetle**, **Mudbeetle**, **Thunderbeetle**, **Snowbeetle** *(4/4)* | Elemental Blight Beetles | [`endemic_life/mhr_sunbreak/elemental_blight_beetle/`](endemic_life/mhr_sunbreak/elemental_blight_beetle/) |
| `[x]` | **Escuregot** | Healing Snail | [`endemic_life/mhr_sunbreak/escuregot/`](endemic_life/mhr_sunbreak/escuregot/) |
| `[x]` | **Antidobra** | Antidote / Immunity Snake | [`endemic_life/mhr_sunbreak/antidobra/`](endemic_life/mhr_sunbreak/antidobra/) |
| `[x]` | **Brewhare** | Item-Buff Rabbit | [`endemic_life/mhr_sunbreak/brewhare/`](endemic_life/mhr_sunbreak/brewhare/) |
| `[x]` | **Stinkmink** | Monster-Lure Mustelid | [`endemic_life/mhr_sunbreak/stinkmink/`](endemic_life/mhr_sunbreak/stinkmink/) |
| `[x]` | **Wailnard** | Sonic Lure Bird | [`endemic_life/mhr_sunbreak/wailnard/`](endemic_life/mhr_sunbreak/wailnard/) |
| `[x]` | **Trapbug** | Floor-Snare Beetle | [`endemic_life/mhr_sunbreak/trapbug/`](endemic_life/mhr_sunbreak/trapbug/) |
| `[ ]` | **Aurortle** | Auto-Revive Turtle | *Remaining — glowing lifeline tortoise* |
| `[ ]` | **Gustcrab** | Updraft Launch Crab | *Remaining — vertical wind-geyser crab* |
| `[ ]` | **Lanternbug** | Explosive Shield Caterpillar | *Remaining — glowing temporary-HP shield grub* |

#### Temporary Buffers, Crafty, Ensnaring & Environmental Life (`MHR:S`)
| Status | Species / Variants | Category | Repo Location |
|---|---|---|---|
| `[x]` | **Clothfly**, **Butterflame** | Temp Defense / Attack Buffers | [`endemic_life/mhr_sunbreak/clothfly/`](endemic_life/mhr_sunbreak/clothfly/) |
| `[ ]` | **Peepersects** | Temp Stamina Buffer | *Remaining — stamina-reducing butterfly swarm* |
| `[ ]` | **Cutterfly** | Temp Affinity Buffer | *Remaining — affinity-boosting dragonfly* |
| `[x]` | **Rock Lizard**, **Boulder Lizard**, **Scale Lizard** *(3/3)* | Material-Dropping Lizards | [`endemic_life/mhr_sunbreak/rock_lizard/`](endemic_life/mhr_sunbreak/rock_lizard/) |
| `[x]` | **Starburst Bug** *(Sunbreak)* | Elemental Wall-Bomb Bug | [`endemic_life/mhr_sunbreak/starburst_bug/`](endemic_life/mhr_sunbreak/starburst_bug/) |
| `[x]` | **Echobat** | Volcanic Blast Bat | [`endemic_life/mhr_sunbreak/echobat/`](endemic_life/mhr_sunbreak/echobat/) |
| `[x]` | **Red / Yellow / Green / Golden Lampsquid**, **Spearsquid** *(Sunbreak)* *(5/5)* | Aquatic Buff & Attack Squids | [`endemic_life/mhr_sunbreak/lampsquid/`](endemic_life/mhr_sunbreak/lampsquid/) |
| `[x]` | **Slicercrab** *(Sunbreak)* | Cave Crystal-Hurling Crab | [`endemic_life/mhr_sunbreak/slicercrab/`](endemic_life/mhr_sunbreak/slicercrab/) |
| `[x]` | **Flashfly**, **Vigorwasp** | Environmental Helpers | [`endemic_life/mh_wilds_ascendance/flashfly_omenfly/`](endemic_life/mh_wilds_ascendance/flashfly_omenfly/) & [`vigorwasp/`](endemic_life/mh_wilds_ascendance/vigorwasp/) |

#### Rare Creatures (`7 / 7` Built — `100%` COMPLETE!)
| Status | Species | Locale | Repo Location |
|---|---|---|---|
| `[x]` | **Snow-faced Fox** | Shrine Ruins | [`endemic_life/mhr_sunbreak/snow_faced_fox/`](endemic_life/mhr_sunbreak/snow_faced_fox/) |
| `[x]` | **Monksnail** | Frost Islands | [`endemic_life/mhr_sunbreak/monksnail/`](endemic_life/mhr_sunbreak/monksnail/) |
| `[x]` | **Quetzalcobra** | Flooded Forest | [`endemic_life/mhr_sunbreak/quetzalcobra/`](endemic_life/mhr_sunbreak/quetzalcobra/) |
| `[x]` | **Regitrice** | Sandy Plains | [`endemic_life/mhr_sunbreak/regitrice/`](endemic_life/mhr_sunbreak/regitrice/) |
| `[x]` | **Hellbill** | Lava Caverns | [`endemic_life/mhr_sunbreak/regitrice/`](endemic_life/mhr_sunbreak/regitrice/) (`hellbill.bbmodel`) |
| `[x]` | **Regalfin** *(Sunbreak)* | Jungle | [`endemic_life/mhr_sunbreak/regalfin/`](endemic_life/mhr_sunbreak/regalfin/) |
| `[x]` | **Gargolda** *(Sunbreak)* | Citadel | [`endemic_life/mhr_sunbreak/gargolda/`](endemic_life/mhr_sunbreak/gargolda/) |

---

### 2.4 *Monster Hunter Wilds & Ascendance (`Wilds` / `Ascendance`)* Endemic Life

#### Terrestrial Fauna, Birds, Reptiles & Arthropods (`Wilds`)
| Status | Species / Variants | Primary Biome(s) | Repo Location |
|---|---|---|---|
| `[x]` | **Sandstar** *(Rare)* | Windward Plains | [`endemic_life/mh_wilds_ascendance/sandstar/`](endemic_life/mh_wilds_ascendance/sandstar/) |
| `[x]` | **Tracktail Lizard** | Windward Plains | [`endemic_life/mh_wilds_ascendance/tracktail_lizard/`](endemic_life/mh_wilds_ascendance/tracktail_lizard/) |
| `[x]` | **Rufflizard**, **Azure Rufflizard**, **Ember / Amber Rufflizard** *(3/3)* | Plains / Oilwell Basin | [`endemic_life/mh_wilds_ascendance/rufflizard/`](endemic_life/mh_wilds_ascendance/rufflizard/) |
| `[x]` | **Windrustler**, **Black Windrustler** *(Rare)* | Windward Plains | [`endemic_life/mh_wilds_ascendance/windrustler/`](endemic_life/mh_wilds_ascendance/windrustler/) |
| `[x]` | **Nothpecker** | Windward Plains | [`endemic_life/mh_wilds_ascendance/nothpecker/`](endemic_life/mh_wilds_ascendance/nothpecker/) |
| `[x]` | **Dapperwing**, **Dazzlewing** *(Rare)* | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/dapperwing/`](endemic_life/mh_wilds_ascendance/dapperwing/) |
| `[x]` | **Hymstrigian**, **Amstrigian** | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/hymstrigian/`](endemic_life/mh_wilds_ascendance/hymstrigian/) |
| `[x]` | **Gawkie** | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/gawkie/`](endemic_life/mh_wilds_ascendance/gawkie/) |
| `[x]` | **Mimiphyta** | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/mimiphyta/`](endemic_life/mh_wilds_ascendance/mimiphyta/) |
| `[x]` | **Downy Crake** *(Rare)* | Iceshard Cliffs / Wyveria | [`endemic_life/mh_wilds_ascendance/downy_crake/`](endemic_life/mh_wilds_ascendance/downy_crake/) |
| `[x]` | **Florashell Crab**, **Crudeshell Crab**, **Curioshell Crab** *(3/3)* | Forest / Basin / Plains | [`endemic_life/mh_wilds_ascendance/florashell_crab/`](endemic_life/mh_wilds_ascendance/florashell_crab/) |
| `[x]` | **Nu Yaya** *(Rare)* | Oilwell Basin | [`endemic_life/mh_wilds_ascendance/nu_yaya/`](endemic_life/mh_wilds_ascendance/nu_yaya/) |
| `[x]` | **Vigorwasp**, **Giant Vigorwasp**, **Purewasp** *(3/3)* | All Biomes | [`endemic_life/mh_wilds_ascendance/vigorwasp/`](endemic_life/mh_wilds_ascendance/vigorwasp/) |
| `[x]` | **Paratoad**, **Nitrotoad**, **Sleeptoad** *(3/3)* | All Biomes | [`endemic_life/mh_wilds_ascendance/paratoad/`](endemic_life/mh_wilds_ascendance/paratoad/) |
| `[x]` | **Heatmantle Bug**, **Chillmantle Bug**, **Vigormantle Bug** *(3/3)* | Cliffs / Basin / Plains | [`endemic_life/mh_wilds_ascendance/mantle_bug/`](endemic_life/mh_wilds_ascendance/mantle_bug/) |
| `[x]` | **Flashfly**, **Omenfly** | All Biomes | [`endemic_life/mh_wilds_ascendance/flashfly_omenfly/`](endemic_life/mh_wilds_ascendance/flashfly_omenfly/) |
| `[x]` | **Dung Beetle**, **Bomb Beetle**, **Rime Beetle** *(3/3)* | Plains / Basin / Cliffs | [`endemic_life/mh_wilds_ascendance/dung_beetle/`](endemic_life/mh_wilds_ascendance/dung_beetle/) |
| `[x]` | **Hercudrome**, **Gold Hercudrome**, **Prism Hercudrome** *(3/3)* | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/hercudrome/`](endemic_life/mh_wilds_ascendance/hercudrome/) |
| `[x]` | **Emperor Hopper**, **Tyrant Hopper** | Windward Plains | [`endemic_life/mh_wilds_ascendance/emperor_hopper/`](endemic_life/mh_wilds_ascendance/emperor_hopper/) |
| `[x]` | **Quatreflies**, **Petalfly** *(Ascendance)* | Plains / Skybound Eyrie | [`endemic_life/mh_wilds_ascendance/quatreflies/`](endemic_life/mh_wilds_ascendance/quatreflies/) |
| `[x]` | **Pallbug** | Oilwell Basin | [`endemic_life/mh_wilds_ascendance/pallbug/`](endemic_life/mh_wilds_ascendance/pallbug/) |
| `[x]` | **Gloom Gekko**, **Smokeshroud Gekko** | Basin / Scarlet Forest | [`endemic_life/mh_wilds_ascendance/gloom_gekko/`](endemic_life/mh_wilds_ascendance/gloom_gekko/) |
| `[x]` | **Scalebat**, **Gold Scalebat** | Caves / Basin | [`endemic_life/mh_wilds_ascendance/scalebat/`](endemic_life/mh_wilds_ascendance/scalebat/) |
| `[x]` | **Vaporonid** | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/vaporonid/`](endemic_life/mh_wilds_ascendance/vaporonid/) |
| `[x]` | **Starduster** | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/starduster/`](endemic_life/mh_wilds_ascendance/starduster/) |
| `[x]` | **Pillopod**, **Gillopod** | Ruins of Wyveria / Cliffs | [`endemic_life/mh_wilds_ascendance/pillopod/`](endemic_life/mh_wilds_ascendance/pillopod/) |
| `[x]` | **Landlight Shrimp**, **Pink Landlight Shrimp** | Plains / Oilwell Basin | [`endemic_life/mh_wilds_ascendance/landlight_shrimp/`](endemic_life/mh_wilds_ascendance/landlight_shrimp/) |
| `[x]` | **Sparklerjelly**, **Peony Sparklerjelly** *(Rare)* | Oilwell Basin | [`endemic_life/mh_wilds_ascendance/sparklerjelly/`](endemic_life/mh_wilds_ascendance/sparklerjelly/) |
| `[ ]` | **Jewel Scarab**, **Regal Jewel Scarab** *(Rare)* | Scarlet Forest | *Remaining iridescent canopy beetles* |
| `[ ]` | **Solanaria** | Ruins of Wyveria | *Remaining luminous Wyveria fauna* |
| `[ ]` | **Xu Yo** *(Rare)* | Ruins of Wyveria / Cliffs | *Remaining rare juvenile cephalopod endemic* |
| `[ ]` | **Dark Hornet**, **Goldbug**, **Leaflugger Ant**, **Myriads** | Scarlet Forest | *Remaining canopy swarm arthropods* |
| `[ ]` | **Wedge Beetle**, **Wiggly Litchi**, **Flashbug**, **Thunderbug**, **Bitterbug**, **Godbug** | All Biomes | *Remaining utility / gathering field bugs* |

#### Aquatic Life & Fish (`Wilds` — `20` Field Guide Species)
| Status | Species | Biome / Notes | Repo Location |
|---|---|---|---|
| `[x]` | **Virid Bowfin**, **Gravid Bowfin** | Plains / Forest | [`endemic_life/mh_wilds_ascendance/bowfin/`](endemic_life/mh_wilds_ascendance/bowfin/) |
| `[x]` | **Sushifish**, **Whetfish**, **Goldenfish**, **Bomb Arowana** | Multiple Biomes | [`endemic_life/mh_wilds_ascendance/sushifish/`](endemic_life/mh_wilds_ascendance/sushifish/) |
| `[x]` | **Petricanths** *(Rare)* | Scarlet Forest (Plenty/Night) | [`endemic_life/mh_wilds_ascendance/petricanths/`](endemic_life/mh_wilds_ascendance/petricanths/) |
| `[x]` | **Blink Angler** | Oilwell Basin / Caves | [`endemic_life/mh_wilds_ascendance/blink_angler/`](endemic_life/mh_wilds_ascendance/blink_angler/) |
| `[x]` | **Freezer Speartuna** *(Whopper)* | Scarlet Forest | [`endemic_life/mh_wilds_ascendance/speartuna/`](endemic_life/mh_wilds_ascendance/speartuna/) |
| `[x]` | **Goliath Squid** *(Ultra-Rare Whopper)* | Scarlet Forest (Plenty/Night) | [`endemic_life/mh_wilds_ascendance/goliath_squid/`](endemic_life/mh_wilds_ascendance/goliath_squid/) |
| `[x]` | **Gajau** *(Whopper / Small Monster)* | Scarlet Forest | [`small_monsters/piscine_wyverns/gajau/`](small_monsters/piscine_wyverns/gajau/) |
| `[ ]` | **Escunite**, **Grand Escunite** | Scarlet Forest (Night) | *Remaining nautilus cephalopods* |
| `[ ]` | **Blind Perch**, **Scarlet Joyperch** | Caves / Scarlet Forest | *Remaining cave & forest perch* |
| `[ ]` | **Great Trevally**, **Gastronome Tuna** *(Whoppers)* | Scarlet Forest | *Remaining whopper pelagic fish* |
| `[ ]` | **Platinumfish**, **Goldenfry**, **Burst Arowana**, **Gunpowderfish**, **Glass Parexus** | Multiple Biomes | *Remaining small fishing species* |

#### *Monster Hunter Wilds: Ascendance* Reveals (`2027` Master Rank Expansion — Skybound Eyrie)
| Status | Species | Role / Official Reveal Notes | Repo Location |
|---|---|---|---|
| `[x]` | **Curlmot** *(コマリモット)* | Rolling golden dandelion puffball marsupial (`TGS 2026`) | [`endemic_life/mh_wilds_ascendance/curlmot/`](endemic_life/mh_wilds_ascendance/curlmot/) |
| `[x]` | **Myenmao** *(ミェンマオ)* | Snowy cloud-smoke Wingdrake of the Skybound Eyrie (`TGS 2026`) | [`endemic_life/mh_wilds_ascendance/myenmao/`](endemic_life/mh_wilds_ascendance/myenmao/) |
| `[x]` | **Gandron** *(ガンロン)* | Throwable ore-covered crystal-spire Amphibian (`TGS 2026`) | [`endemic_life/mh_wilds_ascendance/gandron/`](endemic_life/mh_wilds_ascendance/gandron/) |
| `[x]` | **Khezu Whelp** *(フルフルベビー)* | Juvenile eyeless larval Khezu (`TGS 2026`) | [`endemic_life/mh_wilds_ascendance/khezu_whelp/`](endemic_life/mh_wilds_ascendance/khezu_whelp/) |
| `[x]` | **Petalfly** | Atmospheric Skybound Eyrie petal-winged flyer | [`endemic_life/mh_wilds_ascendance/quatreflies/`](endemic_life/mh_wilds_ascendance/quatreflies/) (`petalfly.bbmodel`) |
| `[x]` | **Gillopod** | Ruins / high-altitude segmented crawler | [`endemic_life/mh_wilds_ascendance/pillopod/`](endemic_life/mh_wilds_ascendance/pillopod/) (`gillopod.bbmodel`) |
| `[ ]` | **Additional Skybound Eyrie Endemic Life** | *To be cataloged as Capcom reveals the full Ascendance field guide* | *Pending official release* |
