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
