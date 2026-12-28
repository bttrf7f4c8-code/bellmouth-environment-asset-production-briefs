# Batch_076 - The town in the distance

29 light far views for the backgrounds of the concept pictures: a **harbour town on its hill**, **harbour works, ships and a mole**, **landmarks and bridges**, **farm land, woods and hills**, and **smoke**.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it shows from far away.

**Backdrops only.** They have no collision, no interiors and no small parts. Every piece names the distance it was made for (60 to 300 m); closer than that you see flat window pictures. Where a piece exists as a near model, the notes name it, so that you can change over from one to the other.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture.

Yaw is given for Blender; **in Unreal it has the opposite sign**.

## 1. Build the town
Quay level z = 0, water line -1.6, as in the harbour batches. All fronts look to -Y, towards the sea.
| Piece | Place | Remark |
|---|---|---|
| `FarTown_QuayRow72m` | first, along the water | next one 72 m further along X |
| `FarTown_Warehouses54m` | beside it on the same quay line, or up to 12 m in front of it | 34 m deep. A hillside block behind it must start at least 34 m from its quay edge |
| `FarTown_HillBlock_Dense`, `_Square`, `_Gardens` | first row on the point `hill` of the quay row (22 m back, 3 m up) | 60 x 48 m each, side by side in any order. The next row goes 48 m back and 20 m up |
| `FarTown_HillEdge_Left`, `_Right` | at -X and at +X of each row of blocks | the houses end, trees begin. The two are mirrored in layout, with different houses |
| `FarTown_CouncilHall`, `FarLandmark_ClockTower` | above the last row; at the quay | landmarks: use each only once |
| `FarHarbour_EngineHall`, `_ShipHall`, `_Crane_JibUp`, `_Crane_JibOut` | on the quay line | smoke card on the point `smoke` of the engine hall |
| `FarHarbour_Mole72m`, `_Steamer`, `_FishingFleet`, `_BoatUnderSail` | on the water, z = -1.6 | their z = 0 is the water line |
| `FarHill_Wooded300m`, `FarHill_Fields280m` | behind the houses, foot at about z = -2 | they may run through under the blocks. Both are open at the back |

The finished example is in `validation/scenes/harbour/placements.csv`, with Unreal values.

## 2. Farm country
`FarTown_Farm`, `FarFields_Terraces64m` (repeats every 64 m), `FarFields_Glasshouses`, `FarTrees_BroadGroup`, `FarTrees_NarrowRow48m` and the hills stand on the landscape. Their skirts go 0.6 to 4 m into the ground, so uneven ground is no problem. The bridges `FarBridge_StoneFiveArches`, `FarBridge_IronArch` and `FarBridge_PipeSuspension` have z = 0 on their road; the foot of the piers is 7 to 12.4 m lower.

## 3. Smoke
`FarSmoke_Stack30m` is two crossed cards with a still picture of smoke; for house chimneys scale it to 0.3 (9 m). It drifts to +X; turn all of them the same way, the way the wind blows. The two cards stand 14 degrees to both sides of +X, so they read as one plume; seen exactly along the wind the plume is narrow. Move them in the material (pan slowly upwards, fade at the edges) or replace them with an effect of your own.
