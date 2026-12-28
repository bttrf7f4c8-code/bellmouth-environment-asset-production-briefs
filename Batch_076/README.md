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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1009_FarTown_QuayRow72m | companion | 72.44 x 22.12 x 23.11 | 72 x 22 x 0 | 4,001 | 0 | start of the quay edge at quay level (z = 0); the front looks to -Y, the stone face goes down to -4.4 m |
| ORRA-1010_FarTown_HillBlock_Dense | companion | 60 x 48.51 x 33.87 | 60 x 48 x 0 | 6,630 | 0 | start corner of the lowest lane (z = 0); the ground goes down to -4 m in front; the hill climbs towards +Y |
| ORRA-1010_FarTown_HillBlock_Square | companion | 60 x 48.55 x 33.93 | 60 x 48 x 0 | 5,097 | 0 | start corner of the lowest lane (z = 0); the ground goes down to -4 m in front; the hill climbs towards +Y |
| ORRA-1010_FarTown_HillBlock_Gardens | companion | 60 x 49.03 x 31.22 | 60 x 48 x 0 | 4,457 | 0 | start corner of the lowest lane (z = 0); the ground goes down to -4 m in front; the hill climbs towards +Y |
| ORRA-1010_FarTown_HillEdge_Right | companion | 44 x 48.06 x 37.23 | one-off | 3,707 | 0 | corner that meets the lowest lane of the block (z = 0); the piece runs to +X |
| ORRA-1010_FarTown_HillEdge_Left | companion | 44 x 48.06 x 37.01 | one-off | 3,981 | 0 | corner that meets the lowest lane of the block (z = 0); the piece runs to -X |
| ORRA-1013_FarTown_Warehouses54m | companion | 54 x 34.12 x 21.16 | 54 x 34 x 0 | 853 | 0 | start of the quay edge at quay level (z = 0); the front looks to -Y |
| ORRA-1012_FarTown_CouncilHall | companion | 46.7 x 26.2 x 31.6 | one-off | 996 | 0 | middle of the front wall at hall floor (z = 0); podium goes down to -4 m; the front looks to -Y |
| ORRA-1014_FarTown_Farm | companion | 52 x 41 x 13.18 | one-off | 2,324 | 0 | middle of the front wall of the house at yard level (z = 0) |
| ORRA-1093_FarHarbour_Crane_JibUp | companion | 15.93 x 11.94 x 29.26 | one-off | 642 | 0 | centre of the stone base at quay level (z = 0) |
| ORRA-1093_FarHarbour_Crane_JibOut | companion | 14.04 x 24.2 x 21.81 | one-off | 642 | 0 | centre of the stone base at quay level (z = 0) |
| ORRA-1260_FarHarbour_EngineHall | companion | 60 x 38.25 x 35.5 | one-off | 3,492 | 0 | middle of the harbour front at quay level (z = 0), front to -Y |
| ORRA-1094_FarHarbour_ShipHall | companion | 26.6 x 75.01 x 23.43 | one-off | 1,744 | 0 | middle of the open mouth at floor level (z = 0), mouth to -Y; the slipway goes down to -5.2 m |
| ORRA-1405_FarHarbour_Steamer | companion | 50.37 x 8 x 20.4 | one-off | 558 | 0 | amidships on the water line (z = 0), bow to +X |
| ORRA-1406_FarHarbour_FishingFleet | companion | 37.9 x 16.83 x 11.51 | one-off | 1,948 | 0 | water line (z = 0) of the first boat; bows along X |
| ORRA-1406_FarHarbour_BoatUnderSail | companion | 12.07 x 3.49 x 11.57 | one-off | 318 | 0 | amidships on the water line (z = 0), bow to +X |
| ORRA-1098_FarHarbour_Mole72m | companion | 74.06 x 17.94 x 19.05 | one-off | 1,194 | 0 | shore end on the mean water line (z = 0); the mole runs to +X, the parapet stands on the +Y side; foot at -5 m |
| ORRA-1280_FarLandmark_ClockTower | companion | 8.26 x 8.26 x 39.7 | one-off | 940 | 0 | centre of the tower at the sill of the gate (z = 0); foot at -5 m, gate to -Y |
| ORRA-1096_FarLandmark_HeadlandBell | companion | 40 x 36 x 21.66 | one-off | 1,066 | 0 | centre of the drum at its door sill (z = 0); door to -Y |
| ORRA-1116_FarBridge_StoneFiveArches | companion | 63 x 10.2 x 11.45 | one-off | 1,608 | 0 | middle of the bridge at road level (z = 0); foot of the piers at -10 m |
| ORRA-1116_FarBridge_IronArch | companion | 58 x 9.7 x 24 | one-off | 2,714 | 0 | middle of the arch at road level (z = 0); foundations at -12.4 m |
| ORRA-1117_FarBridge_PipeSuspension | companion | 83.2 x 6.8 x 16.71 | one-off | 2,216 | 0 | middle of the span at board level (z = 0); feet at -7 m |
| ORRA-1162_FarTrees_BroadGroup | companion | 43.64 x 29.11 x 11.73 | one-off | 3,550 | 0 | middle of the group on the ground (z = 0); trunks go down to -0.6 m |
| ORRA-1165_FarTrees_NarrowRow48m | companion | 48.31 x 2.2 x 14.73 | one-off | 1,050 | 0 | middle of the row on the ground (z = 0) |
| ORRA-1140_FarHill_Wooded300m | companion | 300 x 130.56 x 78.52 | one-off | 26,560 | 0 | middle of the front foot at ground level (z = 0); the hill rises towards +Y, its rim goes down to -3 m |
| ORRA-1140_FarHill_Fields280m | companion | 280 x 150 x 45.96 | one-off | 6,388 | 0 | middle of the front foot at ground level (z = 0); the hill rises towards +Y |
| ORRA-1207_FarFields_Terraces64m | companion | 64 x 45 x 26.48 | 64 x 45 x 0 | 2,106 | 0 | front corner of the lowest terrace (z = 0); wall goes down to -3 m, the slope climbs towards +Y |
| ORRA-1216_FarFields_Glasshouses | companion | 31.2 x 26 x 7.16 | one-off | 192 | 0 | middle of the front edge at ground level (z = 0) |
| ORRA-1260_FarSmoke_Stack30m | companion | 29.11 x 12.27 x 30 | one-off | 4 | 0 | source of the smoke; it drifts to +X |

