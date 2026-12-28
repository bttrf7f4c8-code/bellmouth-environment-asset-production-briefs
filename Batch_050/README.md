# Batch_050 - Terrain: wet, sun-dried and broken-off forms

Catalog rows **ORRA-1621 to ORRA-1640** (variant V4, wet shaded erosion form), **ORRA-2121 to ORRA-2140** (variant V5, dry exposed sun-facing weathering) and **ORRA-2621 to ORRA-2640** (variant V6, fractured
broken-off natural form): 60 terrain rows, 69 meshes. They belong to the terrain sets `ORRA-0121` to `0140` (Batch_002) and `0621` to `0640`, `1121` to `1140` (Batch_032).

None is a recoloured copy. Each row has a cause that can be read in its shape:

* **Wet, in the shade (16xx):** springs, seeps and slow streams. Lime curtains and rim pools, soaked turf that creeps, washed-out pipes in the silt, sedge humps, moss on the drip lines.
* **Dry, on the sun side (21xx):** salt and wind. Honeycomb hollows, a table rock on a thin stem, earth pillars under cap stones, curled mud plates, dried water lines, salt pans, silver driftwood.
* **Broken (26xx):** something has come down. Fresh pale scars with the fallen piece in front of them, a roof slab that rests on one side, toppled columns, a slipped mound, a breached bank, a fallen arch.

On a world whose sun never moves, a hill has a wet side and a dry side for good. Use 16xx on faces turned away from the sun, 21xx on faces turned to it, and 26xx rarely, as a landmark or an obstacle.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## What joins what
| Family | Straight module (Batch_002) | Wet | Dry | Broken |
|---|---|---|---|---|
| Cliff, 6 m high, 8 m long | `0121`, `0128` | `1621` seep, `1628` spring cave | `2121` honeycomb, `2128` window cave | `2621` scar, `2628` cave with fallen roof |
| River bank, 6 m long | `0126` | `1626` slump | `2126` nest holes | `2626` dropped blocks |
| Terraces, 8 m long | `0130` | `1630` seeps and lobes | `2130` zigzag track | `2630` breach with ramp |
| Terrace end, joins x = 8 of `0130` | `0139` | `1639` stream over sills | `2139` rock rib | `2639` natural stair |
| Gully wall, 6 m, 1.05 to 3.4 m high | `0138` | `1638` stepped notch | `2138` earth pillars | `2638` slip with tongue |
| Shingle bank, 8 m long | `0133` | `1633` seep channel | `2133` high crest | `2633` breach |
| Wave-cut shelf, 8 m long | `0137` | `1637` undercut | `2137` salt pans | `2637` fault |
| Clay tile, 4 x 4 m, repeats on all sides | `0135` | `1635` after rain | `2135` curled | `2635` pushed up |

Pieces of one family fit in any order, also between the wet, dry and broken versions. The ends are fitted to the outline of the Batch_002 module (`weld.py`, outlines in `end_profiles.json`). 69 joints were measured on the exported files: 53 fit within 10 mm (most of them exactly), the wave-cut shelves are up to 21 mm apart. The shingle banks have loose stones at their ends: 95 % of the outline fits within 6 cm, single stones are up to 11 cm off. Lay a few pebbles over those joints.
The three clay tiles each repeat with themselves, but their crack patterns differ, so do not butt different clay tiles together.

Everything else stands alone and needs no partner.

