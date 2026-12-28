# Batch_082 - Second pass on the concept pictures

Batch_080 listed what still differed between the layouts and the concept pictures. This folder holds **39 meshes** made from that list, and ten layouts once more with these pieces in place.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. Woods for the distance, made of tree pictures
The round lumps on the far hills are gone. `bake_tree_cards.py` painted eight trees of this library from two sides each into one texture set (`T_BM_TreeCards_BC` with alpha, `_N`, `_ORM`); no photos, no outside images. The pieces are crossed planes with these pictures.

| Piece | Use |
|---|---|
| `0162_TreePicture_BroadOak`, `0168_..._LowSpreading`, `0173_..._PaleShadeTree`, `0662_..._SlimYoungOak`, `1164_..._RockPine`, `0164_..._SaltPine`, `0165_..._Cypress`, `0171_..._WetlandShrub` | single trees, same pivot and height as the tree they show: last level of detail for it, or loose trees on a far slope |
| `1162_FarWood_Patch44m`, `1162_FarWood_Edge60m` | a wood 44 m across; a strip of wood 60 m long, open side towards -Y |
| `1140_FarHill_WoodedTrees300m` | takes the place of `1140_FarHill_Wooded300m` of Batch_076, same pivot |
| `1140_FarHill_WoodedRidge420m`, `1140_FarHill_ValleySide160m` | a longer ridge; one side of a valley |

**Second edition of the three textures (28 December 2026).** In the first edition every crown was evenly bright. From afar the trees therefore looked like smooth green paddles. The textures now show masses of leaves about two metres across, with bright tops, dark hollows and gaps at the rim. **Only the three `T_BM_TreeCards_*` textures changed**; the meshes, their UVs and the material stay as they were, so replacing the textures is enough. The pictures of the pieces were made anew; the `_assembly_*` pictures in this batch still show the first edition.

**From 80 m on only.** From close by you see that they are flat. Material `M_BM_TreeCards`: *Masked*, two-sided, opacity mask from the alpha of `_BC`, clip value 0.33 to 0.4. Switch off dynamic shadows for the hills.

## 2. Street
* `0101_PaleSettRoad_4m_A`, `_B`: street plates 4 x 4 m of large pale setts, worn smooth. Every other row starts 0.15 m later, so the plates interlock: place them exactly 4.00 m apart, all with the same yaw.
* `1063_BakeryFront_AwningFullWidth`: cream awning over the whole front of `1063_BakeryFront_Front`; takes the place of the narrow one. Place it at x = 3.50, z = 2.42 of the front.
* `1241_WashFountain_ArcadeStart`: closes the left-hand end of the arcade of the wash fountain (`1241_WashFountain_ArcadeBay` of Batch_023). Without it the first pier shows the raw joint face of the bay above its capital. Place it at the same point and yaw as the first bay.
* `0110_DrainageChannel_RunningWater2m`, `0110_DrainageChannel_RunningWater_IntoGrate`: only the water for the stone channel `0110_DrainageChannel` of Batch_001. The last half metre before the grate `0111_DrainGrate` is the second piece.

## 3. Harbour and market
* `1260_PumpHall_OutfallCascade`: white water for `1260_PumpHall_OutfallPipe_Open`, with a ring of foam on the harbour. Takes the place of the plain jet `1260_PumpHall_OutfallWater`. Made for a fall of 0.86 m.
* `0091_NetGallery_Bay3m`, `_EndPost`, `_Cloth3m`: posts and poles in front of a house for drying nets, with a cloth over a bay. Join the bays at `start` and `end`, close the run with the end post. `0091_NetGallery_HangingNetPale`, `_HangingNetRed` hang at the link `net_beam`.
* `0379_MarketCloth_TornCream`: torn sail cloth tied up over a stall by three ropes. The ropes need something to be tied to.
* `0362_FishCounter_SilverMackerelInLumpIce`: takes the place of `0362_FishCounter_MackerelOnIce` of Batch_074, same place and size: slim mackerel with a striped back, clear lumps of ice. `0362_LumpIce_Heap`: ice for the tub `0362_IceTub_Zinc` (z = 0.225 in the tub).

## 4. Garden, table and lamp
* `0641_GardenStream_StoneKerb_Straight2m`, `_CurveR4_22`: a quick little stream between a stone kerb and mossy boulders, on the left of the flag path `0102_FlagPath`. Both share the origin line of the path: put them at the start edge of the path piece with the same yaw; the curve belongs to `0102_FlagPath_CurveR4_22` of Batch_080. Kerb, bed, bank and water are one mesh; the water comes towards you when you walk out along the path. Bed and water are equal at every end, so the pieces join in any order. The ends are open: hide them behind stones or let the stream go into a pipe.
* `0271_TableCloth_BlueStripes_OverTheEdge`: linen cloth with blue stripes that hangs over the long edge of `0271_GardenTable_Planks1m8`: y = -0.418, z = 0.748 of the table, x as you like.
* `1260_PumpHall_BellLamp_GreenCage`: hanging lamp with a green bell and a guard; same pivot and length as `1260_PumpHall_PendantLamp`.