### Notes per asset

* **ORRA-1009_FarTown_QuayRow72m**: Harbour front of 72 m; copies follow each other every 72 m. The first hillside block goes on the point 'hill' behind it. Backdrop only, not enterable: keep it at least 120 m from the player.
* **ORRA-1010_FarTown_HillBlock_Dense**: Hillside quarter of 60 x 48 m that climbs 20 m in four terraces: rows of houses, lanes, one stair. The three hillside blocks fit side by side and one above the other (0, 48, 20). Backdrop only, not enterable: keep it at least 180 m from the player.
* **ORRA-1010_FarTown_HillBlock_Square**: Hillside quarter with a square under trees, a fountain and a meeting house with a wooden lantern on its roof. Same size and joints as the other hillside blocks. Backdrop only, not enterable: keep it at least 180 m from the player.
* **ORRA-1010_FarTown_HillBlock_Gardens**: Looser quarter for the upper part of the town: single houses, vegetable beds, a glasshouse, cypresses. Same size and joints as the other hillside blocks. Backdrop only, not enterable: keep it at least 180 m from the player.
* **ORRA-1010_FarTown_HillEdge_Right**: Edge of the town, 44 x 48 m: the terraces end in a wooded slope. Goes on the +X end of a hillside block. Backdrop only, not enterable: keep it at least 180 m from the player.
* **ORRA-1010_FarTown_HillEdge_Left**: Edge of the town, 44 x 48 m: the terraces end in a wooded slope. Goes on the -X end of a hillside block. Backdrop only, not enterable: keep it at least 180 m from the player.
* **ORRA-1013_FarTown_Warehouses54m**: Five gabled warehouses behind the quay edge, hoist beams under the gables, crates on the quay. Joins the quay row on the same quay line. Backdrop only, not enterable: keep it at least 120 m from the player.
* **ORRA-1012_FarTown_CouncilHall**: Council hall as a landmark above the roofs: arcade, copper-green hipped roof, lit lantern, 27 m to the tip. No emblem and no writing. Backdrop only, not enterable: keep it at least 150 m from the player.
* **ORRA-1014_FarTown_Farm**: Farm for the slopes outside the town: stone house, barn, granary on posts, vegetable beds, orchard on a mound of 52 x 41 m with its rim 3 m down. Backdrop only, not enterable: keep it at least 120 m from the player.
* **ORRA-1093_FarHarbour_Crane_JibUp**: Harbour crane for the far quay, jib at 62 degrees, 27 m high. Backdrop only, not enterable: keep it at least 100 m from the player.
* **ORRA-1093_FarHarbour_Crane_JibOut**: Harbour crane for the far quay, jib at 34 degrees, 20 m high. Backdrop only, not enterable: keep it at least 100 m from the player.
* **ORRA-1260_FarHarbour_EngineHall**: Engine hall of the harbour works, 54 x 20 m, glass barrel roof up to 18 m, brick stack of 30 m; its smoke card goes on the point 'smoke'. The hall you can walk to is PumpHall_* (1260). Backdrop only, not enterable: keep it at least 150 m from the player.
* **ORRA-1094_FarHarbour_ShipHall**: Ship hall of green iron and glass, 25 x 48 m and 17 m high, open to the water, with a slipway and a planked hull inside. Far view of YardHall_* (1094). Backdrop only, not enterable: keep it at least 150 m from the player.
* **ORRA-1405_FarHarbour_Steamer**: Steam freighter for the roadstead and the far quay, 47 m. Far view of CargoSteamer (1405). Backdrop only, not enterable: keep it at least 100 m from the player.
* **ORRA-1406_FarHarbour_FishingFleet**: Seven moored fishing boats, two rowing boats, three buoys on 38 x 16 m of water. Far view of the boats 0406 to 0408. Backdrop only, not enterable: keep it at least 90 m from the player.
* **ORRA-1406_FarHarbour_BoatUnderSail**: Fishing boat under red-brown sails, 11.5 m. For the sea outside the harbour. Backdrop only, not enterable: keep it at least 90 m from the player.
* **ORRA-1098_FarHarbour_Mole72m**: Mole with a light at its head, 73 m, deck 2.6 m above mean water, light at 12 m. Far view of Mole8m and MoleHead (1098). Backdrop only, not enterable: keep it at least 90 m from the player.
* **ORRA-1280_FarLandmark_ClockTower**: Horned clock tower, 34.7 m to the tips. Far view of ClockTower_* (1280) with the same proportions, so that both can stand for the same tower. Backdrop only, not enterable: keep it at least 120 m from the player.
* **ORRA-1096_FarLandmark_HeadlandBell**: Headland bell between two horns on a stone drum, on a grassy head of 40 x 36 m whose rim lies 7 m down. Far view of HeadlandBell_* (1096). Backdrop only, not enterable: keep it at least 100 m from the player.
* **ORRA-1116_FarBridge_StoneFiveArches**: Stone bridge of five arches, 65 m, for a river mouth or a valley. Far view of StoneBridge_* (1116). Backdrop only, not enterable: keep it at least 100 m from the player.
* **ORRA-1116_FarBridge_IronArch**: Iron arch of 24 m between two gate towers, 58 m with the land arches. Far view of ArchBridge_* (1116). Backdrop only, not enterable: keep it at least 100 m from the player.
* **ORRA-1117_FarBridge_PipeSuspension**: Suspension bridge with the water main: span 48 m, 83 m over all. Far view of PipeBridge_Long_* (1117). Backdrop only, not enterable: keep it at least 100 m from the player.
* **ORRA-1162_FarTrees_BroadGroup**: Group of nineteen broad trees with scrub at the edge, 42 x 26 m. Backdrop only, not enterable: keep it at least 80 m from the player.
* **ORRA-1165_FarTrees_NarrowRow48m**: Row of eleven tall narrow trees, 48 m, 11 to 14 m high: for lanes on the slope and the rim of the airfield. Backdrop only, not enterable: keep it at least 80 m from the player.
* **ORRA-1140_FarHill_Wooded300m**: Wooded hill behind the town, 300 x 130 m, about 55 m high, closed wood with clearings and single trees, open at the back. Backdrop only, not enterable: keep it at least 300 m from the player.
* **ORRA-1140_FarHill_Fields280m**: Farm land behind the coast: nine fields, hedges, two farmhouses on a slope of 280 x 150 m that climbs about 40 m. Backdrop only, not enterable: keep it at least 250 m from the player.
* **ORRA-1207_FarFields_Terraces64m**: Nine garden terraces with walls, beds, vines and a few fruit trees, 64 x 45 m, climbing 14 m. Copies follow each other every 64 m. Backdrop only, not enterable: keep it at least 120 m from the player.
* **ORRA-1216_FarFields_Glasshouses**: Three glasshouses of 28 x 6.6 m on one base, green bars, stone footings. Far view of the greenhouses 0216 and 1216. Backdrop only, not enterable: keep it at least 90 m from the player.
* **ORRA-1260_FarSmoke_Stack30m**: Smoke of a tall stack or a steamer, 30 m, two crossed cards. For a house chimney scale it to 0.3. A still picture: let it fade and pan in the material, or replace it by a Niagara system near the player. Backdrop only, not enterable: keep it at least 60 m from the player.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_FarLeaves | 6.0 | 1024 px |  |
| M_BM_FarPaint | None | 512 px |  |
| M_BM_FarSlope | 32.0 | 1024 px |  |
| M_BM_FarSmoke | 30.0 | 1024 px |  |
| M_BM_FarTown | 24.0 | 2048 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 25 passed clean, 4 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1010_FarTown_HillEdge_Right: uv_area: 33 of 3707 triangles (0.89%) have no UV area
* ORRA-1010_FarTown_HillEdge_Left: uv_area: 33 of 3981 triangles (0.83%) have no UV area
* ORRA-1260_FarHarbour_EngineHall: texel_density: M_BM_LampGlow: 0.299x the density its 1.0 m tile implies
* ORRA-1116_FarBridge_IronArch: texel_density: M_BM_LampGlow: 3.09x the density its 1.0 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **One sheet for all houses:** `M_BM_FarTown` is a single 2048 texture of 24 m width with rows of windows, walls and roofs. `M_BM_FarPaint` holds flat colours for iron, timber, sails and hulls. That keeps every piece to two to six material slots.
* **Lit windows:** `M_BM_LampGlow` is a plain **emissive** colour without textures, the same slot as in the earlier batches. Raise or lower it for the whole town at once.
* **Smoke:** `M_BM_FarSmoke` has its shape in the alpha channel of the colour texture. It must be **translucent and two-sided** (named in the manifest under `two_sided`); as a masked material it gets a hard edge. Use an unlit or non-directional lighting mode, otherwise the side turned away from the sun goes dark.
* `M_BM_FarLeaves` (trees) and `M_BM_FarSlope` (grass, scrub) are opaque and tile.
* The far town shows no snow, no banners, no writing and no emblem.

