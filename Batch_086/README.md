# Batch_086 - Fields by the river

Pieces for the farm concept picture: boulder walls and a stone-lined water channel with a sluice, dense crops, vines on split stakes, market tents and the row of old stone houses across the river. **29 meshes.**

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Water channel with boulder banks
Everything repeats in lengths of 4 m along +X, the way the water runs. The middle of the channel is y = 0; the upper edges of the banks are 1.7 m apart.

| Piece | Place at | What it is |
|---|---|---|
| `1211_BoulderChannel_Bank4m` | left bank (seen with the water) at y = +0.85, yaw 0; right bank at the far end, y = -0.85, yaw 180 | mossy boulders, leaning back, grass strip behind |
| `1211_BoulderChannel_Bed4m` | 0, 0, 0 | muddy bed with round stones |
| `1211_BoulderChannel_Water4m` | 0, 0, 0; above a sluice +0.27, below it -0.23 | water, surface at -0.55 m |
| `1211_BoulderChannel_SluiceGate` | at a joint, middle of the gate at 0 | stone posts, rusty frame, plank gate, screw with hand wheel |
| `1211_BoulderChannel_SluiceWater` | same as the gate | the water that shoots out under the gate |

**Bends.** One bend turns the channel by 38.2 degrees to the left, radius 6.85 m in the middle; its end lies at x = 4.236, y = 1.467 with yaw 38.2.

| Piece | Bend to the left | Bend to the right |
|---|---|---|
| `_BendBed`, `_BendWater` | at the start, yaw of the channel | at the **end** of the bend, yaw + 180 |
| `_BendInnerBank` | left bank, at the start, y = +0.85 | right bank, at the end, yaw + 180 |
| `_BendOuterBank` | right bank, at the end, yaw + 180 | left bank, at the start, y = +0.85 |

The gate does not move. The stone posts stand behind the banks, so no bank has to be cut.

## 2. Field wall
`1213_FieldWall_MossBoulders4m`: low dry wall of round stones, finished on both sides, 0.85 m high. Put the lengths end to end; it goes 0.16 m into the ground.

## 3. Crops
| Piece | Use |
|---|---|
| `1207_ChardRow_RuffledMix4m` | row of chard with its soil; rows 0.8 to 1.0 m apart, turn every second one |
| `1207_ChardPlant_RedRibs`, `_BroadGreen` | single plants for gaps and row ends |
| `1207_BushBeanRow_InFlower4m` | low beans in flower with their soil |
| `1209_CaneRow_SplitStakesDense4m` | climbers on split chestnut stakes and two wires; rows 1.6 m or more apart |
| `1208_BeanRow_GlasshouseDense3m` | climbing beans on canes, fits the 3 m bays of the long glasshouse in Batch_084 |
| `1210_FieldStake_SplitChestnut` | single stake |
| `1193_PurpleSpikes_BankClump` | purple flower spikes for the banks |
| `1216_LongGlasshouse_PottingBench` | bench with seed trays and pots |
| `1361_FieldCrate_YoungGreens`, `_YoungGreensOnTop` | slatted crate with young plants, and a stack of two |
| `0166_PearTree_LongLimb` | old pear tree with ripe fruit, 4.4 m high; its long limb reaches 3.2 m towards +X and frames a view |

Plants have no collision, except the trunk and the long limb of the pear tree. Those above 20,000 triangles are for Nanite.

## 4. Market tents
`1378_MarketTent_PitchedCream` and `1378_MarketTent_LeanToCream`: cream canvas on crooked poles with plank counters. The boards are empty; the goods of Batches 013, 038 and 062 fit on them.

## 5. River houses
Closed shells, **not enterable**, outside only. The walls carry the town stone as a texture. Fronts look to -Y.