## 5. Pump hall with wide basins
The hall itself (`1260_PumpHall_ArchedBay`, `_EntranceGable`, `_EndWall`, `_FloorBay`, `_WalkBay`) stays as in Batch_023. These pieces take the place of the narrow basins:

| Piece | Where (k = number of the bay, 4 m each) |
|---|---|
| `1260_PumpHall_WideBasin_CurtainBay` | ledge, pier with gate wheel, straight curtain of water, basin floor. One side: x = 4k, y = +4.25, yaw 0. Other side: x = 4k + 4, y = -4.25, yaw 180. `1260_PumpHall_PumpSet` stands on the ledge at (2.1, 1.24, 0.35) of the bay |
| `1260_PumpHall_WideBasin_MainBay` | the same bay with a blue-green main of 1 m that bends down into the basin |
| `1260_PumpHall_WideBasin_EndWall` | closes a basin: y = +-2.61, its face 0.30 m inside the basin, in front of the end wall of the floor bay |
| `1260_PumpHall_WalkBay_OpenStart` | first bay of the walk: no railing on the left, there a stone pedestal in the water. The link `pedestal` is its top |

The pier of a bay closes the joint to the bay before it. Water level -0.45 m, basin floor -1.37 m, walk 0. The basin is deep: a player who falls in needs a way out (a ladder or a trigger), the pieces have none.

## 6. Town in the distance
`1010_FarTown_LooseHillside176m` (176 x 124 m, 43 m high, winding lanes with stairs and terrace walls), `1010_FarTown_LowShore200m` (200 m of low houses behind a quay) and `1010_FarTown_FlatQuarter190m` (190 x 92 m, almost level, for views from above). Their houses stand free, with trees between them, in place of the closed blocks of Batch_076. Pivot: middle of the front on the lowest lane, z = 0, rising towards +Y. For distances of more than about 60 m: windows and doors are painted or very simple, there is no collision, and nobody can walk in them.

## 7. The layouts
Ten layouts of Batch_080 once more. Each folder `validation/scenes/<name>/` holds `placements.csv` (Unreal values), `layout.json` and the overlap check. Import the batches in the list first. The ground in the pictures is a stand-in (`ground.json`), not a mesh for the game. Triangles are the sum of all placed pieces in millions, without levels of detail (Batch_081 has lighter plants).

| Layout | Pieces | Different meshes | Million triangles | From batches | What still differs from the concept picture |
|---|---:|---:|---:|---|---|
| `harbour` | 169 | 65 | 5.0 | 004 005 010 012 014 019 029 044 056 063 069 070 071 076 077 079 080 082 | nobody on the quay or on board; the trawler has its wheelhouse further aft and a red bottom; the town is lower and lies flatter behind the water; no iron arch bridge in view; no wet paving |
| `engine` | 115 | 42 | 4.8 | 004 014 015 019 021 023 024 044 069 073 074 076 077 079 080 082 | no people on the quay; the hills behind are wooded instead of bare rock with scrub; the evening light is paler and the water calmer; one crane is cut off by the edge of the picture; the trawler has no open cabin with lamps |
| `pumphall` | 62 | 18 | 1.4 | 023 058 076 080 082 | no people, no towel over the rail post and no steam in the sun; the ribs are smooth, without rows of rivets; the water is one even green, without light on the floor of the basin; fewer gauges and hand wheels near the walk |
| `street` | 185 | 68 | 3.7 | 001 005 008 009 015 018 019 023 024 026 029 044 072 074 076 077 080 082 | no people; the tram is mostly hidden behind the arcade; no steps with a railing beside the shop; the stone is paler and cleaner; the sea at the end of the street hardly shows |
| `market` | 272 | 36 | 7.8 | 002 007 009 013 014 030 056 072 074 076 080 082 | no people, and they fill half of the concept picture; one awning instead of several; the glasshouses on the far shore look like one long wall; the beach is a smooth plain surface; the pears are too dark in the shade |
| `garden` | 321 | 66 | 11.8 | 001 002 005 007 008 009 012 018 019 025 026 030 031 072 074 076 077 079 080 082 | no people; the sea and the hills at the left are not in view; the ivy is one pale patch; the stone is cooler |
| `farm` | 369 | 47 | 14.7 | 002 007 009 013 015 025 026 027 030 060 072 074 076 077 079 080 082 | no people; the water in the channel is there but dark and still, and the small fall behind the sluice is hidden from this eye; the glasshouse has arched glass instead of a pitched roof; the woods on the hill look lumpy; the town is one plain row by the water; the coast does not run on into the distance |
| `river` | 1334 | 46 | 64.8 | 002 003 004 007 024 027 030 031 038 052 074 079 082 | no people; the low sun does not reach the stones, so the picture is cooler and darker and there is no gold on the water; less moss at the foot of the pier and fewer climbers; the pier is a drum with a cone instead of a low pyramid; no pebbles shine through the water; the vegetables in the boat hardly show |
| `gorge` | 2042 | 46 | 75.0 | 007 023 030 031 033 052 073 077 078 080 082 | no people; the valley closes in woods instead of opening to the sea, and there is no viaduct at its end; no bends of copper pipe over the flange of the main; fewer trees on the rock faces; the white water lies in even bands; the sun itself is not in the picture |
| `airfield` | 1930 | 45 | 53.2 | 002 007 009 025 030 070 071 074 076 077 079 080 082 | the town hides the sea; the river hardly shows; the grass is too even, like a lawn; hangar, aeroplane and windsock look small from the seat; fewer flowers near the nose of the aeroplane |

