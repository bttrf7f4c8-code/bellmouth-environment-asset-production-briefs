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

