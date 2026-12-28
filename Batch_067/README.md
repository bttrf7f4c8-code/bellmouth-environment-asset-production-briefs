# Batch_067 - Lore, ruins and old infrastructure: by the sea, in the wood, and looked after

Catalog rows **ORRA-1941 to 1960** (variant V4, weathered coastal ruin), **ORRA-2441 to 2460** (V5, overgrown shaded ruin) and **ORRA-2941 to 2960** (V6, repaired or protected archaeological feature):
60 assets, 63 meshes. They extend the ruins of Batch_017 (`ORRA-0441` to `0460`) and Batch_041.

**None is an older ruin with a new coat.** The three groups show the same twenty things in three different fates:
* **V4, by the sea:** salt eats stone in honeycombs, sand climbs in, shingle grinds the foot away, iron runs and copper blows off. Barnacles and weed stop at a tide line.
* **V5, in the wood:** roots lift and hold, ivy climbs from the ground, moss fills what was cut, trees grow where people lived.
* **V6, looked after:** somebody props, joins, covers and numbers. **New parts can always be told from old ones:** pale stone, fresh wood, plain filling set back a little, green iron.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## No story is told here
* The catalog asks for a Brotherhood plaque, a sky mosaic, a memorial and an inscription without fixing what they mean. **The signs are abstract drawings made for these files. They are proposals, not canon.** The characters have no sound, no meaning and no key. The figures show nobody in particular.
* `1941`, `2441` and `2941` carry the open sign of `ORRA-0441`, `1942`, `2442` and `2942` the sky picture of `ORRA-0442`. If you change those, change these too.
* Who looks after the V6 pieces is left open. No badge, no name, no date.

## Three fates at a glance
| Row | By the sea (V4) | In the wood (V5) | Looked after (V6) |
|---|---|---|---|
| 41 Plaque | cut into a beach boulder | in an ivy wall | four pieces in an iron cradle |
| 42 Mosaic | curved niche, foot washed out | floor split by a root | panels hung on a stand |
| 43 Meridian pillar | hollowed out, leaning, on a reef | clasped by a birch | set up again with iron bands |
| 44 Observation shelter | half in a dune | green dome of moss | new top courses and a lead cap |
| 45 House shell | at the edge of a cliff | with a birch inside | shored and capped |
| 46 Rubble | rolled by the tide; undercut stump | moss mound; rooted stump | sorted stacks; capped stump |
| 47 Arch | tide gate, crown fallen | whole, green gate | being closed on a centre |
| 48 Collectors | eaten by salt | under brambles | working again, with tank |
| 49 Instrument | compass housing on a pier | ferns in the tube | in a glass house |
| 50 Underground entrance | steps up from the shingle | in a mossy bank | cleared, propped and gated |
| 51 Statue | on a shingle bank | a colossal open hand | standing on an armature |
| 52 Survey marker | sea post with water scale | cairn in the moss | point under a red ball |
| 53 Dome | skeleton on a headland | oak through the ribs | half new copper, half canvas |
| 54 Signal tower | bare iron frame | ivy tower without cabin | behind scaffolding |
| 55 Sealed door | round hatch in the cliff | held by roots | new seals and a grille |
| 56 Inscription | split standing stone | moss in the letters | sloping table with a glass lid |
| 57 Relics | sherds in the weed line | jar burst by a seedling | jar put together again |
| 58 Memorial stair | ends in the shingle | heaved by roots | timber steps over the old ones |
| 59 Annex | timber hut, half gone | glasshouse wing | boarded and braced |
| 60 Foundation | cut open by the cliff | plan in the forest floor | dig under a light roof |