`kitchen` stays as it is in Batch_080, `spring` as in Batch_079. People and animals of the pictures are missing in all of them: characters are not part of this library.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0162_TreePicture_BroadOak | companion | 12.81 x 12.36 x 11.59 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-0168_TreePicture_LowSpreading | companion | 9.51 x 8.52 x 4.69 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-0173_TreePicture_PaleShadeTree | companion | 4.45 x 4.33 x 8.51 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-0662_TreePicture_SlimYoungOak | companion | 3.69 x 3.56 x 6.73 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-1164_TreePicture_RockPine | companion | 11.06 x 7.85 x 10.78 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-0164_TreePicture_SaltPine | companion | 5.4 x 4.69 x 6.09 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-0165_TreePicture_Cypress | companion | 1.98 x 1.95 x 10.24 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-0171_TreePicture_WetlandShrub | companion | 2.18 x 2.42 x 2.19 | one-off | 8 | 0 | foot of the trunk at ground level, same place and size as the tree it shows |
| ORRA-1162_FarWood_Patch44m | companion | 46.19 x 33.97 x 14.06 | one-off | 344 | 0 | middle of the wood at ground level |
| ORRA-1162_FarWood_Edge60m | companion | 66.83 x 20.38 x 12.49 | one-off | 248 | 0 | middle of the strip at ground level, open side towards -Y |
| ORRA-1140_FarHill_WoodedTrees300m | companion | 300 x 130 x 75.8 | one-off | 5,290 | 0 | foot of the hill, middle of the front edge at ground level; the hill rises towards +Y |
| ORRA-1140_FarHill_WoodedRidge420m | companion | 420 x 170 x 95.85 | one-off | 11,026 | 0 | foot of the ridge, middle of the front edge at ground level; rises towards +Y |
| ORRA-1140_FarHill_ValleySide160m | companion | 171.19 x 100.48 x 62.45 | one-off | 7,746 | 0 | foot of the slope, middle of the front edge at the level of the valley floor; rises towards +Y |
| ORRA-1010_FarTown_LooseHillside176m | companion | 176 x 138.74 x 59.98 | one-off | 20,436 | 0 | middle of the front, on the lowest lane (z = 0); the hill rises towards +Y |
| ORRA-1010_FarTown_LowShore200m | companion | 200.48 x 77.37 x 35.33 | one-off | 18,470 | 0 | middle of the front lane at quay level (z = 0); the quay wall goes down 4.4 m; the ground rises towards +Y |
| ORRA-1010_FarTown_FlatQuarter190m | companion | 190 x 104.19 x 24.19 | one-off | 23,763 | 0 | middle of the front, on the first lane (z = 0) |
| ORRA-1063_BakeryFront_AwningFullWidth | companion | 6.82 x 1.61 x 1.01 | one-off | 23,840 | 1 | middle of the 7 m shop front on the wall face, z = 0 at the roller axis (2.42 m above the floor) |
| ORRA-0110_DrainageChannel_RunningWater2m | companion | 2 x 0.27 x 0.01 | 2 x 0 x 0 | 8,880 | 0 | same origin as ORRA-0110_DrainageChannel (start of the run on the road edge) |
| ORRA-0110_DrainageChannel_RunningWater_IntoGrate | companion | 0.6 x 0.27 x 0.12 | 0.5 x 0 x 0 | 5,100 | 0 | same origin as the last channel piece before a grate; the grate ORRA-0111 starts at x = 0.50 |
| ORRA-0101_PaleSettRoad_4m_A | companion | 4.14 x 4 x 0.06 | 4 x 4 x 0 | 39,048 | 1 | middle of the plate at road level, rows along X |
| ORRA-0101_PaleSettRoad_4m_B | companion | 4.14 x 4 x 0.07 | 4 x 4 x 0 | 40,344 | 1 | middle of the plate at road level, rows along X |
| ORRA-0641_GardenStream_StoneKerb_Straight2m | companion | 2 x 1.54 x 0.72 | 2 x 0 x 0 | 38,890 | 3 | middle line of the path beside it: start edge of the flag path, z = 0 at its walking surface; water flows from the end to the start (-X) |
| ORRA-0641_GardenStream_StoneKerb_CurveR4_22 | companion | 1.15 x 1.65 x 0.68 | one-off | 27,823 | 6 | middle line of the path beside it: start edge of the flag path, z = 0 at its walking surface; water flows from the end to the start (-X) |
| ORRA-1260_PumpHall_OutfallCascade | companion | 5.2 x 5.2 x 0.96 | one-off | 27,952 | 0 | centre of the pipe mouth; the water falls along -Z |
| ORRA-0091_NetGallery_Bay3m | companion | 3.11 x 2.96 x 3.97 | 3 x 0 x 0 | 7,770 | 4 | wall face at the start of the bay, z = 0 on the quay; the gallery stands towards -Y |
| ORRA-0091_NetGallery_EndPost | companion | 0.47 x 2.89 x 3.97 | one-off | 3,734 | 2 | wall face at the end of the last bay, z = 0 on the quay |
| ORRA-0091_NetGallery_Cloth3m | companion | 3.02 x 2.81 x 0.87 | 3 x 0 x 0 | 18,116 | 1 | same origin as the bay of the net gallery |
| ORRA-0091_NetGallery_HangingNetPale | companion | 2.57 x 0.23 x 2.25 | one-off | 34,816 | 1 | start of the net, on the axis of the beam it hangs from; it hangs along +X |
| ORRA-0091_NetGallery_HangingNetRed | companion | 1.37 x 0.19 x 1.48 | one-off | 19,872 | 1 | start of the net, on the axis of the beam it hangs from; it hangs along +X |
| ORRA-0379_MarketCloth_TornCream | companion | 4.26 x 3.11 x 0.76 | one-off | 40,040 | 0 | on the ground below the first tied corner; the cloth hangs 2.3 to 3.2 m up |
| ORRA-1260_PumpHall_WideBasin_CurtainBay | companion | 4.02 x 2.88 x 2.77 | 4 x 0 x 0 | 34,656 | 6 | basin edge at the start of the bay (y = 0, basin towards -Y), z = 0 at the height of the grating walk |
| ORRA-1260_PumpHall_WideBasin_MainBay | companion | 4.02 x 3.92 x 3.61 | 4 x 0 x 0 | 41,558 | 12 | basin edge at the start of the bay (y = 0, basin towards -Y), z = 0 at the height of the grating walk |
| ORRA-1260_PumpHall_WalkBay_OpenStart | companion | 4.01 x 3.18 x 2.66 | 4 x 0 x 0 | 18,892 | 5 | centre line of the walk at the start of the bay, z = 0 on the grating |
| ORRA-1260_PumpHall_WideBasin_EndWall | companion | 2.91 x 0.34 x 1.84 | one-off | 4,648 | 1 | middle of the wall face, z = 0 at the height of the grating walk; the basin lies towards -Y |
| ORRA-1260_PumpHall_BellLamp_GreenCage | companion | 0.61 x 0.61 x 1.83 | one-off | 6,780 | 1 | top of the rod at the ceiling |
| ORRA-0271_TableCloth_BlueStripes_OverTheEdge | companion | 0.6 x 0.41 x 0.38 | one-off | 23,000 | 2 | on the edge of a table top: y = 0 the edge, z = 0 the top; the cloth hangs down on -Y |
| ORRA-0362_FishCounter_SilverMackerelInLumpIce | companion | 1.54 x 1.05 x 0.93 | one-off | 132,344 | 1 | middle of the counter on the ground |
| ORRA-0362_LumpIce_Heap | companion | 0.62 x 0.63 x 0.15 | one-off | 23,760 | 0 | middle of the heap, z = 0 on what it lies on |
| ORRA-1241_WashFountain_ArcadeStart | companion | 0.33 x 0.63 x 1.99 | one-off | 540 | 1 | as ORRA-1241_WashFountain_ArcadeBay: centre line of its first pier (x = 0), front face at y = 0, z = 0 at grade |

