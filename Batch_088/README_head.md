# Batch_088 - Garden path by the iron loggia

Pieces for the garden concept picture: a curved path of worn flags with a small stream beside it, a green iron loggia under ribbed glass, a stone garden house with a clay roof, a heavy gate under a fig tree, planting beds, a garden table. **43 meshes.**

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Path, kerb and stream
All pieces of this group share one origin line: the joint between path and kerb. The run goes along +X, the path lies at y = -2 to 0, the kerb at 0 to 0.20, the stream at 0.20 to 1.30. Walking surface z = 0. The bends turn left by 30 degrees with a radius of 6 m; the next piece starts at (3, 0.804), turned by 30 degrees.

| Piece | Use |
|---|---|
| `0102_GardenFlags_Straight4m`, `_BendLeft30` | the path, 2 m wide |
| `0102_GardenFlags_Court4x4` | wide paving in front of the terrace; joins the outer edge of the path |
| `0102_GardenFlags_CourtFiller30`, `_CourtWedge30` | close the gaps between straight courts at the bend |
| `0107_MossyKerb_Straight4m`, `_BendLeft30` | rounded long stones with moss between path and stream |
| `0141_GardenRill_Straight4m`, `_BendLeft30` | stream bed with stone lining, 0.5 m of water |
| `0141_GardenRill_Falls4m` | the same with two falls of 0.16 m. **Its far end lies 0.32 m higher**; the water flows towards the origin |
| `0141_GardenRill_Water4m`, `_WaterBend30`, `_WaterFalls4m` | the water for these three, separate meshes |
| `0141_GardenRill_CulvertMouth` | stone mouth where the stream goes under the ground |
| `0141_StreamBoulder_MossCap` | mossy boulder for the bank |

## 2. Loggia and garden room
Raster 2.4 m along +X. Origin on the axis of the first column, terrace floor at z = 0; the path lies 0.45 m lower.

| Piece | Place at | Use |
|---|---|---|
| `0216_GardenLoggia_StartFrame` | 0 | closes the start |
| `0216_GardenLoggia_GlazedBay`, `_DoorBay` | 0, 2.4, 4.8 ... | bays with a column, curved ribs, ribbed glass and a glazed wall; the door bay is open |
| `0216_GardenLoggia_DoorLeaf` | connection points `hinge left`, `hinge right` | two per door bay |
| `0216_GardenLoggia_EndColumn` | 2.4 x number of bays | closes the end |
| `0216_GardenLoggia_Steps` | (3.6, -0.35) for a door in the second bay | three steps down to the path |
| `0216_GardenRoom_ClayBay4m8` | 0, 4.8, 9.6 ... | room behind two bays with clay roof |
| `0216_GardenRoom_StartWall`, `_EndWall` | first and last end | end walls of the room |
| `0280_BracketClock_RoundEars` | on a column, 2.75 m high | two-faced brass clock |

**Glass:** `M_BM_RibbedGlass` is new. Its waves are in the normal map; use the glass of the game with this normal map and roughness 0.20. **Light:** give each lamp of the room a warm point light of about 60 cm reach.

## 3. Garden house
| Piece | Place at | Use |
|---|---|---|
| `0008_GardenHouse_StoneClayHip` | 0, 0, 0 | closed shell, **not enterable**, 12.4 x 7.8 m |
| `0038_ShutterRow_FourLouvred` | (0.95, 0, 3.62) | four pairs of louvred shutters in one frame |
| `0239_LeanToPorch_ClayBraced` | (0.35, 0, -0.18) | porch with braced posts and clay tiles |
| `0277_PorchWashLine_FiveCloths` | under the porch | five cloths on a line |
| `0197_WhiteClimber_HouseCorner` | (12.4, 0, -0.18) | climber round the corner of the house |

## 4. Gate, table and plants
| Piece | Use |
|---|---|
| `0215_GardenGate_HeavyRingLatch`, `0215_GardenPier_RoughBlocks` | gate 1.30 m wide, turns about its origin; the pier has two iron pins and the connection point `gate` |
| `0271_GardenTable_EndBoards2m`, `0310_GardenChair_SlatBack` | grey oak table and chair |
| `0202_PlanterWall_Straight2m4`, `_Curve90`, `0202_PlanterBed_Soil2m4`, `_SoilQuarter` | low bed walls of rough stones and the soil behind them |
| `0166_FigTree_BroadLeavesOverPath` | old fig; one limb reaches 3.6 m out over the path |
| `0166_CitrusTree_ClayPot` | citrus tree in a pot |
| `0171_GardenShrub_FreshGreen`, `0188_Rosemary_TallPaleBlue`, `0193_WhiteFlowers_Cushion` | plants for beds and bank |