## Rules for these ruins
* **One stone for all:** `M_BM_OldLimestone`, with one tint for new stone (`_Renewed`). The vertex colour drives moss (G), dirt (B) and damp (R).
* **What you can enter:** the shelters `1944`, `2444` and `2944`, the houses `1945`, `2445` and `2945`, the domes `1953`, `2453` and `2953`, the tunnels `2450` and `2950`, the measuring houses `1959` and `2459`, the plan in the forest `2460`; under the arches `1947`, `2447` and `2947` and up the stairs `1958`, `2458` and `2958`. The sea entrance `1950` only crouched: the grille leaves 1.17 m.
* **What stays closed:** doors `1955`, `2455`, `2955`, house `2959`, tower base `2954`, tower `2454`.
* **Raw backs:** `1950`, `1955`, `1960`, `2450`, `2455` and `2950` belong into a bank or a cliff. `1945` needs a terrain step of 1.7 m.
* The slits of `1944`, `2444` and `2944` look along +X, the direction of the low sun in the previews. Turn them to the sun of the map.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1941_ReliefPlaque_HoneycombedBoulder | primary | 3.59 x 3.16 x 1.76 | one-off | 166,534 | 2 | centre on the ground; the sign faces -Y (Unreal: +Y) |
| ORRA-1942_SkyMosaic_CurvedNiche | primary | 4.76 x 4.3 x 3.24 | one-off | 150,972 | 7 | centre of the niche floor at ground level; it opens to -Y (Unreal: +Y) |
| ORRA-1943_MeridianPillar_WindScoured | primary | 3.96 x 3.25 x 3.47 | one-off | 102,124 | 3 | centre of the rock at the level of the beach |
| ORRA-1944_ObservationShelter_DuneHalf | primary | 8.5 x 7.7 x 3.34 | one-off | 155,420 | 26 | centre of the former round floor; the open side looks along +X at the low sun |
| ORRA-1945_HouseShell_CliffEdge | primary | 7.7 x 6.74 x 6.08 | one-off | 241,924 | 14 | centre of the plan at floor level; the lost wall was at +X |
| ORRA-1946_RubbleKit_TideRolled | primary | 4.81 x 2.63 x 0.88 | one-off | 47,520 | 1 | centre on the ground |
| ORRA-1946_RubbleKit_UndercutStump | companion | 3.19 x 2.46 x 1.63 | one-off | 40,240 | 3 | centre at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-1947_BrokenArch_TideGate | primary | 6.99 x 3.53 x 4.02 | one-off | 121,260 | 11 | middle of the passage at the level of the shingle; the channel runs along Y |
| ORRA-1948_SolarCollector_SaltEaten | primary | 5.47 x 4.58 x 2.12 | one-off | 32,600 | 3 | centre at ground level; the collectors face -Y (Unreal: +Y) |
| ORRA-1949_InstrumentCasing_GreenBinnacle | primary | 1.99 x 2.15 x 2.04 | one-off | 23,328 | 5 | centre of the pier at ground level; the open hood looks along +X |
| ORRA-1950_UndergroundEntrance_SeaSteps | primary | 6.86 x 4.89 x 3.5 | one-off | 152,826 | 17 | middle of the opening at the level of the beach, on the back plane of the front wall; the front faces -Y (Unreal: +Y) |
| ORRA-1951_FallenStatue_ShingleBed | primary | 4.58 x 3.08 x 1.21 | one-off | 75,588 | 2 | centre on the ground |
| ORRA-1952_SurveyMarker_SeaPost | primary | 2.72 x 2.75 x 2.52 | one-off | 105,178 | 2 | centre of the reef at the level of the beach; the scale faces -Y (Unreal: +Y) |
| ORRA-1953_ObservatoryDome_SkeletonOnPoint | primary | 7.03 x 6.95 x 3.93 | one-off | 131,312 | 30 | centre of the round floor; the slit looks along +X at the low sun |
| ORRA-1954_SignalTower_BareFrame | primary | 4.94 x 4.3 x 6.85 | one-off | 73,652 | 10 | centre between the legs at ground level; the open side faces -Y (Unreal: +Y) |
| ORRA-1955_SealedArchiveDoor_RoundHatch | primary | 5.83 x 3.6 x 3.08 | one-off | 108,996 | 5 | foot of the hatch at the level of the beach, 0.1 m in front of the bronze; the front faces -Y (Unreal: +Y) |
| ORRA-1956_GlyphPanel_SplitStele | primary | 3.47 x 2.42 x 2.18 | one-off | 130,572 | 3 | centre on the ground; the writing faces -Y (Unreal: +Y) |
| ORRA-1957_RelicFragments_BeachSherds | primary | 1.79 x 1.39 x 0.47 | one-off | 24,312 | 1 | centre on the ground |
| ORRA-1958_MemorialStair_ToTheSea | primary | 5.13 x 5.77 x 2.07 | one-off | 226,148 | 10 | middle of the upper end at beach level; the top step is 1.28 m higher, the stair comes down towards -Y (Unreal: +Y) |
| ORRA-1959_ResearchAnnex_SaltShell | primary | 8.3 x 5.98 x 4.31 | one-off | 180,932 | 11 | centre of the hut at ground level; the door side faces -Y (Unreal: +Y) |
| ORRA-1960_BuriedFoundation_CliffSection | primary | 5.54 x 4.26 x 2.44 | one-off | 133,040 | 3 | middle of the cliff foot; the section faces -Y (Unreal: +Y) |
| ORRA-2441_ReliefPlaque_IvyWall | primary | 4.01 x 2.74 x 2.29 | one-off | 151,672 | 3 | centre at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-2442_SkyMosaic_RootSplit | primary | 4.53 x 4.27 x 0.82 | one-off | 98,091 | 2 | centre of the floor, on the ground |
| ORRA-2443_MeridianPillar_RootClasp | primary | 3.44 x 3.08 x 5.14 | one-off | 80,188 | 4 | centre of the steps on the ground |
| ORRA-2444_ObservationShelter_MossDome | primary | 6.71 x 5.72 x 3.99 | one-off | 356,603 | 29 | centre of the round floor; the open side looks along +X at the low sun |
| ORRA-2445_HouseShell_TreeInside | primary | 7.82 x 6.08 x 6.73 | one-off | 353,064 | 14 | centre of the plan at ground level; the doorway is in the front, which faces -Y (Unreal: +Y) |
| ORRA-2446_RubbleKit_MossMound | primary | 4.03 x 3.31 x 2.61 | one-off | 56,828 | 1 | centre on the ground |
| ORRA-2446_RubbleKit_RootedStump | companion | 3.23 x 2.37 x 1.57 | one-off | 44,584 | 3 | centre at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-2447_BrokenArch_IvyGate | primary | 5.57 x 3.2 x 4.19 | one-off | 188,868 | 9 | middle of the passage at ground level; the passage runs along Y |
| ORRA-2448_SolarCollector_BrambleFrame | primary | 5.08 x 4.15 x 2.41 | one-off | 102,177 | 2 | centre at ground level; the collectors face -Y (Unreal: +Y) |
| ORRA-2449_InstrumentCasing_FernNest | primary | 3.03 x 3.53 x 2.68 | one-off | 61,786 | 4 | centre of the pier at ground level; the open end looks up along +X |
| ORRA-2450_UndergroundEntrance_HillPortal | primary | 7.8 x 6.65 x 3.69 | one-off | 261,347 | 20 | middle of the opening at ground level, on the back plane of the front wall; the front faces -Y (Unreal: +Y) |
| ORRA-2451_FallenStatue_OpenHand | primary | 4.06 x 2.93 x 0.75 | one-off | 60,787 | 1 | centre on the ground |
| ORRA-2452_SurveyMarker_MossCone | primary | 3.23 x 3.55 x 1.83 | one-off | 101,215 | 2 | centre on the ground |
| ORRA-2453_ObservatoryDome_TreeThroughRibs | primary | 8.03 x 7.59 x 6.53 | one-off | 371,753 | 29 | centre of the round floor; the slit looks along +X at the low sun |
| ORRA-2454_SignalTower_IvyTower | primary | 5.89 x 7.04 x 7.51 | one-off | 424,150 | 11 | centre of the tower at ground level; the door side faces -Y (Unreal: +Y) |
| ORRA-2455_SealedArchiveDoor_RootBound | primary | 6 x 4.84 x 5.45 | one-off | 241,495 | 10 | middle of the door at ground level, on the back plane of the wall; the front faces -Y (Unreal: +Y) |
| ORRA-2456_GlyphPanel_MossLetters | primary | 3.42 x 2.92 x 0.62 | one-off | 161,197 | 1 | centre on the ground |
| ORRA-2457_RelicFragments_RootPot | primary | 1.59 x 1.55 x 1.51 | one-off | 31,358 | 1 | centre on the ground |
| ORRA-2458_MemorialStair_RootHeaved | primary | 6.93 x 5.35 x 6.22 | one-off | 265,669 | 10 | middle of the upper end at ground level; the top step is 1.12 m higher, the stair comes down towards -Y (Unreal: +Y) |
| ORRA-2459_ResearchAnnex_GlasshouseWing | primary | 6.87 x 4.79 x 4.39 | one-off | 268,255 | 11 | middle of the back wall at ground level; the glass front faces -Y (Unreal: +Y) |
| ORRA-2460_BuriedFoundation_ForestFloor | primary | 8.36 x 6.33 x 6.08 | one-off | 179,548 | 12 | centre of the plan at ground level; the entrance is in the front, which faces -Y (Unreal: +Y) |
| ORRA-2941_ReliefPlaque_PinnedPieces | primary | 2.08 x 1.78 x 1.87 | one-off | 81,274 | 7 | centre at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-2942_SkyMosaic_LiftedPanels | primary | 4.18 x 2.38 x 3.03 | one-off | 119,112 | 8 | middle of the stand at ground level; the picture faces -Y (Unreal: +Y) |
| ORRA-2943_MeridianPillar_BandedUpright | primary | 2.98 x 2.98 x 3.28 | one-off | 86,136 | 17 | centre of the steps on the ground |
| ORRA-2944_ObservationShelter_TimberCap | primary | 5.91 x 5.91 x 4.14 | one-off | 201,248 | 23 | centre of the round floor; the open side looks along +X at the low sun |
| ORRA-2945_HouseShell_ShoredWalls | primary | 9.94 x 8.18 x 4.15 | one-off | 247,228 | 19 | centre of the plan at ground level; the doorway is in the front, which faces -Y (Unreal: +Y) |
| ORRA-2946_RubbleKit_SortedStacks | primary | 3.98 x 2.38 x 0.99 | one-off | 76,864 | 5 | centre of the gravel bed on the ground; the open side looks along +X at the low sun |
| ORRA-2946_RubbleKit_ConsolidatedStump | companion | 2.78 x 1.32 x 1.65 | one-off | 20,216 | 3 | centre of the stump on the ground; the open side looks along +X at the low sun |
| ORRA-2947_BrokenArch_CentredRing | primary | 8.02 x 4.93 x 4.63 | one-off | 120,336 | 16 | middle of the passage at ground level |
| ORRA-2948_SolarCollector_RestoredBay | primary | 4.18 x 2.68 x 3.15 | one-off | 51,750 | 6 | middle of the stand on the ground; the panels face -Y (Unreal: +Y) |
| ORRA-2949_InstrumentCasing_UnderGlass | primary | 3.55 x 3.48 x 3.65 | one-off | 54,260 | 9 | centre of the house on the ground; the door is in the bay that faces -Y (Unreal: +Y) |
| ORRA-2950_UndergroundEntrance_GatedPortal | primary | 6.57 x 7.56 x 3.67 | one-off | 231,436 | 18 | middle of the gate at ground level, on the back of the front wall; the front faces -Y (Unreal: +Y), the passage runs to +Y (Unreal: -Y) |
| ORRA-2951_FallenStatue_Armature | primary | 2.98 x 2.78 x 2.52 | one-off | 102,128 | 9 | middle of the plinth on the ground; the figure looks towards -Y (Unreal: +Y) |
| ORRA-2952_SurveyMarker_RailedPoint | primary | 3.53 x 3.45 x 3.16 | one-off | 56,312 | 12 | centre of the stone on the ground |
| ORRA-2953_ObservatoryDome_CanvasCover | primary | 9.65 x 9.45 x 5.13 | one-off | 340,444 | 32 | centre of the round floor on the ground; the doorway faces -Y (Unreal: +Y) |
| ORRA-2954_SignalTower_Scaffolded | primary | 9.72 x 8.57 x 8.05 | one-off | 344,212 | 22 | centre of the stone base on the ground; the front with the scaffold faces -Y (Unreal: +Y) |
| ORRA-2955_SealedArchiveDoor_NewSeals | primary | 3.08 x 1.81 x 2.99 | one-off | 72,316 | 7 | centre of the back on the wall plane y = 0, at ground level; the front faces -Y (Unreal: +Y) |
| ORRA-2956_GlyphPanel_TableBed | primary | 2.38 x 1.98 x 2.13 | one-off | 77,008 | 3 | on the ground under the middle of the table; the low edge faces -Y (Unreal: +Y) |
| ORRA-2957_RelicFragments_MendedJar | primary | 1.04 x 0.66 x 0.58 | one-off | 39,752 | 3 | centre of the underside; stands on a table |
| ORRA-2958_MemorialStair_TimberOverlay | primary | 3.81 x 4.19 x 2.11 | one-off | 151,530 | 8 | top edge of the stair, centre, at the lower ground level; you climb towards +Y (Unreal: -Y) |
| ORRA-2959_ResearchAnnex_BoardedAndBraced | primary | 10.29 x 7.46 x 4.53 | one-off | 380,578 | 6 | centre of the house on the ground; the front with the door faces -Y (Unreal: +Y) |
| ORRA-2960_BuriedFoundation_CoveredTrench | primary | 7.43 x 6.03 x 3.56 | one-off | 96,522 | 13 | centre of the dig at the level of the ground around it |