## Rules for this set
* **Pivot** is on the ground the player walks on, z = 0, and at the start of the run for modules (x = 0). Rock and soil go 0.25 to 1 m deeper, so small slopes do not show a gap.
* **Fronts face -Y** (Unreal: +Y). To the left of a run lies x = 0.
* **Water is not part of the meshes.** The notes of each row give the height for a water plane, for example `1628` z = 0.12, `1636` z = -0.32, `1637` about z = -0.72.
* **Hollows** (`1634`, `1636`, `2134`, `2136`, `2634`, `2636`) lie below z = 0. Cut or lower the landscape under them; `2636` needs 2.1 m.
* **`2628`** is open to the cliff top: open the landscape above the shaft as well.
* **Backdrops** `1640`, `2140` and `2640` have no collision and must stay at least 1 km away.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1621_SeepCliff_8m | primary | 8 x 4.17 x 6.46 | 8 x 0 x 0 | 325,971 | 18 | start of the run (x = 0), z = 0 at the foot; cliff line at about y = 0.3, rock runs back to y = 3 |
| ORRA-1622_DripBasalt_HangingColumns | primary | 6.66 x 4.7 x 3.94 | one-off | 249,402 | 5 | middle of the brow line at ground, rock extends to +Y, columns buried 0.4 m |
| ORRA-1623_DripBoulder_Undercut | primary | 4.3 x 3.4 x 1.88 | one-off | 119,494 | 2 | base centre at ground, buried 0.34 m |
| ORRA-1624_TrickleStones_HalfSunk | primary | 2.7 x 2 x 0.46 | one-off | 88,544 | 6 | cluster centre at ground; the gravel bed dies out below z = 0 at its rim |
| ORRA-1625_MossTalus_ToeSpring | primary | 9.52 x 6.16 x 3.43 | one-off | 211,760 | 17 | centre of the toe line at ground (x = 0, y = 0), slope climbs towards +Y to about z = 2.6 at y = 5.2 |
| ORRA-1625_MossTalus_BlockA | companion | 1.16 x 1.35 x 1.03 | one-off | 18,461 | 1 | base centre at ground, sunk about a fifth |
| ORRA-1625_MossTalus_BlockB | companion | 1.06 x 1.06 x 0.71 | one-off | 11,351 | 1 | base centre at ground, sunk about a fifth |
| ORRA-1625_MossTalus_BlockC | companion | 0.59 x 0.64 x 0.42 | one-off | 4,356 | 1 | base centre at ground, sunk about a fifth |
| ORRA-1626_SlumpedBank_6m | primary | 6 x 4 x 2.83 | 6 x 0 x 0 | 113,522 | 64 | start of the run (x = 0), z = 0 at the bank foot, face near y = 0.6, bank top z = 2.4 from about y = 1 to 2.6; foot strip reaches y = -1.4 at z = -0.3 |
| ORRA-1627_TufaLedge_CurtainAndPillar | primary | 6.59 x 5.44 x 3.97 | one-off | 317,034 | 80 | middle of the brow line at ground (x = 0, y = 0), rock extends to +Y, buried 0.36 m |
| ORRA-1628_SpringCave_DryStep | primary | 8 x 7.49 x 6.46 | 8 x 0 x 0 | 283,894 | 85 | start of the run (x = 0), z = 0 at the foot; same line and ends as ORRA-0121, chamber to about y = 4.6, shell to y = 5.6 |
| ORRA-1629_WeepShelter_FourBasins | primary | 7.62 x 5.37 x 3.89 | one-off | 215,382 | 70 | centre of the brow line (x = 0, y = 0) at ground, rock extends to +Y, buried 0.36 m |
| ORRA-1630_SoakedTerrace_8m | primary | 8 x 4.56 x 2.47 | 8 x 0 x 0 | 152,761 | 52 | start of the run (x = 0) at the lower grade, y = 0 in front of the first riser |
| ORRA-1631_BogMound_PeatHags | primary | 7.98 x 6.95 x 1.3 | one-off | 153,298 | 56 | centre at ground; the rim of the 8 x 7 m footprint dips below z = 0 |
| ORRA-1632_WetSlab_Runnels | primary | 5.51 x 4.79 x 1.48 | one-off | 88,514 | 45 | middle of the slab at ground, buried 0.3 m; low side towards -Y |
| ORRA-1633_SeepShingle_8m | primary | 8 x 4 x 0.89 | 8 x 0 x 0 | 192,690 | 56 | start of the run (x = 0), water side at y = 0, land side at y = 4, both at z = 0 |
| ORRA-1634_PipedBank_RootCurtain | primary | 6 x 3.91 x 1.88 | one-off | 122,898 | 4 | centre of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m |
| ORRA-1635_PittedClay_4m | primary | 4 x 4 x 0.15 | 4 x 4 x 0 | 137,952 | 1 | centre of the 4 x 4 m tile, z = 0 at the mean plate surface |
| ORRA-1636_SpringMarsh_SedgeHumps | primary | 6.95 x 6.96 x 0.73 | 7 x 7 x 0 | 204,402 | 56 | centre of the 7 x 7 m footprint; edges at z = 0 except the outflow, hollow 0.4 m deep |
| ORRA-1637_UndercutShelf_PoolRow | primary | 8 x 5.04 x 1.34 | 8 x 0 x 0 | 123,118 | 56 | start of the run (x = 0), seaward side y = 0, land side y = 5 at z = 0; lowest bench z = -0.98 |
| ORRA-1638_SeepGully_SteppedNotch | primary | 6 x 4.79 x 3.85 | 6 x 0 x 0 | 147,009 | 56 | low end at x = 0, z = 0 at the foot, wall grows towards +X; foot strip reaches y = -0.8 |
| ORRA-1639_TerraceStream_FiveSills | primary | 6 x 4.13 x 2.42 | 6 x 0 x 0 | 105,658 | 75 | terrace side at the lower grade (x = 0, y = 0, z = 0) |
| ORRA-1640_HangingValley_600m | primary | 600 x 409.03 x 121.73 | one-off | 24,736 | 0 | middle of the coast at the waterline (z = 0); the sea side faces -Y |
| ORRA-2121_HoneycombCliff_8m | primary | 8 x 4.16 x 6.46 | 8 x 0 x 0 | 200,266 | 16 | start of the run (x = 0), z = 0 at the foot; cliff line at about y = 0.3, rock runs back to y = 3 |
| ORRA-2122_OnionBasalt_ShellCores | primary | 4.91 x 3.65 x 2.43 | one-off | 217,302 | 8 | base centre at ground, buried 0.34 m |
| ORRA-2123_HollowBoulder_SeatNiche | primary | 3.56 x 2.86 x 2.61 | one-off | 94,426 | 5 | base centre at ground, buried 0.4 m |
| ORRA-2124_SplitStones_SunCracked | primary | 1.95 x 1.63 x 0.71 | one-off | 115,309 | 10 | cluster centre at ground, stones sunk about a quarter |
| ORRA-2125_GravelChute_AnimalTracks | primary | 6.61 x 5.8 x 4.47 | one-off | 145,192 | 60 | centre of the toe line at ground (x = 0, y = 0), chute climbs towards +Y to about z = 2.6 at y = 5.2 |
| ORRA-2125_GravelChute_BlockA | companion | 1 x 1.26 x 0.65 | one-off | 13,436 | 1 | base centre at ground, sunk about a sixth |
| ORRA-2125_GravelChute_BlockB | companion | 0.86 x 0.79 x 0.38 | one-off | 7,564 | 1 | base centre at ground, sunk about a sixth |
| ORRA-2125_GravelChute_BlockC | companion | 0.55 x 0.51 x 0.23 | one-off | 5,542 | 1 | base centre at ground, sunk about a sixth |
| ORRA-2126_NestHoleBank_6m | primary | 6 x 4 x 2.84 | 6 x 0 x 0 | 137,730 | 44 | start of the run (x = 0), z = 0 at the bank foot, face near y = 0.6, bank top z = 2.4 from about y = 1 to 2.6; foot strip reaches y = -1.4 at z = -0.3 |
| ORRA-2127_TableRock_OnStem | primary | 4.61 x 3.66 x 3.56 | one-off | 126,442 | 4 | base centre of the stem at ground, buried 0.4 m |
| ORRA-2128_WindowCave_RaisedChamber | primary | 8 x 6.04 x 6.46 | 8 x 0 x 0 | 223,082 | 79 | start of the run (x = 0), z = 0 at the foot; same line and ends as ORRA-0121, chamber to y = 4.5, shell to y = 5.0 |
| ORRA-2129_ArchShelter_RockBench | primary | 9.03 x 5.68 x 4.16 | one-off | 221,040 | 67 | centre of the brow line (x = 0, y = 0) at ground, rock extends to +Y, buried 0.36 m |
| ORRA-2130_TrackTerrace_Zigzag | primary | 8 x 4.53 x 2.44 | 8 x 0 x 0 | 106,086 | 53 | start of the run (x = 0) at the lower grade, y = 0 in front of the first riser |
| ORRA-2131_BareMound_StoneStripes | primary | 8 x 6.96 x 1.38 | one-off | 123,436 | 56 | centre at ground; the rim of the 8 x 7 m footprint dips below z = 0 |
| ORRA-2132_SheetSlab_PeelingDome | primary | 6.6 x 5.19 x 1.27 | one-off | 177,058 | 45 | middle of the slab at ground, buried 0.34 m |
| ORRA-2133_HighShingle_SandFan | primary | 8 x 4 x 1.32 | 8 x 0 x 0 | 140,627 | 56 | start of the run (x = 0), water side at y = 0, land side at y = 4, both at z = 0 |
| ORRA-2134_CrustedBank_RootArches | primary | 6.01 x 3.9 x 2.41 | one-off | 103,166 | 4 | centre of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m |
| ORRA-2135_CurledClay_4m | primary | 4 x 4 x 0.31 | 4 x 4 x 0 | 83,615 | 1 | centre of the 4 x 4 m tile, z = 0 at the mean plate middle |
| ORRA-2136_DriedHollow_FiveRings | primary | 7 x 7 x 1.01 | 7 x 7 x 0 | 122,392 | 56 | centre of the 7 x 7 m footprint; edges at z = 0, floor about z = -0.48 |
| ORRA-2137_SaltPanShelf_8m | primary | 8 x 5.03 x 1.35 | 8 x 0 x 0 | 100,936 | 56 | start of the run (x = 0), seaward side y = 0, land side y = 5 at z = 0; lowest bench z = -0.98 |
| ORRA-2138_CapStoneGully_FourPillars | primary | 6 x 4.79 x 3.83 | 6 x 0 x 0 | 127,624 | 12 | low end at x = 0, z = 0 at the foot, wall grows towards +X; foot strip reaches y = -0.8 |
| ORRA-2139_RockRibTerrace_End | primary | 6 x 4.12 x 3.42 | 6 x 0 x 0 | 76,884 | 69 | terrace side at the lower grade (x = 0, y = 0, z = 0) |
| ORRA-2140_SunlitRidge_FourStacks | primary | 600 x 453.75 x 127.32 | one-off | 24,960 | 0 | middle of the coast at the waterline (z = 0); the sea side faces -Y |
| ORRA-2621_ScarCliff_LeaningPillar | primary | 8 x 4.6 x 6.46 | 8 x 0 x 0 | 235,752 | 18 | start of the run (x = 0), z = 0 at the foot; cliff line at about y = 0.3, rock runs back to y = 3 |
| ORRA-2622_ToppledColumns_Domino | primary | 6.16 x 6.69 x 2.47 | one-off | 46,558 | 45 | middle of the outcrop at ground; stumps stand behind y = 0.6, the fallen columns point to -Y |
| ORRA-2623_BoulderInThree_Fitting | primary | 4.12 x 3.5 x 2.21 | one-off | 93,060 | 3 | centre of the group at ground, stones sunk about 0.4 m |
| ORRA-2624_BurstStone_NineShards | primary | 2.34 x 2.01 x 0.78 | one-off | 150,894 | 9 | centre of the burst at ground |
| ORRA-2625_Rockfall_SplitBlock | primary | 7.6 x 7.66 x 3.66 | one-off | 177,704 | 12 | centre of the cone's toe at ground (x = 0, y = 0), cone climbs towards +Y to about z = 2.9 at y = 4.4; the big block stands at y = -1.5 |
| ORRA-2625_Rockfall_BlockA | companion | 1.52 x 1.62 x 0.84 | one-off | 27,032 | 1 | base centre at ground, sunk about a sixth |
| ORRA-2625_Rockfall_BlockB | companion | 1.1 x 0.97 x 0.55 | one-off | 23,330 | 1 | base centre at ground, sunk about a sixth |
| ORRA-2625_Rockfall_BlockC | companion | 0.56 x 0.62 x 0.31 | one-off | 20,408 | 1 | base centre at ground, sunk about a sixth |
| ORRA-2626_SlumpBank_TurfBlocks | primary | 6 x 4 x 2.85 | 6 x 0 x 0 | 145,182 | 56 | start of the run (x = 0), z = 0 at the bank foot, face near y = 0.6, bank top z = 2.4 from about y = 1 to 2.6; foot strip reaches y = -1.4 at z = -0.3 |
| ORRA-2627_FallenLedge_Ramp | primary | 8.03 x 6.13 x 2.36 | one-off | 195,314 | 70 | middle of the ledge front at ground (x = 0, y = 0), rock to +Y, buried 0.34 m |
| ORRA-2628_RoofFallCave_Skylight | primary | 8 x 5.93 x 6.47 | 8 x 0 x 0 | 299,417 | 80 | start of the run (x = 0), z = 0 at the foot; same line and ends as ORRA-0121, chamber to y = 4.4, shell to y = 5.0 |
| ORRA-2629_HalfDownShelter_RoofSlab | primary | 7.91 x 5.28 x 3.33 | one-off | 217,810 | 71 | middle of the open side at ground (x = 0, y = 0), back wall at y = 2 to 4, buried 0.34 m |
| ORRA-2630_BreachedTerrace_StoneRamp | primary | 8 x 4.36 x 2.42 | 8 x 0 x 0 | 124,422 | 73 | start of the run (x = 0) at the lower grade, y = 0 in front of the first riser |
| ORRA-2631_SlippedMound_TurfRafts | primary | 7.96 x 6.98 x 1.55 | one-off | 140,958 | 56 | centre at ground; the rim of the 8 x 7 m footprint dips below z = 0 |
| ORRA-2632_TiltedPlates_BrokenSlab | primary | 7.2 x 5.8 x 1.05 | one-off | 169,378 | 8 | middle of the group at ground |
| ORRA-2633_WashoverShingle_Breach | primary | 8 x 4 x 0.89 | 8 x 0 x 0 | 159,859 | 56 | start of the run (x = 0), water side at y = 0, land side at y = 4, both at z = 0 |
| ORRA-2634_UpturnedRootPlate_Crater | primary | 6.29 x 4.8 x 3.56 | one-off | 123,456 | 7 | centre of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m |
| ORRA-2635_PushedClay_Ridges_4m | primary | 4 x 4 x 0.5 | 4 x 4 x 0 | 112,114 | 56 | centre of the 4 x 4 m tile, z = 0 at the level of the flat plates |
| ORRA-2636_CollapseHole_TurfRim | primary | 6.96 x 6.96 x 1.9 | 7 x 7 x 0 | 150,254 | 56 | centre of the 7 x 7 m footprint; edges at z = 0, floor about z = -1.5 |
| ORRA-2637_FaultShelf_8m | primary | 8 x 5.02 x 1.41 | 8 x 0 x 0 | 122,838 | 56 | start of the run (x = 0), seaward side y = 0, land side y = 5 at z = 0; lowest bench z = -0.98 |
| ORRA-2638_SlipGully_Tongue | primary | 6 x 4.89 x 3.83 | 6 x 0 x 0 | 136,700 | 56 | low end at x = 0, z = 0 at the foot, wall grows towards +X; foot strip reaches y = -0.8 |
| ORRA-2639_NaturalStair_TerraceEnd | primary | 6 x 4.12 x 2.41 | 6 x 0 x 0 | 95,130 | 3 | terrace side at the lower grade (x = 0, y = 0, z = 0) |
| ORRA-2640_BrokenHeadland_FallenArch | primary | 600 x 321.42 x 79.94 | one-off | 26,106 | 0 | middle of the coast at the waterline (z = 0); the sea side faces -Y |