### Notes per asset

* **ORRA-0162_TreePicture_BroadOak**: Two crossed cards with pictures of ORRA-0162_MatureBroadOak from two sides, 11.1 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-0168_TreePicture_LowSpreading**: Two crossed cards with pictures of ORRA-0168_LowSpreadingTree from two sides, 4.4 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-0173_TreePicture_PaleShadeTree**: Two crossed cards with pictures of ORRA-0173_PaleShadeTree from two sides, 8.2 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-0662_TreePicture_SlimYoungOak**: Two crossed cards with pictures of ORRA-0662_SlimYoungOak from two sides, 6.5 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-1164_TreePicture_RockPine**: Two crossed cards with pictures of ORRA-1164_RockPine_EightPads from two sides, 10.4 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-0164_TreePicture_SaltPine**: Two crossed cards with pictures of ORRA-0164_TwistedSaltPine from two sides, 5.9 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-0165_TreePicture_Cypress**: Two crossed cards with pictures of ORRA-0165_Cypress_SlimColumn from two sides, 9.9 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-0171_TreePicture_WetlandShrub**: Two crossed cards with pictures of ORRA-0171_WetlandShrub from two sides, 2.1 m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.
* **ORRA-1162_FarWood_Patch44m**: Mixed wood of 21 trees and 22 bushes, 44 x 30 m, for level ground 80 m away or more. The trees stand on z = 0. Turn it by any angle for the next one.
* **ORRA-1162_FarWood_Edge60m**: Edge of a wood, 60 m long and 15 m deep: 18 trees with 13 bushes in front. Put several in a row to close the view behind fields.
* **ORRA-1140_FarHill_WoodedTrees300m**: The hill of ORRA-1140_FarHill_Wooded300m (same ground, same pivot, same size) with 425 trees made of crossed cards in place of the round crowns. For 150 m and more.
* **ORRA-1140_FarHill_WoodedRidge420m**: Long wooded ridge, 420 x 170 m, about 85 m high, with spurs and open meadows between 828 trees. For 200 m and more: behind the gorge, the farm and the airfield.
* **ORRA-1140_FarHill_ValleySide160m**: Wooded side of a valley, 160 m long, rises about 46 m over a depth of 90 m, with steps of bare rock between 237 trees. Rows of it, turned and overlapped, close the view along a gorge. For 100 m and more.
* **ORRA-1010_FarTown_LooseHillside176m**: Loose hillside town, 176 x 124 m, 43 m high: single houses and short rows along four winding lanes, terrace walls, stairs, vegetable beds and 230 trees made of crossed cards, wood and meadow above. The ends run out into the slope, so it can stand between wooded hills (ORRA-1140). For a closed town front use the ORRA-1010 hillside blocks. Backdrop only, not enterable: keep it at least 80 m from the player. 
* **ORRA-1010_FarTown_LowShore200m**: Low town along the water, 200 x 74 m, 17 m high, three lanes behind a quay wall with 137 trees between the houses. For the coast behind the farm and the airfield; wooded hills (ORRA-1140) close it at the back and at both ends. Backdrop only, not enterable: keep it at least 80 m from the player. 
* **ORRA-1010_FarTown_FlatQuarter190m**: Flat quarter of the town, 190 x 92 m, five lanes on almost level ground with 103 trees between the houses; roofs stay below 16 m. For views from above, with the sea behind it: airfield, bell tower, hilltops. Backdrop only, not enterable: keep it at least 80 m from the player. 
* **ORRA-1063_BakeryFront_AwningFullWidth**: Cream awning over the whole front of ORRA-1063_BakeryFront_Front, 6.72 m wide, reach 1.50 m, on four drop arms: the outer two sit on the brick piers, the inner two on the posts beside the counter. Takes the place of ORRA-1063_BakeryFront_Awning. Place it at x = 3.50, z = 2.42 of the front. Lower edge of the cloth 1.83 m above the floor, 1.98 m above the street; the door opens below it.
* **ORRA-0110_DrainageChannel_RunningWater2m**: Water running in the stone channel ORRA-0110: ripples and foam lines, 30 mm below the road. Repeats every 2 m; move the normal map along +X in the material (0.6 m a second).
* **ORRA-0110_DrainageChannel_RunningWater_IntoGrate**: End of the running water: over half a metre of channel the surface drops and falls as a torn sheet through the first bars of the grate ORRA-0111_DrainGrate, which stands at x = 0.50.
* **ORRA-0101_PaleSettRoad_4m_A**: Street plate 4 x 4 m of 171 pale worn setts, 0.24 to 0.44 m long, joints 10 mm. Every other row is moved by 0.15 m along X, so neighbouring plates interlock: place them exactly 4.00 m apart and never turn one by 90 degrees next to another. The last stones stand 0.15 m past the end; close the end of a street with a kerb or a building. The top lies within 8 mm of z = 0. Versions A and B have different stones and the same rows.
* **ORRA-0101_PaleSettRoad_4m_B**: Street plate 4 x 4 m of 177 pale worn setts, 0.24 to 0.44 m long, joints 10 mm. Every other row is moved by 0.15 m along X, so neighbouring plates interlock: place them exactly 4.00 m apart and never turn one by 90 degrees next to another. The last stones stand 0.15 m past the end; close the end of a street with a kerb or a building. The top lies within 8 mm of z = 0. Versions A and B have different stones and the same rows.
* **ORRA-0641_GardenStream_StoneKerb_Straight2m**: Two metres of garden stream for the left side of a straight 2 m flag path. Kerb of rough stones 0.27 m wide and 0.12 m above the path, shallow quick water with stones, bank of mossy boulders. Straight and curved pieces join in any order; the bed and the water are equal at every end. The water comes towards you when you walk out along the path.
* **ORRA-0641_GardenStream_StoneKerb_CurveR4_22**: Inside of the path bend ORRA-0102_FlagPath_CurveR4_22: put it at the same place with the same yaw. Kerb of rough stones 0.27 m wide and 0.12 m above the path, shallow quick water with stones, bank of mossy boulders. Straight and curved pieces join in any order; the bed and the water are equal at every end. The water comes towards you when you walk out along the path.
* **ORRA-1260_PumpHall_OutfallCascade**: Strong cascade from ORRA-1260_PumpHall_OutfallPipe_Open: torn jet, strands, white mound and a ring of foam 5 m across on the water 0.86 m below the mouth (z = -1.60 in the layouts of the harbour). Takes the place of the plain jet ORRA-1260_PumpHall_OutfallWater. For other water levels move only the lower part in Unreal or bury the foam ring. Set the ring 5 mm above the harbour water. Add spray with Niagara at the foot.
* **ORRA-0091_NetGallery_Bay3m**: Net gallery in front of a house wall, bay of 3 m: round post on a stone, beam for the nets 3.25 m up, hand rail, rafter and two thin poles for the cloth, all tied with rope. The wall pole hangs on iron hooks. Clear depth 2.2 m, clear height below the brace 2.6 m. Close the row with ORRA-0091_NetGallery_EndPost at x = 3 m times the number of bays.
* **ORRA-0091_NetGallery_EndPost**: Last post of the net gallery with its rafter and brace.
* **ORRA-0091_NetGallery_Cloth3m**: Cream cloth over one bay of the net gallery. It lies on the rafter and the poles, sags between them and hangs over the front in uneven bows. Leave it out where the gallery should stay open.
* **ORRA-0091_NetGallery_HangingNetPale**: Pale trawl net tied to a beam to dry, 2.55 m wide and about 1.75 m long, with real meshes of 8 cm and seven cork floats. Hang it on the front beam of the net gallery: x = 0.25, y = -2.418, z = 3.25 of a bay.
* **ORRA-0091_NetGallery_HangingNetRed**: Short net tanned red-brown, 1.35 m wide and 1.2 m long, meshes of 6 cm. For the gallery, a railing or a wall hook.
* **ORRA-0379_MarketCloth_TornCream**: Old cream sailcloth stretched over a market lane, 3.4 x 2.5 m, tied at three corners with rope; the wind lifts the fourth. Torn and frayed along two edges. The ropes end in the air: set posts, wall rings or beams at the three tie points. No collision.
* **ORRA-1260_PumpHall_WideBasin_CurtainBay**: Side of the wide basin, 4 m: stone pier with gate post and black hand wheel, crest over which the water falls in one straight curtain, supply channel, platform at 0.35 m with a pipe railing. The pier closes the joint with the bay before. Set it at y = +4.25 in the pump hall (ORRA-1260), on the other side at y = -4.25 turned by 180 degrees; the basin is then 3.1 m wide instead of 2.2 m. The water is modelled (slots `M_BM_WaterfallSheet` and `M_BM_WaterSurface`); add spray with Niagara along the foot. 
* **ORRA-1260_PumpHall_WideBasin_MainBay**: Bay of the wide basin with the big water main: a blue-green pipe of 1 m comes out of the wall, bends down over the crest and runs into the basin below the water; stone saddle, flanges with bolts, dial, red bleed wheel, two short curtains beside it. Set it at y = +4.25 in the pump hall (ORRA-1260), on the other side at y = -4.25 turned by 180 degrees; the basin is then 3.1 m wide instead of 2.2 m. The water is modelled (slots `M_BM_WaterfallSheet` and `M_BM_WaterSurface`); add spray with Niagara along the foot. 
* **ORRA-1260_PumpHall_WalkBay_OpenStart**: First bay of the middle walk of the pump hall with an open start: same grating and kerbs as ORRA-1260_PumpHall_WalkBay, but the left side stays open for work at the basin: no railing there, only the kerb and a stone pedestal in the water for tools or clothes. The railing begins with the next bay. Continue with ORRA-1260_PumpHall_WalkBay.
* **ORRA-1260_PumpHall_WideBasin_EndWall**: End wall of the wide basin between the walk and the ledge, 2.91 m. It stands in front of the end wall of ORRA-1260_PumpHall_FloorBay: middle at y = 2.61 (and -2.61), face 0.30 m inside the basin.
* **ORRA-1260_PumpHall_BellLamp_GreenCage**: Hall lamp with a green enamelled bell shade 0.61 m wide, cream inside, brass cap and rim, and a wire cage. Same pivot and length as ORRA-1260_PumpHall_PendantLamp, so it can take its place. Put a warm point light (about 2500 K) at the connection point `light`.
* **ORRA-0271_TableCloth_BlueStripes_OverTheEdge**: Linen cloth with two pairs of blue stripes, thrown over the edge of a table; it hangs 0.25 m down in front. For ORRA-0271_GardenTable_Planks1m8 put it at y = -0.418, z = 0.748.
* **ORRA-0362_FishCounter_SilverMackerelInLumpIce**: Counter-high timber bin, 1.50 x 0.92 m, with fifteen slim silver mackerel in clear lump ice and bladder weed over the edges. Same place and size as ORRA-0362_FishCounter_MackerelOnIce of Batch_074, whose ice looks like paper scraps: use this one instead. M_BM_ClearIce is a see-through material (Translucent, Surface ForwardShading); where that costs too much, give the slot an opaque pale blue material with roughness 0.1. Customers stand at -Y (Unreal: +Y).
* **ORRA-0362_LumpIce_Heap**: Heap of clear lump ice, 0.5 m across and 0.13 m high, for the ground, a basket or on top of the old ice in ORRA-0362_IceTub_Zinc (scale 1, z = 0.225 in the tub).
* **ORRA-1241_WashFountain_ArcadeStart**: Closes the left-hand end of a row of ORRA-1241_WashFountain_ArcadeBay, as ORRA-1241_WashFountain_ArcadeEnd closes the right-hand end. Place it at the same point and the same yaw as the first bay; it stands on the capital of that bay's pier and has no foot of its own.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BladderWeed | 0.2 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClearIce | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FarPaint | picture atlas | 512 px |  |
| M_BM_FarSlope | 32.0 | 1024 px |  |
| M_BM_FarTown | 24.0 | 2048 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_IceSlush | 0.3 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_BlueGreen | 1.0 | 1024 px | 0.07 x 0.145 x 0.15, painted area only (ORM blue) |
| M_BM_PaintedTimber_SignalRed | 1.0 | 1024 px | 0.36 x 0.055 x 0.04, painted area only (ORM blue) |
| M_BM_RiverPebbles | 2.0 | 2048 px |  |
| M_BM_RiverStone | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_Tanned | 0.125 | 512 px | 0.5 x 0.235 x 0.15, everywhere |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_StripeBlue | 1.0 | 1024 px | 0.2 x 0.33 x 0.56, everywhere |
| M_BM_SkinMackerelSilver | picture atlas | 2048 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_MarketBrown | 2.0 | 2048 px | 0.7 x 0.54 x 0.41, everywhere |
| M_BM_TreeCards | picture atlas | 2048 px |  |
| M_BM_WaterSurface | 1.0 | 1024 px |  |
| M_BM_WaterfallSheet | 2.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 27 passed clean, 12 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1010_FarTown_LowShore200m: pivot: origin is 1.800 m outside the bounds
* ORRA-0110_DrainageChannel_RunningWater2m: pivot: origin is 0.035 m outside the bounds
* ORRA-0110_DrainageChannel_RunningWater_IntoGrate: pivot: origin is 0.035 m outside the bounds
* ORRA-0641_GardenStream_StoneKerb_Straight2m: pivot: origin is 1.008 m outside the bounds
* ORRA-0641_GardenStream_StoneKerb_CurveR4_22: pivot: origin is 1.011 m outside the bounds
* ORRA-0091_NetGallery_Bay3m: texel_density: M_BM_RopeFibre: 2.42x the density its 0.125 m tile implies
* ORRA-0091_NetGallery_EndPost: pivot: origin is 0.043 m outside the bounds
* ORRA-0091_NetGallery_EndPost: texel_density: M_BM_RopeFibre: 2.42x the density its 0.125 m tile implies
* ORRA-0091_NetGallery_Cloth3m: pivot: origin is 2.949 m outside the bounds
* ORRA-0091_NetGallery_Cloth3m: texel_density: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies
* ORRA-0091_NetGallery_HangingNetPale: texel_density: M_BM_RopeFibre: 3.65x the density its 0.125 m tile implies
* ORRA-0091_NetGallery_HangingNetRed: texel_density: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies
* ORRA-0379_MarketCloth_TornCream: pivot: origin is 2.451 m outside the bounds
* ORRA-0379_MarketCloth_TornCream: texel_density: M_BM_RopeFibre: 2.88x the density its 0.125 m tile implies
* ORRA-1241_WashFountain_ArcadeStart: pivot: origin is 2.180 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.