### Notes per asset

* **ORRA-1941_ReliefPlaque_HoneycombedBoulder**: Two open rings above a level line, cut straight into a boulder on the beach. Salt has eaten a honeycomb into the left side and has reached the first ring. The sign is the abstract drawing of ORRA-0441: a proposal, not canon.
* **ORRA-1942_SkyMosaic_CurvedNiche**: Concave wall of a sky niche with the picture of ORRA-0442 bent round it. Spray and blown sand have taken the foot of the picture and its seaward edge: bedding lime and bare stones show. Loose stones lie in the drift.
* **ORRA-1943_MeridianPillar_WindScoured**: Square meridian pillar that still stands, leaning, on a wave-cut rock. The weather side is hollowed out along the beds; of the metal strips only green stumps are left. A rock pool, barnacles and weed at its foot.
* **ORRA-1944_ObservationShelter_DuneHalf**: Round sight hut, half drowned in a dune: the seaward third has been washed out, sand has climbed over the back and runs in through it. The table with the brass line still stands. You can walk in from the sea side and through the door.
* **ORRA-1945_HouseShell_CliffEdge**: Stone house at the edge of a low cliff. The seaward wall has gone down, floor slabs, footing and joists end over the drop. The rock face reaches 1.7 m below the floor: set the piece on a terrain step of that height.
* **ORRA-1946_RubbleKit_TideRolled**: Heap of wall stones that the tide has rolled round, for the foot of a sea wall. Two blocks still show a dressed edge. Barnacles and weed up to 0.4 m.
* **ORRA-1946_RubbleKit_UndercutStump**: Companion of the rolled heap: stump of a wall, 1.5 m high, whose foot the shingle has ground hollow.
* **ORRA-1947_BrokenArch_TideGate**: Arch over a tide channel, 2.6 m clear between the piers. Waves have cut both piers to a waist and the crown has fallen; the lower half of one gate leaf still hangs on its pin.
* **ORRA-1948_SolarCollector_SaltEaten**: Stand for two water collectors after years in salt spray: one panel hangs on, the other has folded down over its hinges onto the sand. The copper pipes are torn off, weed hangs from the frame.
* **ORRA-1949_InstrumentCasing_GreenBinnacle**: Iron housing of a compass-like instrument on an octagonal stone pier. The door is open, the brass rings inside are empty, and one of the two iron side balls has gone.
* **ORRA-1950_UndergroundEntrance_SeaSteps**: Low arched mouth in a sea wall, 1.44 m wide, with three slimy steps up from the shingle. A rusted sluice grille has stuck half way, 1.17 to 1.41 m above the floor: you have to crouch. Behind it there is about 1 m of free floor before the fall of stones that closes the passage.
* **ORRA-1951_FallenStatue_ShingleBed**: Upper part of a robed figure, larger than life, on a bank of shingle. The sea has licked face and folds almost flat. It shows nobody in particular.
* **ORRA-1952_SurveyMarker_SeaPost**: Eight-sided survey post on a reef between the tide marks, with iron bands, a mooring ring, a bronze mark on top and a water scale: a line every 10 cm, a long one every 50 cm, without figures.
* **ORRA-1953_ObservatoryDome_SkeletonOnPoint**: Small observatory on an open headland. The copper has blown off but for four sheets, a third of the wall has gone and the ring beam sags there; twelve of sixteen ribs still stand.
* **ORRA-1954_SignalTower_BareFrame**: Signal cabin on four iron lattice legs, 6.8 m high with its post. The wind has taken half of the boards and the roof. The lower rungs of the ladder are missing: it cannot be climbed.
* **ORRA-1955_SealedArchiveDoor_RoundHatch**: Round bronze hatch, 1.7 m across, in a dressed ring in the cliff. Three iron dogs hold it and the hand wheel has rusted fast. The motif is a meridian line, three rings and a low sun: an abstract drawing, not canon. Scenery: it does not open.
* **ORRA-1956_GlyphPanel_SplitStele**: Standing stone, 1.9 m high, that frost and salt have split from top to bottom; the right half leans away. The characters are invented for this file and have no meaning.
* **ORRA-1957_RelicFragments_BeachSherds**: Sherds of painted jars in a line of weed on the sand: half a jar with barnacles, a neck and 21 pieces with worn edges.
* **ORRA-1958_MemorialStair_ToTheSea**: Eight worn steps between carved cheek walls that end in the shingle. The sea has taken the right wall and half of the lowest step; the stone ball lies on the beach.
* **ORRA-1959_ResearchAnnex_SaltShell**: Timber measuring hut, 4.6 x 3.1 m, on stone piers. Half of the boards and most of the roof sheets have gone; two sheets lie outside. Beside it leans a louvred box for thermometers.
* **ORRA-1960_BuriedFoundation_CliffSection**: Edge of a low cliff, 2.1 m high, that cuts through an old building: two walls on footings, a paved floor between them and a clay drain stick out of the layers.
* **ORRA-2441_ReliefPlaque_IvyWall**: Piece of a wall in the wood, 2.9 m long and up to 2.2 m high, with the plaque set into it. Ivy has covered both sides and keeps clear of the carved stone only. The sign is the abstract drawing of ORRA-0441: a proposal, not canon.
* **ORRA-2442_SkyMosaic_RootSplit**: Sky picture of ORRA-0442, laid as a floor. A root as thick as a leg has lifted it in the middle and split it into two tilted plates; loose tiles lie along the crack. An outdoor floor, up to 0.24 m high: walk round it.
* **ORRA-2443_MeridianPillar_RootClasp**: Broken meridian pillar, 2 m high, in the grip of a young birch that has sprouted on its top. Six roots run down the shaft to the ground.
* **ORRA-2444_ObservationShelter_MossDome**: The round sight hut with its roof whole: a green dome of moss and ferns. Creeper hangs over the door; the bench and the table with the brass line still stand inside. You can walk in through the creeper.
* **ORRA-2445_HouseShell_TreeInside**: Stone house, 5.6 x 4.4 m, without a roof. A birch, 6.5 m high, grows on the floor; ivy covers the gable. The hearth and one fallen beam are left. You can walk in through the front doorway.
* **ORRA-2446_RubbleKit_MossMound**: Old rubble heap that has turned into a mound of moss, with a birch sapling, ferns and grass on it.
* **ORRA-2446_RubbleKit_RootedStump**: Companion of the mound: stump of a wall, 1.25 m high, with tree roots over its shoulder.
* **ORRA-2447_BrokenArch_IvyGate**: Whole arch, 2.4 m clear, that has become a green gate: ivy on both piers and a curtain of creeper in the opening, lowest at 1.3 m on the left.
* **ORRA-2448_SolarCollector_BrambleFrame**: Stand for two water collectors, claimed by brambles: canes arch over it and grow through the empty right-hand frame. One pane is whole. The thorns are drawn in the leaf texture only.
* **ORRA-2449_InstrumentCasing_FernNest**: Copper housing of a sky instrument on its iron fork. Leaf mould has filled the open tube, ferns and moss grow out of it. The hatch lies in the grass.
* **ORRA-2450_UndergroundEntrance_HillPortal**: Arched mouth, 1.64 m wide and 2.1 m high, in a mossy bank, with a trickle of water running out. The passage ends after about 1.5 m under a fall of stones.
* **ORRA-2451_FallenStatue_OpenHand**: Right hand of a colossal statue, broken off at the wrist, palm up on the forest floor. Rain water stands in the palm; one finger has lost its two last joints. It belongs to nobody in particular.
* **ORRA-2452_SurveyMarker_MossCone**: Survey cairn, 1.6 m high, laid without mortar, with a bronze disc and eight direction lines on the cap stone. A wooden finder post stands beside it.
* **ORRA-2453_ObservatoryDome_TreeThroughRibs**: Small observatory whose dome has become a trellis: a young oak grows on the floor and leans out through the slit, creeper climbs the ribs. Half of the copper is left at the back. You can walk in through the door.
* **ORRA-2454_SignalTower_IvyTower**: Square stone tower, 5.3 m high, that has lost cabin, gallery and roof. Stone brackets and four rotten joists show where the gallery was; ivy covers all four sides and hangs over the door. One arm still hangs on the post.
* **ORRA-2455_SealedArchiveDoor_RootBound**: Two stone leaves in a wall under a bank. The roots of a dead oak run down over them and hold them shut. Two open rings above a line in low relief: an abstract drawing, not canon. Scenery: it does not open.
* **ORRA-2456_GlyphPanel_MossLetters**: Slab of writing, 1.96 x 1.24 m, on its back on the forest floor. Moss has filled the cut characters, so that they stand out in green. The characters are invented for this file and have no meaning.
* **ORRA-2457_RelicFragments_RootPot**: Store jar, sunk in the ground up to its belly. A birch seedling has grown in it and the roots have burst the front; seven sherds lie around.
* **ORRA-2458_MemorialStair_RootHeaved**: Seven steps between carved cheek walls under an oak. Roots cross the flight and have lifted single steps by up to 36 mm: still to be walked, but with care. The right cheek has broken off.
* **ORRA-2459_ResearchAnnex_GlasshouseWing**: Lean-to glasshouse of the annex, 4.8 x 2.4 m, green iron on a low wall. Two rafters are broken, about half of the panes are left. A birch grows out through the roof, the plants from the bench have moved to the floor. You can walk in through the gap of the front door and through the door in the back wall.
* **ORRA-2460_BuriedFoundation_ForestFloor**: Plan of a house, 5.8 x 3.8 m, in mossy wall stumps up to 0.6 m high: three rooms, two thresholds, paving, a stone basin full of rain and the foot of a column. A birch stands in the largest room.
* **ORRA-2941_ReliefPlaque_PinnedPieces**: The plaque of ORRA-0441, put together again from four pieces in an iron cradle. The missing middle is filled with plain lime, a little lower and paler; small brass discs with one to four dots number the pieces. The sign is an abstract drawing: a proposal, not canon.
* **ORRA-2942_SkyMosaic_LiftedPanels**: The sky picture of ORRA-0442, cut into four panels and hung on a timber stand under a small slate roof. Three hang, the fourth still leans on its crate. Losses are filled with plain mortar.
* **ORRA-2943_MeridianPillar_BandedUpright**: The meridian pillar, set up again, 3.1 m high: one drum and two steps are new, pale stone; three collars of flat iron hold the joints. A low iron rail with a gap at the front.
* **ORRA-2944_ObservationShelter_TimberCap**: The round sight hut with new upper courses and a flat lead cone on a timber ring, raised 0.4 m above the wall so that air gets through. A grille gate stands open. You can walk in.
* **ORRA-2945_HouseShell_ShoredWalls**: The stone house, 5.6 x 4.4 m, made safe: five raking shores, lime capping on the wall tops, a new lintel and a strutted window. Six new stones lie ready. You can walk in.
* **ORRA-2946_RubbleKit_SortedStacks**: Stones of a fallen wall, sorted on bearers: twelve squared stones in three layers, seven arch stones in their order, a length of cornice, a crate of small pieces and three new stones. Brass discs with one to seven dots give the order.
* **ORRA-2946_RubbleKit_ConsolidatedStump**: Wall stump, 2 m long, kept as it is: soft lime cap, six or more new stones where water got in, and a glass strip glued across the joints that breaks if the wall still moves.
* **ORRA-2947_BrokenArch_CentredRing**: The gate arch being closed again on a timber centre. Left half and left pier are old, the right half is new stone; the crown is still open and its keystone waits beside the pier. There is about 2.3 m of free width between the posts.
* **ORRA-2948_SolarCollector_RestoredBay**: Three water collectors working again on a new green stand, 52 degrees steep. The left panel keeps its old cleaned frame, the other two are new. Warm water rises into the copper tank above by itself; a tap gives it to a bucket.
* **ORRA-2949_InstrumentCasing_UnderGlass**: The empty housing of the sky instrument, 1 m long, on a new fork in an eight-sided house of green iron and glass, 2.24 m across and 3.6 m high. A turned wooden plug keeps dust out of the tube. The door stands a little open.
* **ORRA-2950_UndergroundEntrance_GatedPortal**: The old tunnel front, 6 m wide, cleared and made safe: one new lintel, four timber frames, a drain under iron gratings, a lead drip roof and a gate of flat iron. The passage is 1.8 m wide, 1.45 m between the frames, and ends after 4.9 m at a boarded wall, so you can walk in and add your own rooms behind it.
* **ORRA-2951_FallenStatue_Armature**: The cloaked figure standing again on a new step: four old pieces with narrow joints, held by an iron post and four padded bands behind it. The belt that was lost is filled with plain lime, set back 16 mm. A figure of nobody in particular, not a portrait.
* **ORRA-2952_SurveyMarker_RailedPoint**: A survey point in use: low stone with a bronze plate under a hinged cover, a green tripod beacon 3 m high with a red ball, a plumb bob on a chain and a low rail that is open at the front.
* **ORRA-2953_ObservatoryDome_CanvasCover**: The dome under repair: old green copper on the left, new brown sheets at the front, open ribs under tarred canvas on the right. Timber scaffold with a deck 2.2 m high, a ladder and hand rails. The doorway stays free, so you can walk in.
* **ORRA-2954_SignalTower_Scaffolded**: The signal tower being built up again: old stone base with new upper courses, a new timber cabin with glazed front windows, the back of the roof slated and the front half done. Scaffold with two decks at 2.3 and 4.1 m, two ladders, and a new mast with two arms, 7.9 m high. The base is closed; it is scenery, not a room.
* **ORRA-2955_SealedArchiveDoor_NewSeals**: The archive door kept shut on purpose: cleaned bronze panels, two red cords with lead seals across the joint, three new stones in the frame, a copper roof on brackets and a green iron grille in front with one leaf open. The seals carry three strokes and no emblem.
* **ORRA-2956_GlyphPanel_TableBed**: Writing panel put together again from four large pieces on a bed of sand; the lower left part is lost. The table slopes to the reader, a glass lid keeps rain and leaves off and stands propped open. Brass tags number the pieces. 1.54 m wide.
* **ORRA-2957_RelicFragments_MendedJar**: The painted jar put together again: its own sherds with pale plain filling where pieces are missing, standing in a ring of sand-filled canvas. Beside it a finds tray with six compartments: sherds, a bronze ring and pin, mosaic stones. Two sherds, a brush, a cup of filler and two numbered tags lie ready. All on one board, 1.04 x 0.66 m, to be set on a table.
* **ORRA-2958_MemorialStair_TimberOverlay**: The worn stair kept in use: one low timber step lies on each old step and carries the traffic, so that the hollowed stone is no longer walked on and stays visible at both sides. Iron rails with ball joints, lead on the cheek walls, and the upper left cheek rebuilt in new stone. Six steps, rise 0.16 m; the timber way is 1.48 m wide and ends 8 cm above the old top edge.
* **ORRA-2959_ResearchAnnex_BoardedAndBraced**: Small measuring house, 6.0 x 4.2 m, made safe until it is needed again: windows closed with new boards that leave a sight slot, a new green door with padlock, smooth patches in the old plaster, three raking shores, the left half of the roof slated, the right half under tarred canvas held by battens. 4.45 m to the ridge. The house is closed; it has no interior.
* **ORRA-2960_BuriedFoundation_CoveredTrench**: Footings in an open dig under a light roof of poles and tarred canvas: walls, floor and the stump of a column in a pit with cut earth sides, a plank way across the front, red measuring cords on iron pegs, a staff with 20 cm bands, bucket, sieve and spoil heap. The earth rises 0.46 m round the pit, so no hole has to be cut into the landscape.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_CopperPipe_SheetBrown | 0.5 | 512 px | 0.8 x 0.68 x 0.62, everywhere |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_OldRepair | 4.0 | 2048 px | 0.86 x 0.8 x 0.7, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_OldLimestone | 2.0 | 2048 px |  |
| M_BM_OldLimestone_Renewed | 2.0 | 2048 px | 1.36 x 1.27 x 1.13, everywhere |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaintedRelicWare | 0.9 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_Tarred | 1.0 | 1024 px | 0.17 x 0.16 x 0.155, everywhere |
| M_BM_SandDry | 1.0 | 1024 px |  |
| M_BM_SignPaintGreen | 1.0 | 1024 px |  |
| M_BM_SkyMosaic | 2.4 | 2048 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 52 passed clean, 11 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-2443_MeridianPillar_RootClasp: texel_density: M_BM_Moss: 2.07x the density its 1.0 m tile implies
* ORRA-2445_HouseShell_TreeInside: texel_density: M_BM_Moss: 2.05x the density its 1.0 m tile implies
* ORRA-2446_RubbleKit_RootedStump: texel_density: M_BM_Moss: 2.03x the density its 1.0 m tile implies
* ORRA-2456_GlyphPanel_MossLetters: degenerate_triangles: 2 of 161197 triangles have (near) zero area
* ORRA-2458_MemorialStair_RootHeaved: degenerate_triangles: 1 of 265669 triangles have (near) zero area
* ORRA-2941_ReliefPlaque_PinnedPieces: texel_density: M_BM_RopeFibre: 2.54x the density its 0.125 m tile implies
* ORRA-2942_SkyMosaic_LiftedPanels: texel_density: M_BM_LimePlaster_OldRepair: 2.04x the density its 4.0 m tile implies
* ORRA-2951_FallenStatue_Armature: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-2953_ObservatoryDome_CanvasCover: texel_density: M_BM_RopeFibre: 2.25x the density its 0.125 m tile implies
* ORRA-2954_SignalTower_Scaffolded: texel_density: M_BM_RopeFibre: 2.96x the density its 0.125 m tile implies
* ORRA-2960_BuriedFoundation_CoveredTrench: texel_density: M_BM_RopeFibre: 2.71x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## What goes together
| Place | Pieces |
|---|---|
| Beach below the old town | `1941`, `1946`, `1948`, `1951`, `1957`, `1958`, `1950`, `1947` |
| Headland | `1953`, `1949`, `1952`, `1954`, `1945`, `1959`, `1960` |
| Old farm in the wood | `2445`, `2446`, `2460`, `2457`, `2448` |
| Lost memorial place | `2447`, `2458`, `2451`, `2455`, `2456`, `2441`, `2442` |
| Meridian line in the hills | `2443`, `2444`, `2449`, `2452`, `2453`, `2454` |
| Site under care | `2945`, `2946`, `2960`, `2956`, `2957`, `2942`, `2941`, `2951` |
| Research site in use | `2959`, `2948`, `2949`, `2952`, `2953`, `2954`, `2944`, `2943` |