| Piece | Triangles | What it is |
|---|---|---|
| `1009_RiverHouse_ShutteredLoft` | 107,325 | three storeys, boarded loft with a row of teal shutters, balcony under an awning |
| `1007_RiverHouse_ClayGable` | 105,294 | low clay gable, lower part on the right |
| `1009_RiverHouse_PaleTall` | 81,678 | narrow, stone below, pale plaster above |
| `1007_RiverHouse_LeanToShop` | 72,996 | low, slate roof, shop under a clay lean-to |
| `1008_RiverHouse_TwoRoofs` | 112,468 | two houses grown together |

## 6. The layout
`validation/scenes/farm/` holds the farm of the concept picture as a layout file with the positions of all 455 pieces (18,039,683 triangles); `previews/_assembly_farm_*.png` are its pictures. It replaces the farm of Batch_084. What still differs from the concept picture:

* **Glasshouse:** it stands closer and looks bigger than in the concept picture; one long roof instead of several houses in a row. The glass is milky, not clear.
* **Crops:** fewer kinds of plants, and less bare soil between the rows. The path between crops and vines, with the hand cart, cannot be seen from this camera.
* **River:** only one arch of the stone bridge can be seen (the second one is behind the glasshouse), and the market is mostly hidden by the pear tree.
* **Hills:** one steep wooded hill behind the town instead of long, layered slopes with rocks. The trees on it are flat tree pictures.
* **Life:** no people; the library has none.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1213_FieldWall_MossBoulders4m | companion | 4.33 x 1.47 x 1.18 | 4 x 0 x 0 | 31,090 | 1 | start of the wall on its centre line, z = 0 at ground level |
| ORRA-1211_BoulderChannel_Bank4m | companion | 4.24 x 1.34 x 1.46 | 4 x 0 x 0 | 19,249 | 1 | start of the length on the upper edge of the wall, z = 0 at field level; the water is at -Y, the field at +Y |
| ORRA-1211_BoulderChannel_BendOuterBank | companion | 5.51 x 2.66 x 1.46 | one-off | 21,613 | 4 | start of the bend on the upper edge of the wall, z = 0 at field level; the water is at -Y, the field at +Y |
| ORRA-1211_BoulderChannel_BendInnerBank | companion | 3.8 x 2.04 x 1.41 | one-off | 18,817 | 4 | start of the bend on the upper edge of the wall, z = 0 at field level; the water is at -Y, the field at +Y |
| ORRA-1211_BoulderChannel_Bed4m | companion | 4 x 1.48 x 0.23 | 4 x 0 x 0 | 7,500 | 1 | start of the length on the centre line of the channel, z = 0 at field level |
| ORRA-1211_BoulderChannel_Water4m | companion | 4 x 1.52 x 0.02 | 4 x 0 x 0 | 4,800 | 0 | same as the bed: start of the length on the centre line of the channel, z = 0 at field level |
| ORRA-1211_BoulderChannel_BendBed | companion | 4.69 x 2.77 x 0.24 | one-off | 8,920 | 4 | start of the bend on the centre line of the channel, z = 0 at field level |
| ORRA-1211_BoulderChannel_BendWater | companion | 4.71 x 2.82 x 0.02 | one-off | 5,460 | 0 | same as the bed of the bend: start on the centre line of the channel, z = 0 at field level |
| ORRA-1207_ChardPlant_RedRibs | companion | 1.01 x 1.1 x 0.65 | one-off | 6,795 | 0 | where the plant leaves the soil |
| ORRA-1207_ChardPlant_BroadGreen | companion | 1.1 x 1.17 x 0.77 | one-off | 6,965 | 0 | where the plant leaves the soil |
| ORRA-1207_ChardRow_RuffledMix4m | companion | 4.64 x 1.19 x 0.79 | 4 x 0.8 x 0 | 30,006 | 0 | start of the row on its centre line, mean ground level |
| ORRA-1207_BushBeanRow_InFlower4m | companion | 4.3 x 0.83 x 0.59 | 4 x 0.7 x 0 | 14,902 | 0 | start of the row on its centre line, mean ground level |
| ORRA-1209_CaneRow_SplitStakesDense4m | companion | 4.24 x 0.99 x 1.96 | 4 x 0 x 0 | 17,542 | 1 | start of the row on its centre line at ground level |
| ORRA-1208_BeanRow_GlasshouseDense3m | companion | 3.23 x 0.75 x 2.46 | 3 x 0 x 0 | 27,536 | 1 | start of the row on its centre line at ground level |
| ORRA-1216_LongGlasshouse_PottingBench | companion | 2.48 x 0.67 x 1.33 | one-off | 56,910 | 2 | centre of the base |
| ORRA-1361_FieldCrate_YoungGreens | companion | 0.91 x 0.68 x 0.36 | one-off | 13,056 | 1 | centre of the base |
| ORRA-1361_FieldCrate_YoungGreensOnTop | companion | 0.86 x 0.69 x 0.63 | one-off | 24,652 | 1 | centre of the base |
| ORRA-1210_FieldStake_SplitChestnut | companion | 0.13 x 0.07 x 1.7 | one-off | 272 | 1 | ground point of the stake; 0.4 m of it stand in the ground |
| ORRA-1193_PurpleSpikes_BankClump | companion | 0.68 x 0.74 x 1.21 | one-off | 6,047 | 0 | centre on the ground |
| ORRA-1211_BoulderChannel_SluiceGate | companion | 0.65 x 2.47 x 2.24 | one-off | 42,955 | 6 | middle of the gate on the centre line of the channel, z = 0 at field level |
| ORRA-1211_BoulderChannel_SluiceWater | companion | 2.32 x 1.48 x 0.48 | one-off | 10,552 | 0 | same as the sluice: middle of the gate on the centre line of the channel, z = 0 at field level |
| ORRA-1378_MarketTent_PitchedCream | companion | 5 x 4.51 x 3.02 | one-off | 26,868 | 6 | centre on the ground |
| ORRA-1378_MarketTent_LeanToCream | companion | 4.19 x 3.29 x 2.71 | one-off | 16,204 | 6 | centre on the ground |
| ORRA-1009_RiverHouse_ShutteredLoft | companion | 12.15 x 10.68 x 13.53 | one-off | 108,745 | 31 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1007_RiverHouse_ClayGable | companion | 11.81 x 10.07 x 9.51 | one-off | 105,294 | 24 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1009_RiverHouse_PaleTall | companion | 6.99 x 9.43 x 12.14 | one-off | 82,778 | 13 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1007_RiverHouse_LeanToShop | companion | 9.65 x 9.61 x 9.03 | one-off | 72,996 | 23 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1008_RiverHouse_TwoRoofs | companion | 12.59 x 9.13 x 11.03 | one-off | 112,468 | 25 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0166_PearTree_LongLimb | companion | 4.73 x 3.34 x 4.81 | one-off | 158,452 | 2 | middle of the trunk at ground level (z = 0); the long limb reaches 3.2 m towards +X |