## Air
In the test pictures a stand-in haze lies between camera and town (about 37 % haze at 500 m). In Unreal your fog does that. Without fog the far pieces look too sharp and too saturated.

## Pictures
`previews/<name>.png` shows each piece from much nearer than it should ever be seen. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the intended distance, with pieces of Batch_002, 004, 069 and 074 in front. Sea, near ground, haze and sky are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository.

## Tests
* **Overlaps:** three test places were put together with near pieces of earlier batches in front: harbour (41 pieces), valley (16) and the kitchen window of Batch_074 (61). No pieces stand in each other by accident; nine pairs of near pieces overlap on purpose, such as window sashes in their frame. The far pieces have no collision, so they were compared by their bounding boxes and looked at in the pictures.
* **Direction of the faces:** 29 of 29 pieces face outward.
* **Places where one sees a face from behind:** 15 pieces have some. Most are planned: the back and the lower edge of hills and town blocks, the smoke cards (two-sided material), and the glass roof of the ship hall, whose inner and outer side lie exactly on each other. On ships and houses it is 0.5 to 1 % of the visible surface.
* **Faces in the same plane:** one piece, 265 cm² in all, where iron ribs of the ship hall in the same flat colour cross.
* **Files:** every FBX was imported again into an empty Blender scene: 29 files, no failure. 4 files carry a notice: some triangles without texture area on the two hill edges, and an unusual texture scale of the lit windows (2).
* **Size:** 90,978 triangles for all 29 pieces together; the largest single piece is listed in the table above.
* **What the checks found and what was corrected before delivery:** all thin iron and timber bars (crane lattice, bridge hangers, ribs, masts) were turned inside out. The preview renderer hides that, Unreal would have shown it. The smoke cards stood so far apart that one plume looked like two. The wooded hill was rebuilt because its tree crowns looked like pebbles. A second, smaller smoke card was only a scaled copy and was taken out.

## Known weak points
* **Made for distance.** Windows, doors and roof tiles are painted into the texture, not modelled. Nearer than the distance named with each piece they look flat. The notes in the manifest name the distance.
* **Thin parts can shimmer.** Crane lattice, rigging, bridge hangers and railings are 10 to 35 cm thick, but at 300 m that is less than one screen pixel. Whether your anti-aliasing copes with that has to be seen in Unreal.
* **The hills are open at the back** and have no underside. Do not place them where the player or a flying camera can look at them from behind.
* `FarTown_HillEdge_Left` and `_Right` share a mirrored layout; houses, trees and colours differ.
* **The wood of `FarHill_Wooded300m`** consists of single crowns with few faces. It is meant for 300 m and more.
* **The smoke stands still.** Two crossed cards show a picture; from straight above and exactly along the wind they give themselves away.
* **Lit windows are fixed** in number and place per piece. When a block is repeated, the same windows are lit again.
* No LODs were made by hand, and there is no collision.
* **Nothing has been opened in Unreal:** fog, colours in your light, Nanite on the lattice parts and frame cost are unverified.