* **Before and after:** `2447` or `0447` can become `2947`, `0454` can become `2954`, `0457` can become `2957` when time passes in the game. The outlines are not the same; the change needs a cut or a walk away.
* **Repair signs to reuse:** the discs with dots, the red cords and the pale filling are the same in all V6 pieces, so that a player learns to read them.

## Materials to set up by hand
* **Glass** slots (`M_BM_PaneGlass` in `1948`, `2448`, `2459`, `2946`, `2948`, `2949`, `2954` and `2956`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** in the rock pool, in the stone hand, in the basin and in the runnel uses `M_BM_WaterFilm` or the project's own still-water material.
* **Leaves** (`M_BM_FoliageAtlas`, Opaque, two-sided; the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed) use the second UV set for wind, as in Batches 031 and 052.
* Slots ending in `_Renewed`, `_OldRepair`, `_Replaced`, `_Silver`, `_Tarred`, `_DeepGreen` and similar are tints of one texture set each. The exact colours are in the materials table above and, for all batches, in `MATERIAL_TINTS.csv` (`UNREAL_IMPORT.md`, 4d).

## Pictures
`previews/<name>.png` shows each piece on neutral ground, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. Ground, banks and sea in the `_assembly_*.png` pictures are stand-ins and not part of the delivery; plants and boulders in them come from other batches.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 63 files, no failure; 11 files carry a notice (texture finer or coarser than the nominal tile on a small part (9), degenerate triangles (2)). Results per piece are in `validation/`.
* **Direction of the faces:** all 63 meshes face outward (`validation/orientation_report.json`).
* **Walk test:** in 20 pieces a walking body (radius 0.36 m, height 1.92 m, step 0.45 m) reaches every place it should, both through the visible mesh and through the collision hulls. `1950` was tested on its own: a body 1.1 m high gets in, one 1.4 m high does not. Reports in `validation/walk_report.json`.

## Decision for the project
* **The abstract sign** (two open rings above a level line) now stands on six pieces of three batches. Tell us whether it may stand for the Brotherhood or should be replaced; the blank plaque of Batch_017 is ready for another one.

## Known weak points
* Nothing here has been seen in Unreal.
* **The large ruins are heavy:** `2454 SignalTower_IvyTower` 424k triangles, `2959 ResearchAnnex_BoardedAndBraced` 381k, `2453 ObservatoryDome_TreeThroughRibs` 372k, `2444 ObservationShelter_MossDome` 357k, `2445 HouseShell_TreeInside` 353k. Every stone is a separate body. They are meant for Nanite. Without Nanite they need LODs first.
* **Collision follows walls, steps, posts and floors.** Loose stones, ivy, cords, canvas and glass have none.
* **Plants are part of the meshes.** When you place the same ruin twice, turn it and cover one side.
* **Ground patches, dunes and banks are meshes with one earth or sand material.** Their rim shows until it is blended into the landscape.
* **Nothing can be opened, turned or broken.** Doors, grilles, lids and instruments are scenery.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2958_MemorialStair_TimberOverlay`: the grain of the bearers under the timber steps now runs along them; before, it ran across. Origin, size, connection points, collision and material names are unchanged.