### Notes per asset

* **ORRA-1213_FieldWall_MossBoulders4m**: Low dry wall of round, mossy boulders, both sides finished, 0.85 m high and 0.8 m thick. Lengths follow each other every 4 m; their ends interlock like any two stones, so leave no gap. It reaches 0.16 m into the ground.
* **ORRA-1211_BoulderChannel_Bank4m**: Bank of the water channel: mossy boulders, 1.1 m high, leaning back, with a grassy strip behind them. For the other bank turn it by 180 degrees. A channel 1.7 m wide between the upper edges fits ORRA-1211_BoulderChannel_Bed4m, the water and the sluice.
* **ORRA-1211_BoulderChannel_BendOuterBank**: Outer bank of a bend: 5.13 m along the upper edge, radius 7.7 m, turns right by 38.2 degrees; belongs to ORRA-1211_BoulderChannel_BendInnerBank.
* **ORRA-1211_BoulderChannel_BendInnerBank**: Inner bank of a bend: 4 m along the upper edge, radius 6.0 m, turns left by 38.2 degrees. Together with ORRA-1211_BoulderChannel_BendOuterBank on the other side (from its own start, so turned by 180 degrees plus the bend) it leaves the same 1.7 m between the upper edges as the straight lengths.
* **ORRA-1211_BoulderChannel_Bed4m**: Muddy bed with round stones for the channel between two boulder banks, 0.9 to 1.0 m deep.
* **ORRA-1211_BoulderChannel_Water4m**: Water of the channel, surface at -0.55 m, small ripples along +X. Above a sluice put it at z = +0.27, below one at -0.23.
* **ORRA-1211_BoulderChannel_BendBed**: Bed for a bend of the channel, radius 6.85 m in the middle, turns left by 38.2 degrees; for a bend to the right start from its other end.
* **ORRA-1211_BoulderChannel_BendWater**: Water for ORRA-1211_BoulderChannel_BendBed, surface at -0.55 m.
* **ORRA-1207_ChardPlant_RedRibs**: Single chard with red ribs, 0.65 m high and 1.0 to 1.1 m across. No collision.
* **ORRA-1207_ChardPlant_BroadGreen**: Single broad-leaved chard with pale ribs, 0.77 m high and 1.1 to 1.2 m across. No collision.
* **ORRA-1207_ChardRow_RuffledMix4m**: Row of chard, 4 m, red and green ribs mixed, with its strip of loosened soil. Rows stand 0.8 m apart; turn every second one by 180 degrees (then its pivot is at the far end). No collision.
* **ORRA-1207_BushBeanRow_InFlower4m**: Low row of bush beans in flower, 4 m, 0.4 m high, with its soil. Fills the ground between the chard and the path. No collision.
* **ORRA-1209_CaneRow_SplitStakesDense4m**: Dense row of climbers on split chestnut stakes and two iron wires, 4 m, 1.5 m high, stakes 1 m apart. Rows stand 1.6 m or more apart.
* **ORRA-1208_BeanRow_GlasshouseDense3m**: Dense row of climbing beans on canes, 3 m, 2.3 m high, with its soil. Fits the 3 m bays of the long glasshouse ORRA-1216 of Batch_084.
* **ORRA-1216_LongGlasshouse_PottingBench**: Potting bench, 2.4 x 0.66 m, 0.84 m high: three seed trays, five pots, empty pots nested on the shelf. For the glasshouse; stand it with the back to the panes.
* **ORRA-1361_FieldCrate_YoungGreens**: Slatted field crate, 0.62 x 0.42 x 0.27 m, full of young leafy plants.
* **ORRA-1361_FieldCrate_YoungGreensOnTop**: Two field crates on top of each other, 0.56 m, the upper one full of leafy plants, as beside the glasshouse door.
* **ORRA-1210_FieldStake_SplitChestnut**: Single stake split from a chestnut round, 1.28 m above ground. Turn and lean each one a little: roll and pitch up to 5 degrees.
* **ORRA-1193_PurpleSpikes_BankClump**: Clump of tall purple flower spikes, 1.1 m, with narrow leaves and grass at the foot. For the banks, among the cream umbels ORRA-1193. No collision.
* **ORRA-1211_BoulderChannel_SluiceGate**: Sluice for the channel with boulder banks: stone posts, rusty iron frame, plank gate drawn up 9 cm, screw and hand wheel. The banks run through behind the posts, so it can stand anywhere on a length of 4 m, best at a joint. Water runs along +X: upper water at z = -0.28, lower water at -0.78 (put ORRA-1211_BoulderChannel_Water4m at +0.27 above and at -0.23 below the gate). The gate does not move.
* **ORRA-1211_BoulderChannel_SluiceWater**: Water shooting out under the gate of ORRA-1211_BoulderChannel_SluiceGate, over the sill and into the lower water at -0.78. Its foam lies just above the plain water piece.
* **ORRA-1378_MarketTent_PitchedCream**: Market tent, 3.4 x 2.7 m, ridge 2.8 m, cream canvas on crooked poles, plank counter with a cloth in front (0.82 m) and a second table behind. Put the goods of Batches 013, 038 and 062 on the boards.
* **ORRA-1378_MarketTent_LeanToCream**: Lean-to market tent, 2.9 x 2.1 m, high side 2.5 m to the front, cloth at the back, plank counter 0.80 m high. Stands beside ORRA-1378_MarketTent_PitchedCream or against a wall.
* **ORRA-1009_RiverHouse_ShutteredLoft**: Closed shell, NOT enterable. Three storeys, slate gable, boarded loft with a row of teal shutters, balcony under a canvas awning, broad chimney; lower part on the right. Walls carry the town stone of Batch_085 as a texture (its houses near the player are laid block by block). Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower. About 109k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1007_RiverHouse_ClayGable**: Closed shell, NOT enterable. Low clay gable towards the street, lower part on the right with its own roof, three chimneys. Walls carry the town stone of Batch_085 as a texture (its houses near the player are laid block by block). Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower. About 105k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1009_RiverHouse_PaleTall**: Closed shell, NOT enterable. Narrow three-storey house, stone below, pale plaster above, clay roof, awning over the shop window. Walls carry the town stone of Batch_085 as a texture (its houses near the player are laid block by block). Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower.
* **ORRA-1007_RiverHouse_LeanToShop**: Closed shell, NOT enterable. Low house with a hipped slate roof and a shop under a clay lean-to. Walls carry the town stone of Batch_085 as a texture (its houses near the player are laid block by block). Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower.
* **ORRA-1008_RiverHouse_TwoRoofs**: Closed shell, NOT enterable. Two houses grown together: clay roof along the street, a taller slate-roofed part on the right. Walls carry the town stone of Batch_085 as a texture (its houses near the player are laid block by block). Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower. About 112k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0166_PearTree_LongLimb**: Old pear tree, 4.4 m high: mossy leaning trunk 0.35 m thick, open crown and one long low limb towards +X, 30 ripe pears on curved stalks. For the edge of a field, a bank or the near corner of a view; turn the limb over the path or the water.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CastIron_RustBrown | 1.0 | 1024 px | 2.6 x 1.55 x 1, everywhere |
| M_BM_ChardLeaf | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GrassSoil | 2.0 | 2048 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_FieldStone | 2.0 | 2048 px | 0.96 x 0.9 x 0.8, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_TownTeal | 1.0 | 1024 px | 0.05 x 0.15 x 0.145, painted area only (ORM blue) |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RiverStone | 1.0 | 1024 px |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_MarketCream | 1.0 | 1024 px | 1.1 x 0.97 x 0.7, everywhere |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_BenchGrey | 2.0 | 2048 px | 0.8 x 0.76 x 0.68, everywhere |
| M_BM_TimberWeathered_PoleBrown | 2.0 | 2048 px | 0.72 x 0.6 x 0.47, everywhere |
| M_BM_TimberWeathered_WetDark | 2.0 | 2048 px | 0.42 x 0.36 x 0.31, everywhere |
| M_BM_TownMasonry | 4.0 | 2048 px |  |
| M_BM_TownStone | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | 1024 px |  |
| M_BM_WaterSurface | 1.0 | 1024 px |  |
| M_BM_WaterfallSheet | 2.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 20 passed clean, 9 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1211_BoulderChannel_BendInnerBank: pivot: origin is 0.031 m outside the bounds
* ORRA-1211_BoulderChannel_Bed4m: pivot: origin is 0.828 m outside the bounds
* ORRA-1211_BoulderChannel_Water4m: pivot: origin is 0.540 m outside the bounds
* ORRA-1211_BoulderChannel_BendBed: pivot: origin is 0.814 m outside the bounds
* ORRA-1211_BoulderChannel_BendWater: pivot: origin is 0.540 m outside the bounds
* ORRA-1211_BoulderChannel_SluiceWater: pivot: origin is 0.319 m outside the bounds
* ORRA-1378_MarketTent_PitchedCream: texel_density: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies
* ORRA-1378_MarketTent_LeanToCream: texel_density: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies
* ORRA-0166_PearTree_LongLimb: normals: 0 zero-length/non-finite, 1.09% of corners oppose their face

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_WaterClear` and the other water surfaces are a stand-in; use the water material of the game.
* Leaves and canvas are two-sided and need no opacity mask; the leaves are cut out as real shapes.
* New tints, that is the plain material times a colour: `M_BM_CastIron_RustBrown`, `M_BM_LimestoneWeathered_FieldStone`, `M_BM_SailCanvas_MarketCream`, `M_BM_TimberWeathered_BenchGrey`, `_PoleBrown` and `_WetDark`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_farm_*.png` are Blender renders with stand-in water, haze and ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 29 files, 20 without a remark, 9 with a notice, no failure. The notices: six channel pieces have their origin up to 0.54 m outside the body on purpose (bed, water and inner bank are placed at the origin of the channel); the rope on the two market tents has 2.8 times finer texture than usual; the shading directions of `0166_PearTree_LongLimb` (see below).
* **Direction of the faces:** 29 of 29 as meant.
* **Faces in the same plane:** two files. On `1008_RiverHouse_TwoRoofs` two places below the ground (114 cm2 in all, 0.55 m and more under floor level). On `1009_RiverHouse_ShutteredLoft` corner stones share a plane with the wall in three places (228 cm2 in all, the largest near the ground on the right side). Both carry the same stone; close up they could flicker.
* **Looking in from outside:** 22 of 29 closed. The three chard pieces (11.2 to 16.9 % of the view rays) are single, two-sided leaves. The field wall (1.8 %) and the three banks (0.5 to 0.8 %) are open where the next length joins.
* **Wrong corners in flat faces:** two of 194 faces have a slight inward corner, 8 mm deep, on walls of `1007_RiverHouse_ClayGable` and `1008_RiverHouse_TwoRoofs`.
* **Grain across the wood:** one of 8 long boards, a strip of roof boards on `1009_RiverHouse_ShutteredLoft`, seen from below only.
* **The layout:** tested on the collision bodies and then on the visible meshes, with each intended kind of overlap named (the list `MEANT` in `scenes.py`): no other two pieces stand in each other. 31 pairs overlap as meant. The largest are houses of the river town whose roof edges reach up to 0.45 m into the neighbour (their walls touch by 4 cm at most); the rest are bridge stones, sluice posts behind the banks, bays of the glasshouse and climbers that grow into each other. Pieces without a collision body (most plants) are not part of this test. The two measured joints meet with 0.00 mm between them. `tools/placement/ground_check.py` compared 319 plants and stones with the ground: none hangs free or is buried. The layout was not walked through.

## Known weak points

* **The picture is still not the concept picture.** Section 6 says where it differs.
* The channel needs the terrain cut out under it. The layout uses a trench 2.44 m wide and 1.45 m deep along the middle line. The banks have only a narrow strip of grass behind them.
* Bends come in one radius only (6.85 m, 38.2 degrees).
* The river houses are for a distance of 20 m and more. Their stone is a texture; next to the player use the houses of Batch_085.
* `0166_PearTree_LongLimb` has 158,000 triangles and no lighter levels. On 1.09 % of its triangle corners the shading direction points away from the face (leaves that are shaded softly on purpose).
* The chard rows repeat every 4 m. Turn every second row and mix in single plants.
* Nobody has measured what the layout costs in the game. With about 18 million triangles it is heavy.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.

## Corrections

**29 December 2026.** `1009_RiverHouse_PaleTall`, `1009_RiverHouse_ShutteredLoft`, `1378_MarketTent_LeanToCream`, `1378_MarketTent_PitchedCream`: small parts ended a few millimetres to centimetres short of what carries them. They touch now. Meshes and previews of these pieces are new; pivots, module sizes and materials are unchanged.