### Notes per asset

* **ORRA-1621_SeepCliff_8m**: Spring line under the thick bed at z = 2.7: an alcove about 3.6 m wide, lime curtains and five pools stepping down to the foot. Ends are those of ORRA-0121, so it goes into any run of that cliff. Pools hold water to their rims: put flat water cards or a wet decal in, the lowest at z = 0.13.
* **ORRA-1622_DripBasalt_HangingColumns**: Columns hang broken off over a wet hollow, highest clear point about 2 m: a place to look into, not a way through. Fallen drums lie below. Real joints stay as 1-2 cm gaps. The pool in the middle holds water to z = -0.02.
* **ORRA-1623_DripBoulder_Undercut**: Rain runs over the drip rim at z = 0.7 and has worn a ring into the ground; three solution pans on top hold water. The earth collar around it rises to 0.1 m and dies out below z = 0.
* **ORRA-1624_TrickleStones_HalfSunk**: Stones worn round and sunk to half their height, moss above the splash line, bare and dark below it. A trickle runs through along X: water level z = 0.03. Highest stone 0.27 m, so the character steps over.
* **ORRA-1625_MossTalus_ToeSpring**: An old block slope of 29 deg that has stopped moving: earth and turf fill the gaps, moss covers the tops, a spring leaves at the toe. Unlike the loose slopes 0125, 0625 and 1125 it is climbable in places. Water in the toe channel: about 5 cm above the gravel.
* **ORRA-1625_MossTalus_BlockA**: Single block for the edge of the mossy talus.
* **ORRA-1625_MossTalus_BlockB**: Single block for the edge of the mossy talus.
* **ORRA-1625_MossTalus_BlockC**: Single block for the edge of the mossy talus.
* **ORRA-1626_SlumpedBank_6m**: Soaked ground has given way: four turf blocks slid down and tilted back, mud runs out over the foot strip. Ends are those of ORRA-0126. The blocks form rough steps of 0.4 to 0.7 m; walking up needs a jump or a climb.
* **ORRA-1627_TufaLedge_CurtainAndPillar**: Lime water has built a curtain from the lip (lower edge at about 1.2 m, wavy) and a pillar that carries the slab at x = 1.55. Behind the curtain runs a space about 1.4 m deep and 2.1 m high, open at both ends of the curtain.
* **ORRA-1628_SpringCave_DryStep**: A stream comes out of a hole in the back wall and leaves along a channel; water level about z = 0.12 at the mouth. The dry step on the left is walkable, about 1 m wide at z = 0.3 and lies under 2.1 m or more of clear height near its middle.
* **ORRA-1629_WeepShelter_FourBasins**: Water seeps from the back wall into four lime-rimmed basins on a bench at z = 0.6, reachable by hand from the dry floor in front: a natural drinking place. Water level in the basins z = 0.60. Headroom about 2 m in front of the bench.
* **ORRA-1630_SoakedTerrace_8m**: Ground water leaves the risers in three soft alcoves, soaked turf has crept out below each as a lobe, a rill collects on the tread. Ends are those of ORRA-0130. The lobes are walkable ramps on their crowns: from the lower grade onto about z = 0.6, then a 0.4 m step.
* **ORRA-1631_BogMound_PeatHags**: Raised bog: turf islands with sheer peat walls 0.3 to 0.5 m high, dark drains between them, three pools (water levels about z = 0.47, 0.47 and 0.38). The collision follows the islands and the wider drains.
* **ORRA-1632_WetSlab_Runnels**: Bedrock at 15 deg that water runs over: channels cut along the dip, four solution pans, a broken step near the foot, moss in the joints. Walkable but wet: a natural slip surface if the game has one. Top edge z = 1.2.
* **ORRA-1633_SeepShingle_8m**: Ground water breaks through the bank in a winding channel about 0.7 m wide and leaves a small fan on the shore; a weed line lies along the last high water. Edges are those of ORRA-0133. The channel is a level way through the bank; water in it about 3 cm deep.
* **ORRA-1634_PipedBank_RootCurtain**: Ground water has washed eight pipes of 0.12 to 0.35 m through the silt; each one feeds a small mud fan, and a curtain of roots hangs free in front of the hollow. Ends die into the ground, so it drops into any bank line.
* **ORRA-1635_PittedClay_4m**: The plates of ORRA-0135 after rain: swollen, rounded, cracks half closed with silt, rain pits and one track of a wading bird. Tiles with itself on all four sides without rotation; outline height differs from 0135 by up to 4 cm. Flat to walk on.
* **ORRA-1636_SpringMarsh_SedgeHumps**: Lower the landscape by 0.7 m under the footprint. Spring eye with washed gravel at (-0.6, 0.7), black silt between about 45 sedge humps, outflow on the -Y edge. Water plane at z = -0.32: the humps stay 0.1 to 0.25 m above it and work as stepping places. Tall rushes come from the plant batches.
* **ORRA-1637_UndercutShelf_PoolRow**: Waves have hollowed the two upper steps to overhangs up to 0.8 m deep, five pools lie in a row on the second bench and drain into each other, weed hangs from the edges. Ends and land side are those of ORRA-0137. Pool water about z = -0.72.
* **ORRA-1638_SeepGully_SteppedNotch**: A spring has cut a stepped notch into the wall, lined with lime and moss; a runnel leaves over a wet fan. Ends are those of ORRA-0138: x = 0 is 1.05 m high, x = 6 is 3.4 m high.
* **ORRA-1639_TerraceStream_FiveSills**: End piece for terraces: x = 0 mates with the x = 8 end of ORRA-0130, then a stream comes down over five stone sills of 0.2 to 0.38 m, x = 6 is a plain 26.6 deg slope like the end of 0139. Water about 5 cm above the gravel in every pool. The sills can be climbed like steps.
* **ORRA-1640_HangingValley_600m**: Backdrop, 600 m of green, deeply gullied cliff coast. A side valley ends 25 m above the sea with its rock fall below; a second row of hills stands behind. Keep it at least 1 km from the player. A thin waterfall card would sit at (-8, 2, 25).
* **ORRA-2121_HoneycombCliff_8m**: Sun and salt have eaten hollows of 0.2 to 1.2 m into the beds, with thin shells and honeycomb between them. Ends are those of ORRA-0121. The larger hollows can carry nests or small props; most are too shallow to hide in.
* **ORRA-2122_OnionBasalt_ShellCores**: Basalt that weathers in shells: rounded cores inside two or three torn, rust-brown skins, plates and gravel round the foot. About 2 m high, climbable from the front.
* **ORRA-2123_HollowBoulder_SeatNiche**: Wind and salt have hollowed the boulder: a niche 1.5 m wide with a floor at z = 0.45, room for one seated person, and a second small window on the right. Hulls leave the niche open.
* **ORRA-2124_SplitStones_SunCracked**: Heat and night cold have split three stones into parallel slices; the outer slice of the first leans away. Thin flakes lie round them. Break faces are pale and sharp, weathered faces rounded.
* **ORRA-2125_GravelChute_AnimalTracks**: Dry gravel chute of 31 deg between two rock ribs, with four animal tracks across it that work as footholds. The mean slope stays below the usual 44 deg limit, so the character can climb it slowly.
* **ORRA-2125_GravelChute_BlockA**: Single dry block with its flakes, for the edge of the gravel chute.
* **ORRA-2125_GravelChute_BlockB**: Single dry block with its flakes, for the edge of the gravel chute.
* **ORRA-2125_GravelChute_BlockC**: Single dry block with its flakes, for the edge of the gravel chute.
* **ORRA-2126_NestHoleBank_6m**: Dry, almost vertical face with 58 nest holes of about 11 cm, drying cracks and an apron of crumbs. Ends are those of ORRA-0126. The holes are real openings, 0.3 m deep: a small bird mesh can look out.
* **ORRA-2127_TableRock_OnStem**: Table rock: a hard cap about 4 x 3 m on a stem that wind-blown sand has narrowed to about 1.3 m. Clear height under the cap about 1.65 to 1.8 m: shade for sitting, not for walking under. Top at z = 2.9.
* **ORRA-2128_WindowCave_RaisedChamber**: A dry chamber 1.5 m above the foot, about 3.6 x 2.8 m, reached over two rock steps (0.5 m each: jump or climb), with a second opening as a window on the right. Headroom about 1.9 m. A lookout or a store.
* **ORRA-2129_ArchShelter_RockBench**: Arched hollow about 5.4 m wide and 2.5 m high at the crown, dry earth floor, a natural rock bench (z = 0.46) round the back. Room for a camp of three or four.
* **ORRA-2130_TrackTerrace_Zigzag**: Dry hillside with a trodden track about 0.8 m wide that climbs both risers in a zigzag at about 21 deg: a natural way up through any row of ORRA-0130. Start at x = 1.6 at the foot, arrive at x = 4 on the upper grade.
* **ORRA-2131_BareMound_StoneStripes**: Wind has blown the soil off the crown down to jointed bedrock; below it fifteen stripes of sorted stones run down through thin, straw-coloured turf. Flanks about 20 to 28 deg, walkable all over.
* **ORRA-2132_SheetSlab_PeelingDome**: Low rock dome whose surface comes off in curved sheets about 0.12 m thick, with slots under their edges and slid plates at the foot. Steps of 0.1 m, walkable; highest point z = 0.9.
* **ORRA-2133_HighShingle_SandFan**: Old high crest, a quarter metre above that of ORRA-0133, with silver driftwood and dry stalks on the storm line; wind has laid a fan of pale shell sand down the landward side. Edges are those of 0133.
* **ORRA-2134_CrustedBank_RootArches**: Long dry side channel: the silt face has a cracked crust, salt has bloomed along the foot, and three old roots span the hollow as free arches (the largest about 0.9 m clear, no collision on the roots). Ends die into the ground.
* **ORRA-2135_CurledClay_4m**: Wide plates of 0.5 to 0.8 m, their rims curled up by 3 to 9 cm, shell sand blown into the cracks. Tiles with itself on all four sides without rotation. The pattern is coarser than ORRA-0135, so do not butt them together: hide the change under stones.
* **ORRA-2136_DriedHollow_FiveRings**: Pool that has dried out: five old water lines as low steps of 0.1 m, each with a pale rim of salt, cracked mud on the floor, dead stalks at the upper lines. Lower the landscape by 0.7 m under the footprint. No water plane.
* **ORRA-2137_SaltPanShelf_8m**: Salt pans cut into the two upper benches of the shelf: seven shallow basins, 11 cm deep, joined by chiselled channels, crusted white, three heaps of raked salt. Ends and land side are those of ORRA-0137. For filled pans set a water plane 5 cm below each rim.
* **ORRA-2138_CapStoneGully_FourPillars**: Rain has fluted the dry wall and left four earth pillars 1.3 to 2.2 m high, each protected by its own cap stone. Ends are those of ORRA-0138: x = 0 is 1.05 m high, x = 6 is 3.4 m high.
* **ORRA-2139_RockRibTerrace_End**: End piece for terraces: x = 0 mates with the x = 8 end of ORRA-0130, the steps run into a bedded rock rib that stands 0.8 to 1.6 m above the ground, x = 6 is a plain 26.6 deg slope like the end of 0139. The rib hides the change from terraces to slope.
* **ORRA-2140_SunlitRidge_FourStacks**: Backdrop, 600 m of pale, sun-struck cliff coast with three bed steps, a headland and four sea stacks up to 44 m high; a higher ridge stands behind. Keep it at least 1 km from the player.
* **ORRA-2621_ScarCliff_LeaningPillar**: Fresh rockfall: four joint blocks have left a pale, stepped scar up to 1 m deep. A pillar 4.7 m high has slid out at the foot and leans against the scar; the wedge behind it is about 0.5 m wide at the ground, too narrow to walk through. Ends are those of ORRA-0121.
* **ORRA-2622_ToppledColumns_Domino**: Three rows of columns have gone over like dominoes, each one resting on the next, in front of their broken stumps. Every column has its own hull: they can be climbed, and there are crawl gaps for small animals below them.
* **ORRA-2623_BoulderInThree_Fitting**: One boulder, 2.9 m long, that has broken into three pieces along clean joints. The break faces fit each other; gaps of 0.2 to 0.5 m, too narrow to walk through. Outside weathered with moss, breaks pale.
* **ORRA-2624_BurstStone_NineShards**: A single stone that has burst, as from a fall or from frost: nine shards that would fit together again, thrown outwards up to 0.7 m, with chips between them. One core piece is still in place.
* **ORRA-2625_Rockfall_SplitBlock**: Recent rockfall: 33 deg cone of broken stone and, at its toe, a block of 2.8 x 2.2 x 2.4 m split from top to bottom; the cleft is 0.35 to 0.8 m wide. Edge pieces: the three blocks of this set. The big block hides a crouching figure.
* **ORRA-2625_Rockfall_BlockA**: Single block for the edge of the rockfall: bedded and weathered on the old faces, three fresh, pale break faces.
* **ORRA-2625_Rockfall_BlockB**: Single block for the edge of the rockfall: bedded and weathered on the old faces, three fresh, pale break faces.
* **ORRA-2625_Rockfall_BlockC**: Single block for the edge of the rockfall: bedded and weathered on the old faces, three fresh, pale break faces.
* **ORRA-2626_SlumpBank_TurfBlocks**: The river has undercut the bank and seven blocks have dropped, still upright with their turf on, in front of a bare curved scar about 0.8 m deep. The blocks are 0.5 to 1.6 m high and can be climbed. Ends are those of ORRA-0126.
* **ORRA-2627_FallenLedge_Ramp**: The overhang has broken off over 3 m. The slab lies with its upper edge on the ledge and makes a ramp of 28 deg from the ground to z = 1.9: walkable, a natural way up. Smaller plates and broken blocks lie beside and under it.
* **ORRA-2628_RoofFallCave_Skylight**: Cave whose roof has fallen in: a shaft about 1.8 m wide opens to the cliff top, and the fallen blocks make a cone 1.6 m high below it. A shaft of light in a dark room; also a drop hazard of 4.4 m from above. Open the landscape above the shaft.
* **ORRA-2629_HalfDownShelter_RoofSlab**: The roof of the shelter has come down on one side: a slab of 6.3 x 2.7 m still rests on the left pier and slopes to the ground on the right. About 2.2 m are left at the pier, sinking to nothing: room to crouch, not to stand (a figure of 1.92 m does not fit under it, one of 1.4 m does). The slab is a ramp of 21 deg, so the roof can be walked.
* **ORRA-2630_BreachedTerrace_StoneRamp**: Both risers have collapsed over about 2.5 m; stones and earth now fill the gap as a ramp of 26.6 deg, wide enough for two to pass. The way up through any row of ORRA-0130. The collision follows the ramp and its large stones; pebbles have none.
* **ORRA-2631_SlippedMound_TurfRafts**: Grassy mound whose steep side has slipped: a curved scar up to 1 m high in dark soil, six turf rafts and a lobe of earth at the foot. The back and both flanks stay walkable; the scar itself is a step that needs a jump.
* **ORRA-2632_TiltedPlates_BrokenSlab**: A bedrock sheet 0.42 m thick that has broken into eight plates, tilted 5 to 15 deg against each other as the ground below gave way. Gaps of 0.1 to 0.4 m catch feet and wheels; step heights up to 0.6 m.
* **ORRA-2633_WashoverShingle_Breach**: A storm has broken through the bank: a channel 1.5 m wide with its bed at z = 0.3 and a fan of coarse stones on the land side. The breach is the low way across. Edges are those of ORRA-0133.
* **ORRA-2634_UpturnedRootPlate_Crater**: A tree on the bank has gone over inland and lifted its root plate, 2.5 m high, out of the edge; the crater behind the lip is still raw. The snapped trunk, 0.55 m thick, lies on the bank for 2 m; continue it with a felled trunk if you like. Ends die into the ground. Thin roots have no collision.
* **ORRA-2635_PushedClay_Ridges_4m**: Swelling clay has pushed its plates up against each other: two ridges 0.15 to 0.2 m high cross the tile, made of tilted, rigid plates. Tiles with itself on all four sides without rotation. Do not butt it against ORRA-0135, the pattern differs. The collision follows the ridges.
* **ORRA-2636_CollapseHole_TurfRim**: The ground has fallen into a hollow below: a hole about 4 m wide and 1.5 m deep with an overhanging turf rim, settling cracks round it and four turf blocks on the wet floor. Cut a hole in the landscape or lower it by 2.1 m under the footprint. There is no way out without a jump: add a plank or a ladder.
* **ORRA-2637_FaultShelf_8m**: A fault crosses the shelf: from x = 3 on, the benches have dropped by up to 0.58 m and tilt back up to the normal level at x = 7.4. Pale fault face, broken rock along it; the low corner holds water at mid tide. Ends and land side are those of ORRA-0137.
* **ORRA-2638_SlipGully_Tongue**: A bowl-shaped slip has torn the middle of the wall out; stones, earth and four turf rafts lie as a tongue of about 41 deg in front of it and reach z = 1.5. The tongue is at the limit of what a character can climb, the last metre needs a jump or a rope. Ends are those of ORRA-0138.
* **ORRA-2639_NaturalStair_TerraceEnd**: End piece for terraces where the rock has broken along its joints into eight natural steps of about 0.25 m, 2.5 m wide. x = 0 mates with the x = 8 end of ORRA-0130, x = 6 is a plain 26.6 deg slope. The collision is one even ramp through the step edges, so feet do not catch.
* **ORRA-2640_BrokenHeadland_FallenArch**: Backdrop, 600 m of coast with a headland whose arch has fallen: two leaning stumps about 40 m high, the fallen blocks between them, open sea behind the gap, broken stacks in front. Keep it at least 1 km from the player.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltRock | 2.0 | 2048 px |  |
| M_BM_BasaltRock_Rust | 2.0 | 2048 px | 1.62 x 1.26 x 0.98, everywhere |
| M_BM_ClayCrust | 2.0 | 1024 px |  |
| M_BM_CliffStrata | 4.0 | 2048 px |  |
| M_BM_CliffStrata_Scar | 4.0 | 2048 px | 1.26 x 1.1 x 0.88, everywhere |
| M_BM_CoastalShingle | 2.0 | 2048 px |  |
| M_BM_DistantRidge | 64.0 | 1024 px |  |
| M_BM_DistantRidge_Sun | 64.0 | 1024 px | 1.2 x 1.13 x 1.02, everywhere |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_EarthPacked_Dry | 2.0 | 2048 px | 1.62 x 1.62 x 1.6, everywhere |
| M_BM_EarthPacked_Peat | 2.0 | 2048 px | 0.46 x 0.43 x 0.44, everywhere |
| M_BM_FreshBreak | 2.0 | 2048 px |  |
| M_BM_GrassSoil | 2.0 | 2048 px |  |
| M_BM_GrassSoil_Dry | 2.0 | 2048 px | 1.62 x 1.42 x 1.18, everywhere |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_GravelCompacted_ShellSand | 2.0 | 2048 px | 1.42 x 1.4 x 1.34, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Sun | 2.0 | 2048 px | 1.12 x 1.09 x 1.03, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_Moss_Wrack | 1.0 | 1024 px | 0.62 x 0.4 x 0.24, everywhere |
| M_BM_SaltCrust | 2.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_TufaCrust | 2.0 | 2048 px |  |
| M_BM_WetSilt | 2.0 | 1024 px |  |
| M_BM_WetSilt_Dry | 2.0 | 1024 px | 1.95 x 1.86 x 1.72, everywhere |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 57 passed clean, 12 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1630_SoakedTerrace_8m: seam_x: all 48 open seam vertices lie within 1 mm of the opposite edge; 1 of 595 capped seam vertices are more than 1 mm from the opposite edge (worst 10.0 mm): ends are closed, so a visible step, not a hole
* ORRA-1633_SeepShingle_8m: loose_geometry: 6 loose vertices, 0 loose edges
* ORRA-1637_UndercutShelf_PoolRow: loose_geometry: 2 loose vertices, 0 loose edges
* ORRA-2130_TrackTerrace_Zigzag: seam_x: all 48 open seam vertices lie within 1 mm of the opposite edge; 1 of 595 capped seam vertices are more than 1 mm from the opposite edge (worst 10.0 mm): ends are closed, so a visible step, not a hole
* ORRA-2132_SheetSlab_PeelingDome: degenerate_triangles: 3 of 177058 triangles have (near) zero area
* ORRA-2132_SheetSlab_PeelingDome: loose_geometry: 40 loose vertices, 0 loose edges
* ORRA-2132_SheetSlab_PeelingDome: duplicate_faces: 2 triangles duplicate another one in the same place
* ORRA-2133_HighShingle_SandFan: loose_geometry: 6 loose vertices, 0 loose edges
* ORRA-2135_CurledClay_4m: seam_x: all 625 open seam vertices lie within 1 mm of the opposite edge; 1 of 581 capped seam vertices are more than 1 mm from the opposite edge (worst 1.5 mm): ends are closed, so a visible step, not a hole
* ORRA-2135_CurledClay_4m: seam_y: all 592 open seam vertices lie within 1 mm of the opposite edge; 1 of 579 capped seam vertices are more than 1 mm from the opposite edge (worst 4.2 mm): ends are closed, so a visible step, not a hole
* ORRA-2137_SaltPanShelf_8m: loose_geometry: 2 loose vertices, 0 loose edges
* ORRA-2630_BreachedTerrace_StoneRamp: seam_x: all 48 open seam vertices lie within 1 mm of the opposite edge; 1 of 595 capped seam vertices are more than 1 mm from the opposite edge (worst 10.0 mm): ends are closed, so a visible step, not a hole
* ORRA-2633_WashoverShingle_Breach: loose_geometry: 9 loose vertices, 0 loose edges
* ORRA-2635_PushedClay_Ridges_4m: seam_x: 1 of 1788 capped seam vertices are more than 1 mm from the opposite edge (worst 19.1 mm): ends are closed, so a visible step, not a hole
* ORRA-2635_PushedClay_Ridges_4m: seam_y: 2 of 1735 capped seam vertices are more than 1 mm from the opposite edge (worst 1.7 mm): ends are closed, so a visible step, not a hole
* ORRA-2639_NaturalStair_TerraceEnd: degenerate_triangles: 1 of 95130 triangles have (near) zero area

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. Pieces that lie below the ground stand on a lowered floor in the picture.
The `_assembly_*.png` pictures place the finished meshes together with modules of Batch_002 and plants of other batches; water and flat ground are stand-ins.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 69 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`): 69 files, no failure; 7 files carry a notice (seam x (5), degenerate triangles (2), seam y (2), duplicate faces (1))
* **Faces:** 69 of 69 meshes have no surface that is turned inside out.
* **Joints:** `joints.json` lists every joint that was measured, `validation/joints.txt` the results.
* **Walking:** 15 of 15 pieces meant for walking have no unreachable floor (body 0.36 m radius, 1.92 m tall), against the collision hulls and against the visible surface. The space under the fallen slab of `2629` was tested with a crouching body of 1.4 m; a standing figure does not fit there. The check knows no slope limit; try the steep pieces (`1625`, `2125`, `2638`) in Unreal. This is no engine test.

## Known weak points
* **Nothing has been seen in Unreal.** The large pieces have up to 325,877 triangles and are meant for Nanite; without Nanite they need LODs.
* **Backs are open.** Cliffs, banks and terraces have no rear face; they must be pushed into the landscape or against each other.
* **Ends:** each module end is closed with a plain face, flush with the end or up to about 1.5 cm behind it. It is there so that nobody looks into a hollow shell, not to be looked at. Land sides that go into the ground stay open.
* **Backdrops** use the coarse rock of the older coast silhouettes. From close by it looks like bark, not like rock.
* **Collision on open ground, in caves and under ledges** is fitted to the visible surface (`ground_hulls.py`): the plan is cut into up to 60 sloping rectangles per piece, cave roofs into up to 44 more. Measured on the finished files, the middle of the difference lies between -1.2 and +1.4 cm for every piece; on open ground 90 % of the points lie within about 13 cm (gravel chute `2125`: 19 cm). At the edges of caves and ledges it is more. Single pebbles and stones under about 0.15 m have none. Hollows lower than 1.2 m are closed, because nobody can stand there.
* **Thin parts have no collision:** roots (`1634`, `2134`, `2634`), weed (`1637`), hanging moss (`1621`).
* **Leaning and fallen pieces are static.** The pillar of `2621` and the slab of `2629` do not fall.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2129_ArchShelter_RockBench` and `2629_HalfDownShelter_RoofSlab`: open edges between the rock skins closed. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1621_SeepCliff_8m`, `1627_TufaLedge_CurtainAndPillar`, `1628_SpringCave_DryStep`, `1629_WeepShelter_FourBasins`, `2121_HoneycombCliff_8m`, `2127_TableRock_OnStem`, `2128_WindowCave_RaisedChamber`, `2129_ArchShelter_RockBench`, `2621_ScarCliff_LeaningPillar`, `2627_FallenLedge_Ramp` and `2628_RoofFallCave_Skylight`: the surface of the rock no longer folds through itself at the undersides, the back and the module ends, so there are no holes to look through from inside; the shape changes by less than you can see from the path. The rear foot of `1629` was open and is now closed; it reaches 9 cm further back, into the slope. `2127` is closed on top. Origin, connection points and material names are unchanged; collision too, except for one body in `2628`.
* Hanging moss, roots and weed on `1621` to `1623`, `1626` to `1629`, `1631`, `1634`, `1637`, `1638`, `2121`, `2126` to `2129`, `2621`, `2626` to `2628` and `2638` now start in the rock; before, many strands began up to 5 cm in front of it. The weed of `1637` lies on the ledges and hangs over their edges. `2625_Rockfall_BlockC`: the cut edge is closed.
* `2628_RoofFallCave_Skylight`: a flap of rock as thin as paper that hung in the opening of the cave is gone. One collision body beside it changes with the rock by 6 cm.