## Materials to set up by hand
* `M_BM_TreeCards` is **masked and two-sided**: the opacity sits in the alpha channel of `T_BM_TreeCards_BC.png` (clip value 0.33 to 0.4). Switch on *Preserve Coverage* / alpha coverage for its mip maps, otherwise the trees thin out in the distance. The cards are meant for more than about 80 m; closer than that one sees that they are flat.
* `M_BM_WaterSurface` and `M_BM_WaterfallSheet` are **water shaders**, as in Batch_033: the vertex colour carries depth (R), foam (G) and speed (B); the manifest names the helper maps. Without movement the falls look like corrugated sheet.
* `M_BM_ClearIce` is a clear, refracting material without textures (index of refraction 1.31), `M_BM_LampGlow` an emissive one.
* Leaves are real leaf shapes in two-sided materials; they need no opacity mask.
* Materials with a tint in their name use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`. Some layouts tint a material further (`view.tint` in their `layout.json`): use a material instance.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. Water is shown together with the piece it belongs to. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 39 files, 27 without a remark, 12 with a notice, no failure. The notices: on nine pieces the origin lies outside the body, on purpose, because it shares the origin of the piece it belongs to (stream, net gallery, market cloth, low shore town, channel, first pier of the wash place); on six pieces of rope and net the fibre texture is 2.4 to 3.7 times denser than its nominal size, so that thin twine does not show single coarse fibres.
* **Direction of the faces:** 39 of 39 as meant.
* **Faces in the same plane:** one file. On `1010_FarTown_FlatQuarter190m` two house backs share a plane for 0.28 m2 in all. It is a backdrop seen from the other side; from behind it could flicker there.
* **Looking in from outside:** 20 of 39 closed. Sixteen others are tree pictures, woods, far towns and far hills (0.6 to 6.2 % of the view rays): they are made of flat cards or have no backs, and are meant for the distance. The two garden streams (1.6 and 1.8 %) are open at their ends, where the next piece joins. `1260_PumpHall_WideBasin_MainBay` (1.5 %) has an open pipe end, where the main joins.
* **Wrong corners in flat faces:** none. **Grain across the wood:** no long boards in this batch.
* **Overlaps in the layouts:** each layout was checked on its collision bodies, with every intended overlap named, and what was left over was measured on the visible meshes: no two pieces stand in each other by accident. (The check of Batch_079 and Batch_080 had let everything pass; see there.) Pairs that overlap on purpose, such as plants in the ground or walls in a bank, are counted in `layout_check.json`.
* **Heights in the layouts:** an overlap check does not notice a stone that hangs in the air. `tools/placement/ground_check.py` compares every plant, tree and stone with the ground of its layout. It found 166 of them at wrong heights in an earlier state of the `river` layout, up to 15 m off, and a few on the farm and the airfield; that was put right before this batch was published. What it still reports are pieces that hang or stand on something else on purpose (boughs, climbers, a stone on a stone) and reeds, whose roots lie under water a little above the bed.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are still not the concept pictures.** The table in section 7 says where each one differs. There are no people in them; the library has none.
* Every tree of the cards has two pictures, front and side; the back of a card shows the same picture mirrored. That is for the distance only.
* `0362_FishCounter_SilverMackerelInLumpIce` has 132,000 triangles, most of them in the lumps of ice. Use it where one stands in front of it, and `0362_FishCounter_MackerelOnIce` of Batch_074 further away.
* The far towns have no backs and no streets one could enter. They are for distances of more than about 60 m.
* The colours of the layouts were tuned by eye for the strong orange sun of the pictures. With the light of the game they may not be needed: judge the plain materials there first.
* The layouts hold up to 2,000 pieces and many millions of triangles; nobody has measured what they cost in the game. `Batch_081` has lighter plants for them.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python make_ledges.py` measures the ledges of the gorge walls again (`gorge_ledges.json`). `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository.
