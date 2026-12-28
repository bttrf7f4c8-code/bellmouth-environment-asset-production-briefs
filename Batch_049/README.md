# Batch_049 - Shop fronts and shop fittings: under the arcade, on the quay, repaired

60 catalog rows, each with its own construction, 177 meshes:

* **ORRA-1561 to 1580**, V4 "sheltered deep arcade frontage": fronts **4.00 m** wide that stand at the back of a covered walk, four arcade slices of 4.00 m that make this walk, and fittings that live under it.
* **ORRA-2061 to 2080**, V5 "harbor-facing weathered and rain-shedding frontage": fronts **5.00 m** wide with their own rain roof, and fittings that stand wind and spray.
* **ORRA-2561 to 2580**, V6 "repaired older shop with altered shelving or panels": fronts **4.00 m** wide on which every repair is modelled: other sashes, walled-up windows, new posts, iron bands, brick patches.

V1 of the same subjects is in Batch_018 (0061 to 0080), V2 and V3 in Batch_029 (0561 to 0580, 1061 to 1080). No piece here is an older piece at another size; the table "What is different" says what each row is.

Doors, flaps, shutters, awnings, glass and goods are separate companion meshes. Moving parts have the pivot on their hinge or slide line. Staging only. Nothing here touches the live Orra project.

## Look

Pale limestone with moss, plaster in ochre and grey, brick, bleached weatherboards, dark green cast iron with rivets and arched brackets, copper roofs and pipes, slate and clay tiles, brass handles, cream and yellow striped cloth.
All sign fields are blank. Numbers are the only marks: 52, 9 and 48. The same material name means the same texture as in the earlier batches.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). x runs along the wall, y = 0 is the wall face, the wall body lies behind it (0.30 m thick).
* **z = 0 is the finished floor, the street lies at z = -0.15 m.** Fronts, piers and arcade slices reach down to z = -0.30 m. The wall head is flat at z = 3.00 m.
* The floor of the arcade walk lies at z = 0, level with the shops. The step down to the street is at its outer edge.
* The doors of the quay fronts have a threshold of 3 cm (2062: 6 cm) against driving rain.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.
* The point where a part belongs is in `manifest.json` under `snap.connections` of the fixed part, with the axis.
* Awnings, blinds and shades with two states have separate meshes: show one of them.

## Joins

| Join | How |
|---|---|
| V4 front and arcade | front and slice have the same origin (left end of the bay on the wall face of the shop). Any V4 front goes with any slice: `ArcadeStone_4m`, `ArcadeTimber_4m`, `ArcadeBrick_4m`, `ArcadeIron_4m`. The next bay starts at x = 4.00 m |
| End of an arcade | `ArcadePier_Respond` on the wall at x = 0 and at the end; `ArcadePier_Free` where the arcade turns a corner |
| Above an arcade | the slices have a flat head at z = 3.00 m; an upper wall stands on it at y = -2.40 m |
| V5 front to front | `QuayPier_Battered` stands **between** two bays and takes 0.50 m of the wall, so bays follow each other every **5.50 m**: pier at x = 0.25, front at 0.50, pier at 5.75, front at 6.00 and so on. The rain roofs end at the sides of the piers |
| V6 front to front | origin is the left end; next front at x = 4.00 m. `MendedPilaster_Brick` or `_Banded` on the joint and on both ends (0.58 m wide at foot and head) |
| V6 with V1 | same planes and the same 4.00 m bay as Batch_018, so repaired fronts can be mixed into a V1 row |
| Single windows and doors | 1563 needs an opening of 1.50 x 1.30 m, sill at 0.88 m. 2063: 1.50 x 1.20 m, sill at 0.95 m. 2563: an old doorway of 1.10 x 2.20 m. They fit any plain wall |
| Tile bands | 1577: 0.98 m high, repeats every 0.25 m. 2077: 0.36 m high. 2577: 0.29 m high in three different metres A, B and C, mix them. All are 1.00 m long and have a corner; 1577 and 2077 have ends |

## Doors and heights

Clear width between the stop strips and height above z = 0, measured in the meshes.

| Front | Way in, clear width x height |
|---|---|
| 1561 SailArcade | 0.87 x 1.97 m |
| 1562 PantryArcade | open passage 0.80 x 2.20 m with a low gate |
| 1564 HerbArcade | 0.87 x 2.03 m |
| 1565 TailorArcade | 0.85 x 2.05 m, at the back of a lobby 0.90 m deep |
| 1566 FishArcade | passage of 0.92 m under a brick arch, no door |
| 1567 TeaArcade | 0.85 x 2.01 m |
| 1568 PotteryArcade | 0.87 x 1.97 m |
| 1570 JoinerArcade | 0.64 m beside one open panel |
| 2061 SailQuay | 0.87 x 1.99 m |
| 2062 StoreQuay | 0.83 x 2.03 m |
| 2064 HerbQuay | 0.85 x 2.03 m |
| 2065 TailorQuay | 0.85 x 2.03 m |
| 2066 FishQuay | open, passage of 0.86 m between the counters |
| 2067 TeaQuay | 0.81 x 2.03 m |
| 2068 PotteryQuay | 0.87 x 1.99 m |
| 2070 JoinerQuay | gate 3.21 x 2.25 m |
| 2561 SailMended | 0.84 x 1.99 m |
| 2562 StoreMended | 0.85 x 2.01 m |
| 2564 HerbMended | 0.83 x 2.01 m |
| 2565 TailorMended | 0.81 x 2.01 m |
| 2566 FishMended | passage 0.85 m with a half-height door, 2.11 m under the bolster |
| 2567 TeaMended | 0.79 x 1.99 m |
| 2568 PotteryMended | 0.81 x 1.99 m |
| 2570 JoinerMended | gate 1.52 x 2.42 m |

The doors are lower than in Batch_029, as in old houses. The collision hull of the wall leaves the door light free. A character capsule taller than 1.92 m or wider than 0.70 m will catch.

Heights over the walk: arches of the stone slice 2.56 m, brackets by the wall 2.43 m, ceiling signs 2.12 m, bell lamp 2.04 m (its cord 1.88 m), eave of the quay roofs 2.26 m above the floor.

## What is different

V1 to V3 are described in the README files of Batch_018 and Batch_029.

| Subject | V4, arcade | V5, quay | V6, repaired |
|---|---|---|---|
| Sailmaker | 1561: joinery in one flat stone arch, long sewing bench with a sail, rolls hang from the arcade ceiling | 2061: weatherboards, glazed wind screen beside the door, copper-clad sill, slate rain roof | 2561: old cart gate closed later, two different window sashes, two house shutters nailed in as panels |
| Provisions | 1562: open front with counter, scale and a rail of onions and dried fish, night boards, goods wall behind | 2062: rubble, two stall windows with heavy flaps that become a second roof, shingle rain roof | 2562: one of two windows walled up to a niche with shelves, a box of roots under the other, one new lintel over both |
| Bakery | 1563: glass bread case on a stone bench with sliding panes | 2063: storm hatch: boarded cheeks, copper roof, sloping counter, folding leaves | 2563: serving window made of an old doorway, half of the plank door nailed shut below, the other half is the shutter |
| Apothecary | 1564: round-headed window and a cabinet of 24 drawers that faces the walk | 2064: three round windows with bolted brass frames, copper rain roof | 2564: twenty herb drawers fill the lower half of a window, cracked lintel on a riveted angle |
| Tailor | 1565: window glass bends round the corner into a dry lobby | 2065: show windows lean outwards so that rain drips clear of the glass | 2565: timber frame with a post cut out, new beam on iron plates, big pane beside an older sash |
| Fishmonger | 1566: three wet stone terraces step out into the walk | 2066: girder on three cast columns, two draining counters, sliding storm doors | 2566: split beam between plates, timber post instead of a column, counter extended in sheet copper |
| Tea house | 1567: wooden sill for guests on high stools, sashes that slide up | 2067: two benches between three glazed wind screens under a clay-tiled roof | 2567: one wide window put together from four sashes of four houses, bench made of a door |
| Pottery | 1568: hanging jugs in an open window, half-round table of three brick steps | 2068: wall niche whose ware is held by three rope nets | 2568: foot of the wall dressed with shards, shelves on clay pipes, small tiled roof over the door |
| Tool repair | 1569: glazed cabin with cut corners, front light drops into the base | 2069: small deckhouse on two skids with lashing rings and a barrel roof | 2569: half of an old goods wagon on blocks |
| Joiner | 1570: two wide panels turn about their middle and show samples | 2070: boat joiner: folding gate, plank rack and oars under the shingle roof | 2570: closed half of the gate shows eight ways to fill a frame; a raking shore holds the wall |
| Co-op counter | 1571: round corners, three staved bins with lids, beam scale | 2071: rope fender, iron-shod posts, copper-covered storm lid | 2571: three counters of three shops in one row, shelf wall of crates |
| Booth | 1572: folding screen and a board on two chests, no roof | 2072: front half of a rowing boat stood on end | 2572: four different posts, roof cloth sewn from four stuffs, an old door as counter |
| Awning | 1573: roll-down blind between two arcade piers | 2073: cloth on rings slides on two iron rails | 2573: folding hood with three hoops, one replaced by an ash bough |
| Awning | 1574: pleated fan in the head of an arch | 2074: painted sheet copper strips | 2574: striped awning with other widths and patches, a rope instead of a strut |
| Hanging sign | 1575: crosswise under the arcade ceiling, two boards | 2075: short mast and yard, two boards with a storm line | 2575: knee of an old boat, two boards |
| Pier, pilaster | 1576: chamfered arcade pier, free and as a respond | 2076: battered pier between two bays, weathered copper cap | 2576: pilaster rebuilt in brick; the same held by iron bands |
| Tiles | 1577: dado 0.98 m high with linked rings | 2077: fish-scale tiles that shed the rain | 2577: chevron band in three lengths, each repaired in another way |
| Number | 1578: keystone with 52 | 2078: porthole with 9 | 2578: two unequal tiles, 48 |
| Show case | 1579: glass collar round an arcade pier | 2079: wall case with brass rails and storm shutters | 2579: standing case with toothed rails, cracked pane, one odd leg |
| Night-shift light | 1580: copper bell that is let down over a ceiling lamp | 2080: copper ball hoisted on a mast, caged lantern | 2580: signal arm with an iron disc in front of a lamp box |
| Arcade slices | 1561 stone, 1562 timber, 1564 brick, 1565 iron | - | - |

## Overlap with other batches

| Piece here | Nearest existing piece | Difference |
|---|---|---|
| Arcade slices | covered passage bay 0017 with its versions 0517, 1017, 1517, 2017, 2517; timber gallery 0037 with its versions | those are house modules and roof pieces; a slice here is an empty covered walk that shares the 4.00 m bay, the floor and the head with these shop fronts |
| 2072 HalfBoat | rowing boats of the vehicle and harbour batches | not a boat any more: cut in half, shelves, counter, cradle |
| 1571, 2071, 2571 counters | 0071, 0571, 1071 | other construction and parts, see the table |
| 1572 ArcadeBooth | 0377, 0379 stalls, 1278 tent | no roof at all, for use under an arcade |
| 1580, 2080, 2580 lamps | street lamps of Batch_009 and Batch_026, shutter indicators 0080, 0580, 1080 | signals with two states for the night shift, not street lighting |

## Moving parts

All parts are modelled at 0. Tested ranges:

| Part | Movement | Range |
|---|---|---|
| SailArcade_, HerbArcade_, PotteryArcade_DoorLeaf | about Z | 0 to -100 degrees |
| TailorArcade_DoorLeaf | about Z, into the lobby | 0 to +88 |
| TeaArcade_DoorLeaf, PantryArcade_Wicket | about Z | 0 to +100 |
| PantryArcade_NightBoard, five pieces | loose | 0.45 m apart, first middle at x = 0.655 m |
| BreadCase_SlidingPane, two pieces | along X | 0 to +0.70 m, 0 to -0.70 m |
| TeaArcade_Sash, two pieces | upwards | 0 to 0.62 m |
| RepairCabin_DropSash | downwards | 0 to -0.84 m |
| JoinerArcade_TurnPanel, two pieces | about Z through the middle | left 0 to -90, right 0 to +90 |
| CoopArcade_BinLid, three pieces | about X | 0 to -50 |
| BellLamp_CopperBell | downwards | 0 (lamp free) to -0.225 m (covered) |
| SailQuay_, StoreQuay_DoorLeaf | about Z | 0 to -88, 0 to -92 |
| StoreQuay_Flap, two pieces | about X | 0 to -75; hold each with two `StoreQuay_Strut` |
| BreadStorm_Leaf, two pieces | about Z; the second hangs on the first | first 0 to -90, second 0 to +178 on it |
| HerbQuay_, TailorQuay_, PotteryQuay_DoorLeaf | about Z | 0 to -100 |
| TeaQuay_DoorLeaf | about Z | 0 to +88 |
| FishQuay_StormDoor, two pieces | along the rail | closed at x = 1.38 and 3.62 m; they pass the bay end or are lifted off |
| RepairDeckhouse_Flap | about X | 0 to -84 |
| JoinerQuay_GateLeft, _GateRight, two each | about Z | outer leaf 0 to -95 / +95; inner leaf folds back on it by 178 |
| CoopQuay_StormLid | about X | +31 (closed) to -178 (hangs behind the back board) |
| SeaCase_Shutter, two pieces | about Z; right one turned by 180 about Y | 0 to -100, 0 to +100 |
| SignalBall_Ball | along Z | up 0, down -0.44 m |
| SailMended_, StoreMended_, HerbMended_, PotteryMended_DoorLeaf | about Z | 0 to -100 |
| TailorMended_, TeaMended_DoorLeaf, FishMended_Gate | about Z | 0 to +100 |
| BreadMended_Leaf | about Z | 0 (closed) to +178 (on the wall) |
| RepairWagon_Flap | about X | 0 to -100 |
| JoinerMended_GateLeaf | about Z | 0 to +88 |
| CoopMended_Flap | about Y | 0 to -100 |
| SignalArm_Arm | about Y | 0 (lamp covered) to -42 (lamp free, arm rests on the stop) |

### Pieces with two states

* **1573 blind:** `Head` + `ClothDown` or `Head` + `ClothUp`.
* **2073 shade:** `Frame` + `ClothOut` or `Frame` + `ClothIn`.
* **2573 hood:** `Irons` + `ClothOut` or `Irons` + `ClothIn`.

Mounting heights above the shop floor: 1574 spring line at 1.77 m, 1578 on the keystone at 2.76 m, 2073 at 2.85 m, 2074 at 2.70 m, 2075 at 2.95 m or higher, 2078 at 1.75 m, 2079 lower edge at 1.00 m, 2080 at 2.60 m, 2573 pins at 2.25 m,
2574 at 2.75 m, 2575 lower end at 2.35 m, 2580 at 2.40 m. Pieces for the arcade ceiling hang at z = 2.72 m.

## Glass and light

* Panes are their own meshes (`..._Glass`), same origin as the front. Follow `UNREAL_IMPORT.md`, section 4c: Nanite off and see-through while the shop is open to view; with a closed shop use the opaque dark glass.
  `TeaArcade_Sash`, `RepairCabin_DropSash`, `BreadStorm_Leaf` and `BreadCase_SlidingPane` carry their own glass: Nanite off for the whole mesh.
* The show windows hold goods, but there is no room behind any front. `PantryArcade_GoodsWall` is the only back wall.
* `M_BM_LampGlow` is a separate, emissive slot: 1580, 2080, 2580. It gives no light by itself; put a point light at the connection `light` or at the place named in the notes.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1561_SailArcade_Front | primary | 4 x 0.92 x 3.3 | 4 x 0 x 3 | 12,186 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1561_SailArcade_Glass | companion | 2.63 x 0.01 x 1.45 | one-off | 436 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1561_SailArcade_DoorLeaf | companion | 0.9 x 0.17 x 1.98 | one-off | 2,228 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1561_SailArcade_CeilingRolls | companion | 2.44 x 0.55 x 0.37 | one-off | 2,364 | 1 | middle, underside of the ceiling beams (2.72 m) |
| ORRA-1561_ArcadeStone_4m | companion | 4.01 x 2.46 x 3.3 | 4 x 0 x 3 | 8,976 | 6 | start of the bay (x = 0) on the outer wall face of the shop behind the arcade, floor level; street 0.15 m lower |
| ORRA-1562_PantryArcade_Front | primary | 4 x 0.62 x 3.3 | 4 x 0 x 3 | 24,262 | 9 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1562_PantryArcade_Wicket | companion | 0.8 x 0.09 x 0.88 | one-off | 1,254 | 1 | hinge line at floor level, gate runs along -X when closed |
| ORRA-1562_PantryArcade_NightBoard | companion | 0.45 x 0.07 x 1.23 | one-off | 604 | 1 | middle of the lower edge, front face |
| ORRA-1562_PantryArcade_GoodsWall | companion | 3.96 x 0.4 x 2.7 | one-off | 38,960 | 1 | same origin as the front |
| ORRA-1562_ArcadeTimber_4m | companion | 4 x 2.45 x 3.3 | 4 x 0 x 3 | 8,608 | 4 | start of the bay (x = 0) on the outer wall face of the shop behind the arcade, floor level; street 0.15 m lower |
| ORRA-1563_BreadCase_Bench | primary | 1.95 x 0.85 x 2.72 | one-off | 6,336 | 5 | middle of the opening on the wall face, floor level |
| ORRA-1563_BreadCase_Glass | companion | 1.54 x 0.32 x 1.25 | one-off | 48 | 0 | middle of the opening on the wall face, floor level |
| ORRA-1563_BreadCase_SlidingPane | companion | 0.78 x 0.07 x 1.27 | one-off | 368 | 1 | middle of the lower edge |
| ORRA-1563_BreadCase_Bread | companion | 1.48 x 0.42 x 0.94 | one-off | 7,200 | 1 | middle of the opening on the wall face, z = 0 on the stone sill |
| ORRA-1564_HerbArcade_Front | primary | 4 x 0.63 x 3.3 | 4 x 0 x 3 | 17,960 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1564_HerbArcade_Glass | companion | 3.06 x 0.01 x 1.8 | one-off | 460 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1564_HerbArcade_DoorLeaf | companion | 0.9 x 0.17 x 2.04 | one-off | 2,560 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1564_ArcadeBrick_4m | companion | 4.01 x 2.45 x 3.3 | 4 x 0 x 3 | 7,722 | 9 | start of the bay (x = 0) on the outer wall face of the shop behind the arcade, floor level; street 0.15 m lower |
| ORRA-1565_TailorArcade_Front | primary | 4 x 1.13 x 3.3 | 4 x 0 x 3 | 12,830 | 10 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1565_TailorArcade_Glass | companion | 3.16 x 0.86 x 1.92 | one-off | 264 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1565_TailorArcade_DoorLeaf | companion | 0.88 x 0.17 x 2.06 | one-off | 1,836 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-1565_ArcadeIron_4m | companion | 4 x 2.45 x 3.3 | 4 x 0 x 3 | 14,522 | 4 | start of the bay (x = 0) on the outer wall face of the shop behind the arcade, floor level; street 0.15 m lower |
| ORRA-1566_FishArcade_Front | primary | 4 x 1.14 x 3.3 | 4 x 0 x 3 | 14,560 | 12 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1566_FishArcade_Catch | companion | 1.85 x 0.97 x 0.57 | one-off | 19,056 | 1 | same origin as the front (x = 0 of the bay) |
| ORRA-1567_TeaArcade_Front | primary | 4 x 0.9 x 3.3 | 4 x 0 x 3 | 11,344 | 10 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1567_TeaArcade_Glass | companion | 3 x 0.02 x 0.59 | one-off | 96 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1567_TeaArcade_DoorLeaf | companion | 0.88 x 0.17 x 2.02 | one-off | 2,528 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-1567_TeaArcade_Sash | companion | 0.95 x 0.04 x 0.73 | one-off | 992 | 1 | middle of the lower edge, street face |
| ORRA-1567_TeaArcade_Stool | companion | 0.33 x 0.34 x 0.72 | one-off | 876 | 1 | middle, floor level |
| ORRA-1568_PotteryArcade_Front | primary | 4 x 1.24 x 3.3 | 4 x 0 x 3 | 27,752 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1568_PotteryArcade_Glass | companion | 0.88 x 0 x 0.3 | one-off | 144 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1568_PotteryArcade_DoorLeaf | companion | 0.9 x 0.09 x 1.98 | one-off | 2,046 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1568_PotteryArcade_Ware | companion | 1.59 x 0.81 x 0.78 | one-off | 8,008 | 1 | middle of the half-round table on the wall face, floor level (connection 'table') |
| ORRA-1569_RepairCabin_Body | primary | 2.28 x 1.12 x 2.61 | one-off | 16,238 | 8 | middle of the back on the wall face, floor level |
| ORRA-1569_RepairCabin_Glass | companion | 1.92 x 0.76 x 1.11 | one-off | 216 | 0 | middle of the back on the wall face, floor level |
| ORRA-1569_RepairCabin_DropSash | companion | 0.96 x 0.04 x 1.21 | one-off | 1,348 | 1 | middle of the lower edge, street face |
| ORRA-1570_JoinerArcade_Front | primary | 4 x 1.68 x 3.3 | 4 x 0 x 3 | 6,278 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1570_JoinerArcade_TurnPanel | companion | 1.43 x 0.09 x 2.31 | one-off | 5,027 | 1 | turning axis: middle of the width and of the thickness, lower edge |
| ORRA-1570_JoinerArcade_PlankRack | companion | 3.47 x 0.68 x 0.44 | one-off | 3,806 | 1 | middle, underside of the ceiling beams (2.72 m) |
| ORRA-1571_CoopArcade_Counter | primary | 3.09 x 0.95 x 1.06 | one-off | 17,078 | 5 | middle of the keeper's side, floor level |
| ORRA-1571_CoopArcade_BinLid | companion | 0.55 x 0.29 x 0.06 | one-off | 536 | 1 | middle of the hinge line, underside |
| ORRA-1571_CoopArcade_BeamScale | companion | 0.65 x 0.21 x 0.57 | one-off | 1,996 | 1 | middle, on the counter |
| ORRA-1572_ArcadeBooth_Screen | primary | 2.9 x 0.38 x 1.86 | one-off | 7,472 | 3 | middle of the back, floor level |
| ORRA-1572_ArcadeBooth_Counter | companion | 2.2 x 0.73 x 1.03 | one-off | 11,068 | 4 | middle of the counter, floor level |
| ORRA-1572_ArcadeBooth_Goods | companion | 1.94 x 0.64 x 0.62 | one-off | 16,456 | 1 | middle of the counter, z = 0 on the board (0.775 m above the floor) |
| ORRA-1573_ArcadeBlind_Head | primary | 3.2 x 0.15 x 1.56 | one-off | 2,232 | 1 | middle of the head board, on the underside of the ceiling beams (2.72 m) |
| ORRA-1573_ArcadeBlind_ClothDown | companion | 2.97 x 0.05 x 2.36 | one-off | 4,928 | 1 | same origin as the head |
| ORRA-1573_ArcadeBlind_ClothUp | companion | 3.02 x 0.16 x 0.25 | one-off | 3,688 | 1 | same origin as the head |
| ORRA-1574_ArchFan_Awning | primary | 3.27 x 0.1 x 0.98 | one-off | 7,824 | 2 | middle of the opening at the spring line of the arch (x = 2.00, z = 1.77 of ArcadeStone_4m) |
| ORRA-1575_CeilingSign_Yoke | primary | 0.97 x 0.11 x 0.17 | one-off | 1,782 | 1 | middle, underside of the ceiling beams (2.72 m) |
| ORRA-1575_CeilingSign_BoardOval | companion | 0.8 x 0.06 x 0.45 | one-off | 1,960 | 1 | swing axis: middle between the two rings |
| ORRA-1575_CeilingSign_BoardShaped | companion | 0.86 x 0.06 x 0.44 | one-off | 1,432 | 1 | swing axis: middle between the two rings |
| ORRA-1576_ArcadePier_Free | primary | 0.63 x 0.63 x 2.91 | one-off | 1,116 | 3 | middle of the pier, floor level |
| ORRA-1576_ArcadePier_Respond | companion | 0.62 x 0.31 x 2.91 | one-off | 972 | 3 | middle of the back on the wall face, floor level |
| ORRA-1577_RingDado_1m | primary | 1 x 0.05 x 0.98 | 1 x 0 x 0.98 | 5,220 | 1 | lower left corner on the wall face, floor level |
| ORRA-1577_RingDado_Corner | companion | 0.3 x 0.3 x 0.98 | one-off | 2,936 | 2 | outer wall corner, floor level |
| ORRA-1577_RingDado_EndRight | companion | 0.29 x 0.05 x 0.98 | one-off | 1,424 | 1 | joint to the strip, wall face, floor level |
| ORRA-1577_RingDado_EndLeft | companion | 0.29 x 0.05 x 0.98 | one-off | 1,424 | 1 | joint to the strip, wall face, floor level |
| ORRA-1578_KeystoneNumber_52 | primary | 0.35 x 0.1 x 0.5 | one-off | 2,800 | 1 | middle of the keystone, on the wall face |
| ORRA-1578_KeystoneNumber_Blank | companion | 0.35 x 0.1 x 0.5 | one-off | 976 | 1 | middle of the keystone, on the wall face |
| ORRA-1579_PierCase_Cabinet | primary | 1.18 x 1.18 x 1.85 | one-off | 12,284 | 4 | middle of the pier, floor level |
| ORRA-1579_PierCase_Glass | companion | 0.99 x 0.99 x 1.08 | one-off | 192 | 0 | middle of the pier, floor level |
| ORRA-1579_PierCase_Goods | companion | 0.87 x 0.87 x 0.93 | one-off | 18,740 | 2 | middle of the pier, z = 0 on the lowest shelf (0.73 m above the floor) |
| ORRA-1580_BellLamp_Lantern | primary | 0.3 x 0.27 x 0.84 | one-off | 2,725 | 1 | ceiling fixing, underside of the beams (2.72 m) |
| ORRA-1580_BellLamp_CopperBell | companion | 0.24 x 0.25 x 0.3 | one-off | 1,892 | 1 | same origin as the lamp |
| ORRA-2061_SailQuay_Front | primary | 5.01 x 1.91 x 3.3 | 5 x 0 x 3 | 23,206 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2061_SailQuay_Glass | companion | 2.59 x 1.11 x 1.04 | one-off | 168 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2061_SailQuay_DoorLeaf | companion | 0.9 x 0.17 x 1.97 | one-off | 2,012 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2061_SailQuay_StormBoard | companion | 1.18 x 0.08 x 1.08 | one-off | 924 | 1 | middle of the lower edge, back face |
| ORRA-2062_StoreQuay_Front | primary | 5 x 2.11 x 3.3 | 5 x 0 x 3 | 34,406 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2062_StoreQuay_Glass | companion | 0.87 x 0 x 0.07 | one-off | 24 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2062_StoreQuay_DoorLeaf | companion | 0.86 x 0.17 x 1.98 | one-off | 1,900 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2062_StoreQuay_Flap | companion | 1.4 x 0.07 x 1.28 | one-off | 2,056 | 1 | hinge axis: middle of the upper edge |
| ORRA-2062_StoreQuay_Strut | companion | 0.02 x 0.08 x 1.12 | one-off | 486 | 1 | lower eye |
| ORRA-2063_BreadStorm_Frame | primary | 1.79 x 0.95 x 2.19 | one-off | 9,020 | 5 | middle of the opening on the wall face, floor level |
| ORRA-2063_BreadStorm_Glass | companion | 0.51 x 0 x 1 | one-off | 72 | 0 | middle of the opening on the wall face, floor level |
| ORRA-2063_BreadStorm_Leaf | companion | 0.39 x 0.05 x 1.06 | one-off | 772 | 1 | hinge line at the lower edge |
| ORRA-2064_HerbQuay_Front | primary | 5 x 1.67 x 3.3 | 5 x 0 x 3 | 25,714 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2064_HerbQuay_Glass | companion | 2.52 x 0.01 x 0.56 | one-off | 276 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2064_HerbQuay_DoorLeaf | companion | 0.88 x 0.13 x 2.01 | one-off | 3,598 | 1 | hinge line at the lower edge, leaf runs along +X when closed |
| ORRA-2065_TailorQuay_Front | primary | 5 x 1.91 x 3.31 | 5 x 0 x 3 | 29,262 | 10 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2065_TailorQuay_Glass | companion | 4.21 x 0.36 x 1.5 | one-off | 180 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2065_TailorQuay_DoorLeaf | companion | 0.88 x 0.17 x 2.01 | one-off | 2,436 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2066_FishQuay_Front | primary | 5 x 2.11 x 3.3 | 5 x 0 x 3 | 25,009 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2066_FishQuay_StormDoor | companion | 2.24 x 0.08 x 2.27 | one-off | 4,454 | 1 | middle of the width, on top of the rail |
| ORRA-2066_FishQuay_Catch | companion | 1.38 x 0.73 x 0.07 | one-off | 9,056 | 1 | middle of the counter slab; tilt it by 8 degrees about X like the slab (front edge down) |
| ORRA-2067_TeaQuay_Front | primary | 5.01 x 1.56 x 3.3 | 5 x 0 x 3 | 30,702 | 13 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2067_TeaQuay_Glass | companion | 4.27 x 1.09 x 1.21 | one-off | 420 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2067_TeaQuay_DoorLeaf | companion | 0.84 x 0.17 x 2.01 | one-off | 2,296 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-2068_PotteryQuay_Front | primary | 5 x 1.66 x 3.3 | 5 x 0 x 3 | 46,960 | 13 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2068_PotteryQuay_Glass | companion | 0.91 x 0 x 0.09 | one-off | 36 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2068_PotteryQuay_DoorLeaf | companion | 0.9 x 0.09 x 1.97 | one-off | 2,090 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2069_RepairDeckhouse_Body | primary | 2.54 x 1.87 x 2.63 | one-off | 22,432 | 7 | middle of the plan, on the paving |
| ORRA-2069_RepairDeckhouse_Glass | companion | 2.1 x 0.38 x 0.38 | one-off | 184 | 0 | middle of the plan, on the paving |
| ORRA-2069_RepairDeckhouse_Flap | companion | 1.61 x 0.06 x 0.98 | one-off | 1,792 | 1 | hinge axis: middle of the upper edge |
| ORRA-2070_JoinerQuay_Front | primary | 5.01 x 1.56 x 3.31 | 5 x 0 x 3 | 14,668 | 9 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2070_JoinerQuay_GateLeft | companion | 0.81 x 0.1 x 2.23 | one-off | 2,074 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2070_JoinerQuay_GateRight | companion | 0.81 x 0.07 x 2.23 | one-off | 1,750 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-2071_CoopQuay_Counter | primary | 2.87 x 0.82 x 1.47 | one-off | 14,563 | 2 | middle of the customers' side, on the paving |
| ORRA-2071_CoopQuay_StormLid | companion | 2.89 x 0.95 x 0.15 | one-off | 2,764 | 1 | hinge axis: middle of the back edge |
| ORRA-2072_HalfBoat_Booth | primary | 1.69 x 1.38 x 2.72 | one-off | 22,950 | 7 | middle of the open front, on the paving |
| ORRA-2073_SlideShade_Frame | primary | 3.2 x 1.65 x 1.52 | one-off | 4,488 | 4 | middle of the shade on the wall face, upper edge of the wall board |
| ORRA-2073_SlideShade_ClothOut | companion | 2.97 x 1.51 x 0.64 | one-off | 13,480 | 1 | same origin as the frame |
| ORRA-2073_SlideShade_ClothIn | companion | 2.97 x 0.25 x 0.29 | one-off | 13,480 | 1 | same origin as the frame |
| ORRA-2074_TinStripe_Awning | primary | 3.02 x 1.11 x 1.08 | one-off | 10,324 | 1 | middle of the wall flashing, on the wall face |
| ORRA-2075_SparSign_Bracket | primary | 0.15 x 1.14 x 1.19 | one-off | 4,830 | 2 | wall face at the height of the yard |
| ORRA-2075_SparSign_BoardRound | companion | 0.12 x 0.63 x 0.75 | one-off | 3,272 | 1 | middle between the two rings of the yard |
| ORRA-2075_SparSign_BoardTail | companion | 0.05 x 0.9 x 0.5 | one-off | 2,108 | 1 | middle between the two rings of the yard |
| ORRA-2076_QuayPier_Battered | primary | 0.5 x 0.72 x 3.3 | one-off | 3,352 | 5 | middle of the pier on the wall face, floor level |
| ORRA-2077_ScaleTiles_1m | primary | 1 x 0.04 x 0.35 | 1 x 0 x 0.36 | 5,636 | 1 | lower left corner on the wall face |
| ORRA-2077_ScaleTiles_Corner | companion | 0.29 x 0.29 x 0.36 | one-off | 2,772 | 2 | outer wall corner, lower edge |
| ORRA-2077_ScaleTiles_End | companion | 0.04 x 0.06 x 0.37 | one-off | 86 | 1 | joint to the strip, wall face, lower edge |
| ORRA-2078_PortholeNumber_9 | primary | 0.45 x 0.09 x 0.42 | one-off | 3,128 | 1 | middle of the disc on the wall face |
| ORRA-2078_PortholeNumber_Blank | companion | 0.45 x 0.09 x 0.42 | one-off | 1,864 | 1 | middle of the disc on the wall face |
| ORRA-2079_SeaCase_Body | primary | 1.41 x 0.38 x 1.38 | one-off | 4,608 | 2 | middle of the lower edge on the wall face |
| ORRA-2079_SeaCase_Glass | companion | 1.27 x 0.26 x 0.77 | one-off | 48 | 0 | middle of the lower edge on the wall face |
| ORRA-2079_SeaCase_Shutter | companion | 0.67 x 0.06 x 0.88 | one-off | 1,216 | 1 | hinge line at half height |
| ORRA-2079_SeaCase_Goods | companion | 1.18 x 0.16 x 0.85 | one-off | 9,458 | 1 | same origin as the case |
| ORRA-2080_SignalBall_Iron | primary | 0.15 x 0.59 x 1.84 | one-off | 2,732 | 3 | middle of the wall plate |
| ORRA-2080_SignalBall_Ball | companion | 0.28 x 0.31 x 0.28 | one-off | 2,396 | 1 | centre of the ball, on the axis of the mast |
| ORRA-2080_SignalBall_Lantern | companion | 0.18 x 0.18 x 0.34 | one-off | 2,144 | 1 | ring the lantern hangs from |
| ORRA-2561_SailMended_Front | primary | 4 x 0.93 x 3.3 | 4 x 0 x 3 | 18,729 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2561_SailMended_Glass | companion | 1.32 x 0 x 0.87 | one-off | 60 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2561_SailMended_DoorLeaf | companion | 0.87 x 0.17 x 2 | one-off | 2,884 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2562_StoreMended_Front | primary | 4 x 0.8 x 3.3 | 4 x 0 x 3 | 25,776 | 9 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2562_StoreMended_Glass | companion | 2.15 x 0.04 x 0.89 | one-off | 96 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2562_StoreMended_DoorLeaf | companion | 0.88 x 0.09 x 2.02 | one-off | 2,510 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2563_BreadMended_Frame | primary | 1.4 x 0.86 x 2.74 | one-off | 10,686 | 5 | middle of the old doorway on the wall face, floor level |
| ORRA-2563_BreadMended_Glass | companion | 0.33 x 0 x 1.07 | one-off | 36 | 0 | middle of the old doorway on the wall face, floor level |
| ORRA-2563_BreadMended_Leaf | companion | 1.12 x 0.07 x 1.17 | one-off | 1,580 | 1 | hinge line at the lower edge; the leaf runs along -X when closed |
| ORRA-2564_HerbMended_Front | primary | 4 x 0.66 x 3.3 | 4 x 0 x 3 | 24,869 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2564_HerbMended_Glass | companion | 3.06 x 0.01 x 1.4 | one-off | 228 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2564_HerbMended_DoorLeaf | companion | 0.86 x 0.17 x 2.02 | one-off | 2,884 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2565_TailorMended_Front | primary | 4.01 x 0.93 x 3.3 | 4 x 0 x 3 | 16,536 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2565_TailorMended_Glass | companion | 3.29 x 0.03 x 1.55 | one-off | 276 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2565_TailorMended_DoorLeaf | companion | 0.84 x 0.17 x 2.02 | one-off | 3,344 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-2566_FishMended_Front | primary | 4 x 1 x 3.3 | 4 x 0 x 3 | 14,936 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2566_FishMended_Gate | companion | 0.86 x 0.09 x 0.98 | one-off | 1,734 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-2566_FishMended_Catch | companion | 0.98 x 0.64 x 0.07 | one-off | 5,556 | 1 | middle of the stone counter, on its surface |
| ORRA-2567_TeaMended_Front | primary | 4 x 0.83 x 3.3 | 4 x 0 x 3 | 14,698 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2567_TeaMended_Glass | companion | 3.31 x 0.02 x 1.21 | one-off | 288 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2567_TeaMended_DoorLeaf | companion | 0.82 x 0.17 x 2 | one-off | 2,594 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-2567_TeaMended_DoorBench | companion | 1.96 x 0.46 x 0.52 | one-off | 1,763 | 1 | middle of the back edge on the ground; 4 cm of air to the wall |
| ORRA-2568_PotteryMended_Front | primary | 4 x 1.21 x 3.3 | 4 x 0 x 3 | 21,798 | 10 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2568_PotteryMended_Glass | companion | 3.05 x 0.02 x 1.07 | one-off | 168 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2568_PotteryMended_DoorLeaf | companion | 0.84 x 0.09 x 2 | one-off | 2,374 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-2568_PotteryMended_Ware | companion | 1 x 0.76 x 0.38 | one-off | 4,736 | 2 | middle of the crate on the ground |
| ORRA-2569_RepairWagon_Body | primary | 3.5 x 1.97 x 2.67 | one-off | 28,654 | 11 | middle of the plan, on the paving |
| ORRA-2569_RepairWagon_Glass | companion | 0.72 x 0 x 0.67 | one-off | 48 | 0 | middle of the plan, on the paving |
| ORRA-2569_RepairWagon_Flap | companion | 1.23 x 0.06 x 0.93 | one-off | 1,600 | 1 | hinge axis: middle of the upper edge |
| ORRA-2570_JoinerMended_Front | primary | 4 x 1.55 x 3.34 | 4 x 0 x 3 | 9,579 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-2570_JoinerMended_GateLeaf | companion | 1.52 x 0.14 x 2.4 | one-off | 3,484 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-2571_CoopMended_Counter | primary | 3.74 x 0.68 x 1.24 | one-off | 13,550 | 2 | middle of the length and depth, floor level; customers stand at -Y |
| ORRA-2571_CoopMended_Flap | companion | 0.66 x 0.5 x 0.07 | one-off | 768 | 1 | hinge axis at the counter end, upper face |
| ORRA-2571_CoopMended_CrateShelf | companion | 2.4 x 0.34 x 1.52 | one-off | 34,938 | 1 | middle of the length at the wall, floor level |
| ORRA-2572_PatchBooth | primary | 2.61 x 1.92 x 2.49 | one-off | 18,252 | 7 | middle of the plan on the ground; customers stand at -Y |
| ORRA-2572_PatchBooth_Goods | companion | 1.89 x 0.34 x 0.2 | one-off | 11,438 | 1 | middle of the counter, on its surface |
| ORRA-2573_FoldHood_Irons | primary | 2.32 x 0.11 x 1.15 | one-off | 1,498 | 3 | middle of the hinge axis of the hoops, on the wall face |
| ORRA-2573_FoldHood_ClothOut | companion | 2.21 x 1.02 x 1.21 | one-off | 14,068 | 4 | same origin as FoldHood_Irons |
| ORRA-2573_FoldHood_ClothIn | companion | 2.21 x 0.34 x 1.04 | one-off | 12,868 | 1 | same origin as FoldHood_Irons |
| ORRA-2574_MendedStripes_Awning | primary | 3.08 x 1.09 x 0.99 | one-off | 12,805 | 2 | middle of the upper edge on the wall face |
| ORRA-2575_KneeSign_Bracket | primary | 0.15 x 0.95 x 1.03 | one-off | 2,438 | 2 | lower end of the wall plate, middle, on the wall face |
| ORRA-2575_KneeSign_BoardCask | companion | 0.15 x 0.55 x 0.63 | one-off | 2,852 | 1 | middle between the two chains, at the eyes of the bracket |
| ORRA-2575_KneeSign_BoardKeys | companion | 0.04 x 0.72 x 0.55 | one-off | 1,824 | 1 | middle between the two chains, at the eyes of the bracket |
| ORRA-2576_MendedPilaster_Brick | primary | 0.58 x 0.19 x 3.31 | one-off | 2,212 | 3 | middle of the pilaster on the wall face, floor level; street 0.15 m lower |
| ORRA-2576_MendedPilaster_Banded | companion | 0.57 x 0.19 x 3.3 | one-off | 2,392 | 3 | middle of the pilaster on the wall face, floor level; street 0.15 m lower |
| ORRA-2577_ChevronTiles_A1m | primary | 1 x 0.03 x 0.28 | 1 x 0 x 0.29 | 1,172 | 1 | lower left corner on the wall face |
| ORRA-2577_ChevronTiles_B1m | companion | 1 x 0.03 x 0.28 | 1 x 0 x 0.29 | 1,444 | 1 | lower left corner on the wall face |
| ORRA-2577_ChevronTiles_C1m | companion | 1 x 0.03 x 0.28 | 1 x 0 x 0.29 | 1,216 | 1 | lower left corner on the wall face |
| ORRA-2577_ChevronTiles_Corner | companion | 0.37 x 0.37 x 0.29 | one-off | 940 | 2 | outer wall corner, lower edge |
| ORRA-2578_PatchedNumber_48 | primary | 0.4 x 0.08 x 0.3 | one-off | 3,196 | 1 | middle of the plaque on the wall face |
| ORRA-2578_PatchedNumber_Blank | companion | 0.4 x 0.08 x 0.3 | one-off | 576 | 1 | middle of the plaque on the wall face |
| ORRA-2579_RackCase_Body | primary | 1.21 x 0.44 x 1.69 | one-off | 5,204 | 5 | middle of the back edge on the ground, wall at y = 0 |
| ORRA-2579_RackCase_Glass | companion | 1.06 x 0.36 x 0.98 | one-off | 48 | 0 | middle of the back edge on the ground, wall at y = 0 |
| ORRA-2579_RackCase_Goods | companion | 0.85 x 0.26 x 0.9 | one-off | 7,324 | 1 | same origin as the case |
| ORRA-2580_SignalArm_Lamp | primary | 0.2 x 0.28 x 0.66 | one-off | 2,044 | 2 | middle of the back plate on the wall face |
| ORRA-2580_SignalArm_Arm | companion | 0.92 x 0.05 x 0.48 | one-off | 1,238 | 2 | axle of the arm |

### Notes per asset

* **ORRA-1561_SailArcade_Front**: Shop front of a sailcloth merchant under the arcade, 4.00 m: joinery in one flat stone arch, door on the left, three narrow lights over a long sewing bench. Door 0.87 m clear between the stop strips. Combine it with any V4 arcade slice.
* **ORRA-1561_SailArcade_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1561_SailArcade_DoorLeaf**: Half-glazed leaf with a cross-braced lower half. Opens outwards by up to -100 degrees about Z.
* **ORRA-1561_SailArcade_CeilingRolls**: Three long rolls of sailcloth in rope loops under the arcade ceiling. Lowest point 2.38 m above the walk.
* **ORRA-1561_ArcadeStone_4m**: Arcade slice, 4.00 m, for any V4 shop front: wide segment arch of rubble with dressed voussoirs, paved walk 1.98 m deep, beamed ceiling. The flat head at 3.00 m can carry an upper floor or a terrace. Clear height 2.56 m in the arch, 2.40 m at the brackets by the wall.
* **ORRA-1562_PantryArcade_Front**: Open front of a provisions store under the arcade, 4.00 m: long counter with a scale, a rail of onions, garlic, peppers and dried fish above it, passage of 0.80 m on the right. No glass; five loose boards close the counter at night.
* **ORRA-1562_PantryArcade_Wicket**: Low slatted gate for the passage. Opens outwards by up to 100 degrees about Z.
* **ORRA-1562_PantryArcade_NightBoard**: Night board for the counter of the provisions store, five side by side, 0.45 m apart, first middle at x = 0.655 m. By day they stand in the corner of the arcade.
* **ORRA-1562_PantryArcade_GoodsWall**: Goods wall seen behind the open counter: back wall with five shelves of jars and crates. Leave it out when you build a room behind the front.
* **ORRA-1562_ArcadeTimber_4m**: Arcade slice, 4.00 m, for any V4 shop front: two chamfered posts on stone feet with curved braces, a heavy lintel and beam ends that show under the edge of the floor. Posts at 1.00 and 3.00 m.
* **ORRA-1563_BreadCase_Bench**: Bread case that stands 0.46 m out into the arcade on a stone bench with a tiled back, for a wall opening of 1.50 x 1.30 m with its sill at 0.88 m. Two panes slide in brass rails; the baker fills the shelves from the room.
* **ORRA-1563_BreadCase_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1563_BreadCase_SlidingPane**: Sliding pane, used twice: at x = -0.357 m in the front rail and x = +0.357 m in the back rail; each slides 0.70 m behind the other. Clear glass, Nanite off.
* **ORRA-1563_BreadCase_Bread**: Bread for the three shelves of the case. Hide it when the bakery is sold out.
* **ORRA-1564_HerbArcade_Front**: Apothecary under the arcade, 4.00 m: dark blue-green joinery, round-headed window with coloured vessels, a cabinet of 24 drawers with a writing shelf that faces the walk. The drawers are fixed; one stands a little open. Door 0.87 m clear.
* **ORRA-1564_HerbArcade_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1564_HerbArcade_DoorLeaf**: Leaf with one tall light over two panels. Opens outwards by up to -100 degrees about Z.
* **ORRA-1564_ArcadeBrick_4m**: Arcade slice, 4.00 m, for any V4 shop front: two round brick arches of 1.52 m on stone imposts, string course above. Same walk, ceiling and head as the other slices, so they can stand in one row.
* **ORRA-1565_TailorArcade_Front**: Tailor under the arcade, 4.00 m: two windows whose glass bends round the corner into a dry lobby 0.90 m deep, brass sash bars, tailor's figures. Door 0.85 m clear. The lobby floor lies level with the walk.
* **ORRA-1565_TailorArcade_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1565_TailorArcade_DoorLeaf**: Glazed leaf with one big light. Opens into the lobby by up to 88 degrees about Z, then it lies along the curved window.
* **ORRA-1565_ArcadeIron_4m**: Arcade slice, 4.00 m, for any V4 shop front: two cast-iron columns, riveted girder with arched ring brackets and a panelled frieze. Columns stand at 1.00 and 3.00 m, so a row keeps an even spacing of 2.00 m.
* **ORRA-1566_FishArcade_Front**: Fish stall under the arcade, 4.00 m: three wet stone terraces step out 0.64 m into the walk, tiled risers, drain pipe, cold-water tap, hook rail. The fishmonger serves from the room; passage of 0.92 m under a brick arch on the left. The fish on the terraces are a separate mesh.
* **ORRA-1566_FishArcade_Catch**: Ice, sea weed and the catch for the three terraces. Hide it when the stall is closed.
* **ORRA-1567_TeaArcade_Front**: Tea house under the arcade, 4.00 m: a long wooden sill, 1.02 m high, sticks out 0.33 m into the walk; guests sit on high stools in front of it. The two sashes above it slide up by 0.62 m behind the fixed lights. Copper urn, cups and tea jars stand on the inner half. Door 0.85 m clear.
* **ORRA-1567_TeaArcade_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1567_TeaArcade_DoorLeaf**: Leaf with two tall lights and two narrow panels. Opens outwards by up to 100 degrees about Z.
* **ORRA-1567_TeaArcade_Sash**: Sliding sash of the tea house, used twice. Closed at 0, open at +0.62 m along Z. Contains its own glass; Nanite off.
* **ORRA-1567_TeaArcade_Stool**: High round stool for the sill of the tea house, seat 0.72 m. Place 3 or 4 of them 0.60 m in front of the wall face.
* **ORRA-1568_PotteryArcade_Front**: Pottery under the arcade, 4.00 m, brick: open window with three rails of hanging jugs and cups, a half-round table of three brick steps in front of it (0.88 m deep), door under a flat brick arch. Door 0.87 m clear. The ware on the steps is a separate mesh.
* **ORRA-1568_PotteryArcade_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1568_PotteryArcade_DoorLeaf**: Plank leaf with strap hinges. Opens outwards by up to -100 degrees about Z.
* **ORRA-1568_PotteryArcade_Ware**: Twenty-six vessels for the three steps of the table. Hide it when the shop is closed.
* **ORRA-1569_RepairCabin_Body**: Tool repair kiosk under the arcade: a glazed cabin with cut corners, 2.00 x 0.92 m, 2.60 m high under a copper roof, against the shop wall. The front light drops into the panelled base and leaves a serving hatch of 0.95 x 0.95 m. Not enterable; staff reach it from a door in the wall behind. Fits below the arcade beams at 2.72 m.
* **ORRA-1569_RepairCabin_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1569_RepairCabin_DropSash**: Drop light of the kiosk hatch. Closed at 0; open at -0.84 m along Z, then its top rail stands 0.37 m above the counter as a guard. Contains its own glass; Nanite off.
* **ORRA-1570_JoinerArcade_Front**: Carpenter's workshop under the arcade, 4.00 m, brick: one opening of 3.16 m with a middle post. Two wide panels turn about their own middle; at 90 degrees they stand half in the walk and show joints and mouldings. Joiner's bench inside. Clear way beside an open panel 0.64 m, so people use the left one opened to 90 degrees and the goods go out through both.
* **ORRA-1570_JoinerArcade_TurnPanel**: Turning panel, used twice. Turns freely about Z through its middle; closed at 0, open at 90 degrees (left panel -90, right panel +90 shows the samples to people who come from the left).
* **ORRA-1570_JoinerArcade_PlankRack**: Plank rack hanging from the arcade ceiling. Lowest point 2.28 m above the walk.
* **ORRA-1571_CoopArcade_Counter**: Supply counter of the co-operative for the arcade, 3.00 x 0.62 m, 0.96 m high: round corners with upright boards, three staved bins on the customers' side with loose lids, drawers and shelves on the keeper's side. Stands in the walk in front of any V4 shop; leave 0.75 m behind it for the keeper.
* **ORRA-1571_CoopArcade_BinLid**: Lid of a bin, used three times. Closed at 0; opens to -50 degrees about X, then it leans on the edge of the counter top.
* **ORRA-1571_CoopArcade_BeamScale**: Beam scale with two brass pans under an iron hoop, with four weights. For any counter.
* **ORRA-1572_ArcadeBooth_Screen**: Folding screen of three leaves, 2.87 m wide when open and 1.86 m high: lattice above, linen below. It closes the back of a vendor's place between two arcade piers; no roof is needed under the arcade.
* **ORRA-1572_ArcadeBooth_Counter**: Travelling counter: a board of 2.20 x 0.66 m with two steps lies on two chests that hold the goods on the way. Place it 0.95 m in front of the screen.
* **ORRA-1572_ArcadeBooth_Goods**: Cloths, thread, small jars and a crate of plums for the steps of the booth counter. Hide it when the vendor has gone.
* **ORRA-1573_ArcadeBlind_Head**: Head of a roll-down blind between two arcade piers, 3.20 m: oak board under the first ceiling beam, two pulleys, ropes down to a cleat on the right pier. The cloth is separate and comes in two states: down and rolled up. Place it 0.30 m behind the inner face of the arcade.
* **ORRA-1573_ArcadeBlind_ClothDown**: Striped cloth of the blind, let down: 2.94 m wide, lower edge 0.54 m above the walk, four tie lines for windy evenings. Swap it with ArcadeBlind_ClothUp; do not show both.
* **ORRA-1573_ArcadeBlind_ClothUp**: The same cloth rolled up under the head board in two rope slings. Lowest point 2.36 m above the walk.
* **ORRA-1574_ArchFan_Awning**: Fixed awning for the head of the wide stone arch: fourteen pleats in cream and yellow between a timber hub and the arch, scalloped edge below. It keeps the low sun out of the walk. Place it with the spring line at z = 1.77 m in bays with a counter or a bench; the scallops hang down to 1.57 m, too low for a way through.
* **ORRA-1575_CeilingSign_Yoke**: Timber yoke on two iron straps for a sign that hangs crosswise over the arcade walk, so that people who walk along read it. Turn it by 90 degrees: the beams run across the walk, the yoke hangs from two neighbouring ones or from one beam lengthwise.
* **ORRA-1575_CeilingSign_BoardOval**: Oval board, 0.80 x 0.37 m, blue frame, both faces blank and light for lettering. Lower edge about 2.12 m above the walk. May swing by a few degrees about X.
* **ORRA-1575_CeilingSign_BoardShaped**: Shaped board, 0.86 x 0.39 m, plum frame, both faces blank and light for lettering. Lower edge about 2.12 m above the walk. May swing by a few degrees about X.
* **ORRA-1576_ArcadePier_Free**: Free-standing limestone pier for the corner of an arcade, shaft 0.45 m square with chamfered corners, foot and head 0.62 m, head at 2.60 m to carry a beam or girder of the arcade slices. The foot reaches 0.30 m below the floor. All four sides are dressed.
* **ORRA-1576_ArcadePier_Respond**: Respond: the front half of the same pier, against a wall where an arcade begins or ends.
* **ORRA-1577_RingDado_1m**: Glazed dado for arcade walls, 1.00 x 0.98 m, up to 48 mm deep: skirting, five rows of field tiles, a border of linked rings and a moulded cap. Tiles in x; the ring border repeats every 0.25 m.
* **ORRA-1577_RingDado_Corner**: Outer corner of the dado, 0.25 m to either side, with rounded corner pieces and a mitred cap.
* **ORRA-1577_RingDado_EndRight**: Right end of the dado with an upright glazed nosing, 0.29 m wide.
* **ORRA-1577_RingDado_EndLeft**: Left end of the dado with an upright glazed nosing, 0.29 m wide.
* **ORRA-1578_KeystoneNumber_52**: Number on a keystone: wedge-shaped stone, 0.30 x 0.50 m, with an oval glazed disc, number 52 in relief. Set it over the crown of an arch, for ArcadeStone_4m at x = 2.00, z = 2.76 m. KeystoneNumber_Blank has the disc without figures.
* **ORRA-1578_KeystoneNumber_Blank**: The same keystone with an empty glazed disc for your own figures.
* **ORRA-1579_PierCase_Cabinet**: Glazed show case that goes round the free-standing arcade pier like a collar: 1.04 m square, 2.01 m high, stands on the foot of the pier (0.16 m). Three shelf levels, seen from all sides. In reality it comes in two halves; here it is one mesh.
* **ORRA-1579_PierCase_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1579_PierCase_Goods**: Goods for the three shelf levels of the pier case: jars, small bottles, rolled cloth.
* **ORRA-1580_BellLamp_Lantern**: Night-shift lamp for the arcade ceiling, seen from both ends of the walk: an amber glass between three guide rods. The copper bell (separate) hangs above it while the night shift is open and is lowered over the glass when the shop is closed. Put a point light at the connection 'light'. Lowest point of the lamp 2.04 m, pull cord 1.88 m above the floor.
* **ORRA-1580_BellLamp_CopperBell**: Copper bell. At 0 the glass is open; move it down by 0.225 m along Z to cover the glass.
* **ORRA-2061_SailQuay_Front**: Quay front of a sailcloth merchant, 5.00 m: bleached weatherboards, a glazed screen that shelters the door from the side wind, a window of three lights over a copper-clad sill, slate rain roof with gutter and downpipe. Door 0.87 m clear, threshold 3 cm high. Clear height under the eave 2.27 m.
* **ORRA-2061_SailQuay_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2061_SailQuay_DoorLeaf**: Half-glazed leaf with a plank lower half and a cross brace. Opens outwards by up to -88 degrees about Z, then it lies in front of the wind screen.
* **ORRA-2061_SailQuay_StormBoard**: Storm board with rope handles, used twice: at x = 2.81 and 3.99 m, y = -0.112, z = 0.965 m it closes one half of the window. By day the boards lean against the wall below it.
* **ORRA-2062_StoreQuay_Front**: Quay front of a provisions store, 5.00 m, rubble: door in the middle on a high stone threshold (6 cm), an open stall window of 1.32 m on either side with crates and jars, shingle rain roof with gutter. The window boards hang from the head and stand out as a second roof by day. Door 0.83 m clear.
* **ORRA-2062_StoreQuay_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2062_StoreQuay_DoorLeaf**: Leaf with a small light over three plank fields. Opens outwards by up to -92 degrees about Z.
* **ORRA-2062_StoreQuay_Flap**: Heavy shop flap, used twice. Closed at 0; stands out as a roof at -75 degrees about X, its free edge then 1.20 m in front of the wall and 1.86 m above the floor, below the eave. Hold it with two StoreQuay_Strut: lower eye in the jamb at z = 1.40 m, upper eye on the flap 0.91 m from the hinge line.
* **ORRA-2062_StoreQuay_Strut**: Iron strut with a hand grip. Two hold a raised flap: lower eye in the jamb 1.40 m above the floor.
* **ORRA-2063_BreadStorm_Frame**: Serving window of a bakery on the quay for a wall opening of 1.50 x 1.20 m, sill at 0.95 m: two boarded cheeks and a copper roof keep wind and rain off, the counter slopes outwards by 9 degrees so that it drains. Bread shelves behind fixed lights on the right, on the left an opening of 0.76 m with a folding leaf. Reaches 0.51 m in front of the wall.
* **ORRA-2063_BreadStorm_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2063_BreadStorm_Leaf**: Folding leaf, used twice: the second hangs on the edge of the first (connection 'next'). Closed both at 0; open the first at -90 degrees over the counter and fold the second by 178 degrees onto it; both then stand in front of the left cheek. Contains its own glass; Nanite off.
* **ORRA-2064_HerbQuay_Front**: Quay front of an apothecary, 5.00 m: three round windows with bolted brass frames and thick glass, each with a coloured show vessel, stone base up to 0.70 m against splash water, copper rain roof with gutter. Door on the right, 0.85 m clear, threshold 3 cm.
* **ORRA-2064_HerbQuay_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2064_HerbQuay_DoorLeaf**: Boarded leaf with a round light and a copper kick sheet. Opens outwards by up to -100 degrees about Z. The light is dark glass from outside, not a hole.
* **ORRA-2065_TailorQuay_Front**: Quay front of a tailor, 5.00 m: two show windows of three lights each that lean 0.24 m outwards at the top, so that rain drips clear of the glass, boarded base on a stone foot, copper drip hoods, slate rain roof with gutter. Door in the middle, 0.85 m clear, threshold 3 cm.
* **ORRA-2065_TailorQuay_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2065_TailorQuay_DoorLeaf**: Leaf with one light over two panels. Opens outwards by up to -100 degrees about Z.
* **ORRA-2066_FishQuay_Front**: Quay front of a fish stall, 5.00 m, open: riveted girder on three cast columns, two stone counters that drain towards the quay, tiled fronts, passage of 0.86 m between them, wet flagstones with a grated drain. Two boarded doors slide in front of the opening on a flat rail under a copper cover.
* **ORRA-2066_FishQuay_StormDoor**: Sliding storm door of the fish stall, used twice on the rail (y = -0.106, z = 2.215 m). Closed at x = 1.38 and 3.62 m. Both hang on open rollers on one rail: for opening hours lift them off, or slide them past the ends of the bay where a plain wall follows.
* **ORRA-2066_FishQuay_Catch**: Ice and catch for one counter of the quay stall, used twice.
* **ORRA-2067_TeaQuay_Front**: Quay front of a tea house, 5.00 m: two benches with cushions between three glazed wind screens, small tables, a wide window behind them and a clay-tiled rain roof carried by the posts of the screens. Seat 0.51 m. Door 0.81 m clear on the right.
* **ORRA-2067_TeaQuay_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2067_TeaQuay_DoorLeaf**: Leaf with three rows of small lights over a panel. Opens outwards by up to 88 degrees about Z.
* **ORRA-2068_PotteryQuay_Front**: Quay front of a pottery, 5.00 m, brick: wall niche 2.60 m wide with twelve compartments, the ware is held by three rope nets because of the wind, packed crates and two big jars on the quay, clay-tiled rain roof with gutter. All ware is part of the mesh. Door 0.87 m clear.
* **ORRA-2068_PotteryQuay_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2068_PotteryQuay_DoorLeaf**: Plank leaf with strap hinges and a copper kick sheet. Opens outwards by up to -100 degrees about Z.
* **ORRA-2069_RepairDeckhouse_Body**: Repair kiosk for the quay, 2.10 x 1.44 m, 2.38 m high (2.63 m with the stove pipe): a small deckhouse on two skids with lashing rings, barrel roof of sheet copper, a round light in either end wall, serving hatch of 1.60 x 0.98 m. A crane can lift it away in the storm season. Not enterable; the back wall carries the tools.
* **ORRA-2069_RepairDeckhouse_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2069_RepairDeckhouse_Flap**: Hatch cover of the kiosk. Closed at 0; as a sun and rain roof at -84 degrees about X, just below the eave.
* **ORRA-2070_JoinerQuay_Front**: Quay front of a joiner who mends boats, 5.00 m: weatherboards, a gate opening of 3.24 x 2.26 m, plank rack on iron arms and two oars under the shingle rain roof. The gate has two folding pairs of leaves.
* **ORRA-2070_JoinerQuay_GateLeft**: Leaf of the folding gate. Used for the outer leaf on the left and, hung on the connection 'next', for the inner one. Outer leaf: closed at 0, open at -95 degrees; inner leaf folds back on it by 178 degrees.
* **ORRA-2070_JoinerQuay_GateRight**: Leaf of the folding gate. Mirror image for the right side. Outer leaf: closed at 0, open at +95 degrees; inner leaf folds back on it by 178 degrees.
* **ORRA-2071_CoopQuay_Counter**: Supply counter for the open quay, 2.70 x 0.72 m, 0.95 m high: iron-shod posts, rough boards, a rope fender for sacks and barrows, back board with pigeonholes for slips. A copper-covered lid closes the whole counter at night. Open side with shelves for the keeper.
* **ORRA-2071_CoopQuay_StormLid**: Storm lid of the counter. Closed: +31 degrees about X (it slopes down towards the customers and its apron overlaps the counter edge). Open: -178 degrees, then it hangs behind the back board.
* **ORRA-2072_HalfBoat_Booth**: Vendor's booth on the quay made of the front half of an old rowing boat that stands upright on its cut end: clinker planking 1.60 m wide and 0.76 m deep keeps wind and rain off, four shelves between the ribs, a counter in front, a cradle of struts behind. 2.72 m high. The vendor stands beside it.
* **ORRA-2073_SlideShade_Frame**: Frame of a shade for a shop on the quay, 3.10 m wide, reaches 1.64 m out: two iron rails with struts, a copper hood at the wall and a halyard with cleat. The cloth slides on the rails and goes under the hood when the wind gets up. Mount it with the origin at 2.85 m: the front bar is then at 2.33 m, the struts start at 1.73 m.
* **ORRA-2073_SlideShade_ClothOut**: Sailcloth of the shade, drawn out: nine battens with brass rings on the rails, the cloth hangs in eight waves. The scalloped edge ends 2.12 m above the floor at a mounting height of 2.85 m. Swap it with SlideShade_ClothIn.
* **ORRA-2073_SlideShade_ClothIn**: The same sailcloth pushed together under the copper hood: eight deep folds, 0.30 m deep. Do not show it together with SlideShade_ClothOut.
* **ORRA-2074_TinStripe_Awning**: Fixed awning for a window on the quay, 3.00 m wide, 1.10 m deep: ten strips of sheet painted cream and dark green in turn, rolled seams, each strip ends in a round tab; four wall irons, copper flashing. Cloth would not last there. Mounted at 2.70 m the tabs end at 2.11 m and the wall irons at 1.72 m.
* **ORRA-2075_SparSign_Bracket**: Sign bracket for the quay made from a short mast and a yard: two iron hoops on the wall, copper caps, a rope with turnbuckle holds the end of the yard. Reaches 1.14 m out. Two rings 0.58 m apart take the board; a storm line leads from the board back to the mast. Mount it at 2.95 m or higher.
* **ORRA-2075_SparSign_BoardRound**: Round board, 0.63 m across, made like a barrel head: five boards in a ring of staves with two iron hoops, both faces blank and light for lettering. Hangs across the street front, so that people who walk along the quay read it. The ring below takes the storm line.
* **ORRA-2075_SparSign_BoardTail**: Long board with a swallow tail, 0.90 x 0.34 m, blue edge moulding, both faces blank and light for lettering. Hangs across the street front, so that people who walk along the quay read it. The ring below takes the storm line.
* **ORRA-2076_QuayPier_Battered**: Pier between two shop fronts on the quay, 3.00 m high, with its own piece of wall: a module of 0.50 m, so bays of 5.00 m then follow each other every 5.50 m. It stands up between the rain roofs, which end at its sides. The foot is drawn out by 0.21 m against splash and carts, two fender timbers under iron straps with a mooring ring, copper cap. The foot reaches 0.30 m below the floor.
* **ORRA-2077_ScaleTiles_1m**: Border of glazed fish-scale tiles between two rope mouldings, 1.00 x 0.36 m, 36 mm deep. The scales overlap downwards, so rain and spray run off. Tiles in x.
* **ORRA-2077_ScaleTiles_Corner**: Outer corner of the fish-scale border, 0.25 m to either side, with a rounded terracotta corner piece.
* **ORRA-2077_ScaleTiles_End**: End piece of the border, 45 mm wide, for the left end. It is symmetrical: turn it by 180 degrees about Y (and lift it by 0.36 m) for the right end.
* **ORRA-2078_PortholeNumber_9**: House number for the quay: glazed disc 0.23 m across with the figure 9 in relief, held by a bolted brass ring like a ship's porthole, on an eight-sided board with a small copper hood. Mount the middle at about 1.75 m.
* **ORRA-2078_PortholeNumber_Blank**: The same plaque with an empty disc for your own figures. Mount the middle at about 1.75 m.
* **ORRA-2079_SeaCase_Body**: Show case for the outside wall of a shop on the quay, 1.30 x 0.92 m, 0.32 m deep: glass on three sides, two shelves with brass fiddle rails that keep the goods in place, copper roof, wall brackets. Two shutters close it before a storm. Mount the lower edge at 1.00 m.
* **ORRA-2079_SeaCase_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2079_SeaCase_Shutter**: Storm shutter, used twice: left side as it is, right side turned by 180 degrees about Y. Closed at 0; open it by -100 degrees about Z (right side +100), then it stands beside the case.
* **ORRA-2079_SeaCase_Goods**: Goods for the wall case: model of a two-masted boat on a stand, jars, bottles, pulley blocks, rope, spools, a brass box compass with a plain dial and copper flasks. All of it stands on the three levels behind the fiddle rails.
* **ORRA-2080_SignalBall_Iron**: Signal iron beside the shutter of a shop on the quay: a mast 0.42 m in front of the wall, on which a copper ball is hoisted while the night shift works; below it hangs a caged lantern. Halyard with cleat on the wall. Mount the plate at about 2.60 m.
* **ORRA-2080_SignalBall_Ball**: Signal ball, two copper halves painted red, bolted at the rim, with a tube for the mast. Two positions: up (z = 0.79 m of the iron) while the night shift works, down (z = 0.35 m) when it does not.
* **ORRA-2080_SignalBall_Lantern**: Caged lantern with amber glass, 0.18 m across, 0.34 m high. Lit while the night shift works: put a point light of about 1800 K at the flame (z = -0.21 m) and lower the emissive value of the glow material when it is off.
* **ORRA-2561_SailMended_Front**: Old cart gate of a sailcloth merchant, closed later: door in the left half, on the right a window of two parts that do not match, below it two house shutters in red and sage nailed in as panels, a strip of new wood above the shorter one. The arch head is boarded. New foot under the middle post, brick patch and rack on the wall. Door 0.84 m clear.
* **ORRA-2561_SailMended_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2561_SailMended_DoorLeaf**: Half-glazed leaf with a copper kick plate and two iron angles on loose joints. Opens outwards by up to -100 degrees about Z; stop strips behind it keep it from swinging in.
* **ORRA-2562_StoreMended_Front**: Rubble front of a provisions store. The right one of two old windows is walled up with bricks to a niche with two shelves; below the left window a box of potatoes and turnips was put into the opening. One new lintel lies over both, bricks replace a broken jamb, one plank of the blank sign board is new. Door 0.85 m clear.
* **ORRA-2562_StoreMended_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2562_StoreMended_DoorLeaf**: Ledged plank leaf; the lower strap hinge is newer than the upper one, two boards have been replaced. Opens outwards by up to -100 degrees about Z; stop strips behind it keep it from swinging in.
* **ORRA-2563_BreadMended_Frame**: Serving window made of an old doorway of 1.10 x 2.20 m: the lower half of the plank door is nailed shut, a counter slab lies on two brackets (it broke and is held by two iron cramps), above it a fixed light with bread shelves on the left and an open half of 0.55 m on the right. A bread peel with a bound handle hangs over it. Sticks out 0.24 m.
* **ORRA-2563_BreadMended_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2563_BreadMended_Leaf**: Upper half of the old plank door with one new board. Closes the serving window at 0 and lies on the wall beside it at 178 degrees about Z; the outer side then faces the wall.
* **ORRA-2564_HerbMended_Front**: Plastered front of an apothecary. The right window was wider than the shop needed: twenty herb drawers from the cabinet inside now fill its lower half, one knob is missing, two fronts are new, one drawer stands open. The door lintel is cracked and rests on a riveted iron angle. Door 0.83 m clear.
* **ORRA-2564_HerbMended_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2564_HerbMended_DoorLeaf**: Leaf with six lights over a panel; a board stands in for the lowest light on the hinge side, brass kick plate. Opens outwards by up to -100 degrees about Z; stop strips behind it keep it from swinging in.
* **ORRA-2565_TailorMended_Front**: Timber-framed front of a tailor. A post was cut out for a wide window; a new beam on iron plates carries its load, one large pane stands next to an older sash with six. On the right the small leaded window of the house is still there, one pane closed with copper. The sign board was shortened and its rest hung over the door. Door 0.81 m clear.
* **ORRA-2565_TailorMended_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2565_TailorMended_DoorLeaf**: Leaf with one tall light over two panels; new foot on the hinge stile, iron angle at the top. Opens outwards by up to 100 degrees about Z; stop strips behind it keep it from swinging in.
* **ORRA-2566_FishMended_Front**: Open front of a fish stall after several repairs: the split beam sits between bolted iron plates, one of the two cast columns was replaced by a timber post with a bolster, the stone counter was extended with boards under sheet copper, broken tiles were made good with bricks and odd tiles, the hook rail is lashed from two bars. Passage of 0.85 m on the right with a half-height door.
* **ORRA-2566_FishMended_Gate**: Half-height door of the passage beside the counter, with new boards and a cap that serves as a shelf. Opens outwards by up to 100 degrees about Z.
* **ORRA-2566_FishMended_Catch**: Ice and catch for the stone part of the repaired fish counter.
* **ORRA-2567_TeaMended_Front**: Front of a tea house. Its wide window is put together from four sashes of four different houses, each with its own paint and bars; boards fill the height above the two shorter ones. A copper flue for the newer stove leaves the wall through a brick patch. Door 0.79 m clear.
* **ORRA-2567_TeaMended_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2567_TeaMended_DoorLeaf**: Leaf with four lights over a cross-braced plank field; iron angles hold the hinge stile, a piece of the other stile is new. Opens outwards by up to 100 degrees about Z; stop strips behind it keep it from swinging in.
* **ORRA-2567_TeaMended_DoorBench**: Bench made of an old panelled door on two stone blocks, with cushions. Seat 0.51 m.
* **ORRA-2568_PotteryMended_Front**: Brick front of a pottery whose damaged foot was dressed with shards of tiles and pots. Two plank shelves on pieces of clay pipe carry ware on the street side, the upper one is new; a small clay-tiled roof covers the door. Door 0.81 m clear.
* **ORRA-2568_PotteryMended_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2568_PotteryMended_DoorLeaf**: Ledged plank leaf with a tiled handle plate and one new board. Opens outwards by up to -100 degrees about Z; stop strips behind it keep it from swinging in.
* **ORRA-2568_PotteryMended_Ware**: Loose ware for the pavement in front of the pottery: crate with four pots, a stack of bowls, two single pots.
* **ORRA-2569_RepairWagon_Body**: Tool repair kiosk made of an old goods wagon, 2.90 x 1.56 m, 2.41 m high (2.66 m with the stove pipe): it stands on stone blocks, the axles are cut off, one wheel leans on the end wall. Serving hatch of 1.22 x 0.92 m cut into the side, new boards between the old blue and cream ones, sheet copper over the holes, roof cloth in three widths. Not enterable; the back wall carries the tools.
* **ORRA-2569_RepairWagon_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2569_RepairWagon_Flap**: Hatch cover sawn out of the wagon side: the boards carry the same blue and cream. Closed at 0, open as a small roof at -100 degrees about X.
* **ORRA-2570_JoinerMended_Front**: Rubble front of a carpenter. The left half of the old gate is closed with a frame of eight fields, each filled with another sample of the trade: raised panel, herring boards, lattice, star, louvres, beaded boards, slanted boards, twin panel. A raking shore of two timbers holds the wall on the right; it takes 1.2 m of the pavement. Gate leaf 1.50 m wide, opens outwards by up to 88 degrees.
* **ORRA-2570_JoinerMended_GateLeaf**: Gate leaf of old and new boards. A tie rod with a turnbuckle and a small iron wheel under the free end keep it from sagging. Closed at 0, open outwards at 88 degrees about Z.
* **ORRA-2571_CoopMended_Counter**: Supply counter of the cooperative, 3.70 m, put together from what three shops left behind: a panelled counter with an oak top, a tiled block with a cracked stone slab on iron cramps, and an end piece of four boxes under a thick plank. The tops lie at 0.90 to 0.94 m. Passage of 0.65 m at the wall, closed by a flap.
* **ORRA-2571_CoopMended_Flap**: Flap over the passage. Closed at 0, open at -100 degrees about Y.
* **ORRA-2571_CoopMended_CrateShelf**: Shelf behind the counter: twelve boxes of different makers laid on their sides, joined with nails and stocked with vegetables, jars, cloth and parcels. 2.40 m wide, 0.34 m deep.
* **ORRA-2572_PatchBooth**: Market booth, 2.20 x 1.44 m between the posts, 2.45 m high, mended for years: a turned stair post, a spar with rope whippings, a squared post with a new foot and one with old blue paint carry a ridge roof sewn from widths of four cloths and patched. An old door on two trestles is the counter, stones on ropes hold the frame down in the wind.
* **ORRA-2572_PatchBooth_Goods**: Goods for the counter of the mended booth: three boxes with apples, pears and onions, four pots.
* **ORRA-2573_FoldHood_Irons**: Wall irons and batten of a folding hood, 2.20 m between the pins. Mount the pins at 2.25 m above the street. The cloth is a separate mesh, open or folded; both share this origin.
* **ORRA-2573_FoldHood_ClothOut**: Hood open: three hoops, cloth in five widths, side fans and a scalloped edge. Reaches 1.04 m in front of the wall; its edge hangs 0.25 m below the pins. The middle hoop broke and was replaced by an ash bough lashed to the old iron ends; one width, one side field and a patch are of other cloth.
* **ORRA-2573_FoldHood_ClothIn**: The same hood folded up and tied to the batten with two ropes; it stands 0.35 m out from the wall.
* **ORRA-2574_MendedStripes_Awning**: Fixed awning, 3.06 x 1.07 m, mended several times: yellow stripes, one width in another stripe, one in plain canvas, two patches, a spliced front rail with iron bands. The strut on the right was lost, a rope from the wall holds the rail. Mount the upper edge at 2.75 m; the scallops then end 2.04 m above the street.
* **ORRA-2575_KneeSign_Bracket**: Sign bracket from the grown knee of an old boat. The bend cracked and is held by two iron plates with four bolts, the wall plate is new, a rod to the wall relieves the tip. The boards hang from two eyes 0.44 m apart, middle 0.64 m from the wall. Mount the lower end at 2.35 m.
* **ORRA-2575_KneeSign_BoardCask**: Sign from the head of an old cask, 0.54 m across: eighteen staves cut short, two hoops, painted head boards without lettering, one of them new.
* **ORRA-2575_KneeSign_BoardKeys**: Old sign board, 0.72 x 0.44 m, split along the grain and joined again with three butterfly keys; both sides painted, no lettering.
* **ORRA-2576_MendedPilaster_Brick**: Limestone pilaster, 0.43 m wide, 3.0 m high, 0.105 m proud. Two drums of the shaft were rebuilt in brick, the stone above them is newly cut and tied to the next one with an iron cramp. Set it on the joint of two bays; both sides may meet the strips of 0.24 m that the fronts leave free.
* **ORRA-2576_MendedPilaster_Banded**: The same pilaster with a crack through four drums, held by two iron bands with tightening bolts and one cramp; the top drum is new.
* **ORRA-2577_ChevronTiles_A1m**: Border of chevron tiles with moulded edging, 1.00 x 0.286 m, 30 mm deep, tiles in x. One tile was replaced by unglazed clay, one was set upside down.
* **ORRA-2577_ChevronTiles_B1m**: Second length with other repairs: a dotted tile from another workshop, one gap filled with mortar, one clay piece in the lower edging. Mix it with A so that the repairs do not repeat.
* **ORRA-2577_ChevronTiles_C1m**: Third length with one repair: two pieces of brick in place of a tile.
* **ORRA-2577_ChevronTiles_Corner**: Outer corner of the chevron border, 0.333 m to either side, with a terracotta corner bead.
* **ORRA-2578_PatchedNumber_48**: Number 48 on two tiles in a stone frame, 0.40 x 0.30 m, the tiles 1 cm behind the wall face. The 4 has a crack held by two brass staples; the 8 was made later, light on dark. A brick closes a broken corner of the frame. Cut 5 cm deep into the wall or leave the frame 28 mm proud.
* **ORRA-2578_PatchedNumber_Blank**: The same frame with two empty tiles for your own figures.
* **ORRA-2579_RackCase_Body**: Standing show case for the wall beside a shop door, 1.12 x 0.44 m, 1.69 m high. The shelves hang in toothed rails and can be moved; one is a slab of slate, one is new wood. The cracked front pane is held by a strip of lead with two discs, the left side is boarded up, one turned leg was replaced by a square one on two blocks.
* **ORRA-2579_RackCase_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-2579_RackCase_Goods**: Goods for the repaired show case: jars, cloth, bottles, bowls and spools on four levels.
* **ORRA-2580_SignalArm_Lamp**: Lamp of a shift signal beside the shutter of a shop: iron box with an amber lens, copper hood, above it the axle of the arm. Put a spot light of about 1800 K in front of the lens while the night shift works. Mount it at about 2.40 m.
* **ORRA-2580_SignalArm_Arm**: Signal arm with a counterweight and a round iron shutter. Level (0 degrees): the disc covers the lamp, the shop is shut. Night shift: turned by -42 degrees about Y until it rests on the iron stop, the arm points up and the lamp is free. The arm broke once and is held between two splints.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_ClothStripedYellow | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_CopperSheetSea | 1.0 | 1024 px |  |
| M_BM_CrushedIce | 0.5 | 1024 px |  |
| M_BM_FishSkins | 1.0 | 1024 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlassAmber | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_GlassSeaGreen | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_Ochre | 4.0 | 2048 px | 0.9 x 0.72 x 0.5, everywhere |
| M_BM_LimePlaster_Rose | 4.0 | 2048 px | 0.86 x 0.64 x 0.56, everywhere |
| M_BM_LimePlaster_SeaGrey | 4.0 | 2048 px | 0.68 x 0.77 x 0.79, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_BlueGreen | 1.0 | 1024 px | 0.07 x 0.145 x 0.15, painted area only (ORM blue) |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DarkPlum | 1.0 | 1024 px | 0.15 x 0.078 x 0.098, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_Mustard | 1.0 | 1024 px | 0.42 x 0.285 x 0.105, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Fresh | 2.0 | 2048 px | 1.3 x 1.14 x 0.92, everywhere |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 92 passed clean, 85 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1561_SailArcade_Front: texel_density: M_BM_RopeFibre: 2.74x the density its 0.125 m tile implies
* ORRA-1561_SailArcade_Glass: pivot: origin is 0.887 m outside the bounds
* ORRA-1561_SailArcade_CeilingRolls: texel_density: M_BM_RopeFibre: 2.56x the density its 0.125 m tile implies
* ORRA-1561_ArcadeStone_4m: seam_x: all 326 open seam vertices lie within 1 mm of the opposite edge; 6 of 401 capped seam vertices are more than 1 mm from the opposite edge (worst 41.0 mm): ends are closed, so a visible step, not a hole
* ORRA-1562_PantryArcade_Front: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.26x the density its 1.0 m tile implies; M_BM_FishSkins: 4.14x the density its 1.0 m tile implies
* ORRA-1562_PantryArcade_Wicket: pivot: origin is 0.060 m outside the bounds
* ORRA-1562_PantryArcade_GoodsWall: pivot: origin is 1.642 m outside the bounds
* ORRA-1563_BreadCase_Glass: pivot: origin is 0.910 m outside the bounds
* ORRA-1563_BreadCase_Bread: pivot: origin is 0.013 m outside the bounds
* ORRA-1564_HerbArcade_Glass: pivot: origin is 0.650 m outside the bounds
* ORRA-1564_ArcadeBrick_4m: seam_x: all 307 open seam vertices lie within 1 mm of the opposite edge; 3 of 398 capped seam vertices are more than 1 mm from the opposite edge (worst 38.0 mm): ends are closed, so a visible step, not a hole
* ORRA-1565_TailorArcade_Glass: pivot: origin is 0.450 m outside the bounds
* ORRA-1566_FishArcade_Front: texel_density: M_BM_FishSkins: 2.83x the density its 1.0 m tile implies
* ORRA-1566_FishArcade_Catch: pivot: origin is 1.750 m outside the bounds
* ORRA-1566_FishArcade_Catch: texel_density: M_BM_FishSkins: 4.98x the density its 1.0 m tile implies
* ORRA-1567_TeaArcade_Glass: pivot: origin is 1.817 m outside the bounds
* ORRA-1568_PotteryArcade_Glass: pivot: origin is 2.061 m outside the bounds
* ORRA-1568_PotteryArcade_DoorLeaf: pivot: origin is 0.010 m outside the bounds
* ORRA-1568_PotteryArcade_Ware: pivot: origin is 0.300 m outside the bounds
* ORRA-1569_RepairCabin_Body: texel_density: M_BM_RopeFibre: 2.78x the density its 0.125 m tile implies
* ORRA-1569_RepairCabin_Glass: pivot: origin is 0.998 m outside the bounds
* ORRA-1571_CoopArcade_Counter: texel_density: M_BM_FoodSkins: 2.17x the density its 1.0 m tile implies
* ORRA-1572_ArcadeBooth_Counter: texel_density: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies
* ORRA-1572_ArcadeBooth_Goods: texel_density: M_BM_FoodSkins: 3.26x the density its 1.0 m tile implies
* ORRA-1573_ArcadeBlind_Head: texel_density: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies
* ORRA-1573_ArcadeBlind_ClothDown: pivot: origin is 0.074 m outside the bounds
* ORRA-1573_ArcadeBlind_ClothDown: texel_density: M_BM_RopeFibre: 3.65x the density its 0.125 m tile implies
* ORRA-1573_ArcadeBlind_ClothUp: pivot: origin is 0.111 m outside the bounds
* ORRA-1573_ArcadeBlind_ClothUp: texel_density: M_BM_RopeFibre: 2.84x the density its 0.125 m tile implies
* ORRA-1574_ArchFan_Awning: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-1579_PierCase_Cabinet: pivot: origin is 0.162 m outside the bounds
* ORRA-1579_PierCase_Glass: pivot: origin is 0.753 m outside the bounds
* ORRA-1580_BellLamp_Lantern: texel_density: M_BM_RopeFibre: 4.31x the density its 0.125 m tile implies
* ORRA-1580_BellLamp_CopperBell: pivot: origin is 0.088 m outside the bounds
* ORRA-1580_BellLamp_CopperBell: texel_density: M_BM_RopeFibre: 4.31x the density its 0.125 m tile implies
* ORRA-2061_SailQuay_Front: uv_area: 306 of 23206 triangles (1.32%) have no UV area
* ORRA-2061_SailQuay_Glass: pivot: origin is 1.927 m outside the bounds
* ORRA-2061_SailQuay_StormBoard: texel_density: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies
* ORRA-2062_StoreQuay_Front: texel_density: M_BM_FoodSkins: 2.15x the density its 1.0 m tile implies
* ORRA-2062_StoreQuay_Glass: pivot: origin is 2.123 m outside the bounds
* ORRA-2063_BreadStorm_Frame: pivot: origin is 0.260 m outside the bounds
* ORRA-2063_BreadStorm_Glass: pivot: origin is 1.057 m outside the bounds
* ORRA-2064_HerbQuay_Glass: pivot: origin is 1.220 m outside the bounds
* ORRA-2065_TailorQuay_Glass: pivot: origin is 0.750 m outside the bounds
* ORRA-2066_FishQuay_Front: texel_density: M_BM_FishSkins: 3.06x the density its 1.0 m tile implies
* ORRA-2066_FishQuay_Catch: texel_density: M_BM_FishSkins: 2.8x the density its 1.0 m tile implies
* ORRA-2067_TeaQuay_Glass: pivot: origin is 0.980 m outside the bounds
* ORRA-2068_PotteryQuay_Front: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-2068_PotteryQuay_Glass: pivot: origin is 2.083 m outside the bounds
* ORRA-2068_PotteryQuay_DoorLeaf: pivot: origin is 0.010 m outside the bounds
* ORRA-2069_RepairDeckhouse_Glass: pivot: origin is 1.270 m outside the bounds
* ORRA-2070_JoinerQuay_Front: uv_area: 216 of 14668 triangles (1.47%) have no UV area
* ORRA-2070_JoinerQuay_GateLeft: pivot: origin is 0.015 m outside the bounds
* ORRA-2070_JoinerQuay_GateRight: pivot: origin is 0.015 m outside the bounds
* ORRA-2071_CoopQuay_Counter: texel_density: M_BM_FoodSkins: 2.68x the density its 1.0 m tile implies
* ORRA-2071_CoopQuay_StormLid: texel_density: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies
* ORRA-2072_HalfBoat_Booth: texel_density: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies
* ORRA-2073_SlideShade_Frame: texel_density: M_BM_RopeFibre: 3x the density its 0.125 m tile implies
* ORRA-2073_SlideShade_ClothOut: pivot: origin is 0.124 m outside the bounds
* ORRA-2073_SlideShade_ClothOut: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-2073_SlideShade_ClothIn: pivot: origin is 0.101 m outside the bounds
* ORRA-2073_SlideShade_ClothIn: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-2075_SparSign_Bracket: texel_density: M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies
* ORRA-2079_SeaCase_Glass: pivot: origin is 0.076 m outside the bounds
* ORRA-2079_SeaCase_Goods: pivot: origin is 0.069 m outside the bounds
* ORRA-2079_SeaCase_Goods: texel_density: M_BM_RopeFibre: 2.06x the density its 0.125 m tile implies
* ORRA-2080_SignalBall_Iron: texel_density: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies
* ORRA-2561_SailMended_Glass: pivot: origin is 1.491 m outside the bounds
* ORRA-2562_StoreMended_Front: texel_density: M_BM_FoodSkins: 2.01x the density its 1.0 m tile implies
* ORRA-2562_StoreMended_Glass: pivot: origin is 1.301 m outside the bounds
* ORRA-2562_StoreMended_DoorLeaf: pivot: origin is 0.010 m outside the bounds
* ORRA-2563_BreadMended_Frame: texel_density: M_BM_RopeFibre: 3.64x the density its 0.125 m tile implies
* ORRA-2563_BreadMended_Glass: pivot: origin is 1.003 m outside the bounds
* ORRA-2564_HerbMended_Glass: pivot: origin is 0.791 m outside the bounds
* ORRA-2565_TailorMended_Glass: pivot: origin is 0.646 m outside the bounds
* ORRA-2566_FishMended_Front: texel_density: M_BM_RopeFibre: 3.51x the density its 0.125 m tile implies; M_BM_FishSkins: 3.1x the density its 1.0 m tile implies
* ORRA-2566_FishMended_Gate: pivot: origin is 0.050 m outside the bounds
* ORRA-2566_FishMended_Catch: texel_density: M_BM_FishSkins: 2.96x the density its 1.0 m tile implies
* ORRA-2567_TeaMended_Glass: pivot: origin is 0.951 m outside the bounds
* ORRA-2567_TeaMended_DoorBench: pivot: origin is 0.041 m outside the bounds
* ORRA-2568_PotteryMended_Glass: pivot: origin is 1.071 m outside the bounds
* ORRA-2568_PotteryMended_DoorLeaf: pivot: origin is 0.010 m outside the bounds
* ORRA-2569_RepairWagon_Body: texel_density: M_BM_RopeFibre: 2.78x the density its 0.125 m tile implies
* ORRA-2569_RepairWagon_Glass: pivot: origin is 1.265 m outside the bounds
* ORRA-2571_CoopMended_CrateShelf: texel_density: M_BM_FoodSkins: 2.04x the density its 1.0 m tile implies
* ORRA-2572_PatchBooth: texel_density: M_BM_RopeFibre: 3.13x the density its 0.125 m tile implies
* ORRA-2572_PatchBooth_Goods: texel_density: M_BM_FoodSkins: 2.33x the density its 1.0 m tile implies
* ORRA-2573_FoldHood_ClothOut: pivot: origin is 0.032 m outside the bounds
* ORRA-2573_FoldHood_ClothOut: texel_density: M_BM_RopeFibre: 3.76x the density its 0.125 m tile implies
* ORRA-2573_FoldHood_ClothIn: pivot: origin is 0.029 m outside the bounds
* ORRA-2573_FoldHood_ClothIn: texel_density: M_BM_RopeFibre: 3.6x the density its 0.125 m tile implies
* ORRA-2574_MendedStripes_Awning: texel_density: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies
* ORRA-2579_RackCase_Glass: pivot: origin is 0.646 m outside the bounds
* ORRA-2579_RackCase_Goods: pivot: origin is 0.600 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Tests of the finished FBX files

`python fit_test.py` loads the finished files, sets every front together with its parts and with its piers or pilasters, and moves the parts; it needs `bpy` and `tools/` beside this folder. Report: `validation/fit_report.json`.
`python Batch_049/loose_parts.py` (run from the folder above) lists parts that touch nothing.

* **Moving parts:** 44 movements over the ranges in the table, in 16 to 24 steps each. Contacts are left only at hinges and rails: the eyes of the flaps 2062, 2069 and 2569 turn on their pins, the rollers of 2066 touch the rail and the closed panes of 1563 their end posts.
* **Piers and pilasters:** `ArcadePier_Respond` on both ends of the eight V4 fronts, `QuayPier_Battered` beside the eight V5 fronts, both `MendedPilaster` pieces on both ends of the eight V6 fronts (32 cases): no projecting part is cut.
* **Hanging parts, goods, cloths:** 25 pairs; all touch what holds them, apart from the loose pieces 1562_GoodsWall (stands 1.08 m behind the front) and 2567_DoorBench (stands 1 cm in front of the wall).
* **Way in:** a body of 0.36 m radius and 1.92 m height reaches the inside of 21 of the 24 fronts with the doors open, tested against the hulls and against the visible surface. Exceptions: 1562 (passage 0.80 m wide; the 10 cm grid of the test does not find the way, the measured free radius is 0.376 m), 1570 (0.64 m is too narrow for this body) and 2066 (only with the storm doors lifted off). That test puts a floor behind each front. In `validation/walk_report.json` the four arcade slices and three fronts are tested alone; for the three fronts the only floor is the sill in the doorway, so there an area of 0.03 m² was accepted instead of the usual 0.6 m².
* **Light:** straight rays through every closed front, 10 x 12 mm apart. What is left are gaps of 8 to 12 mm under the doors and single points at the corners of mouldings. Open on purpose: 1562, 1566, 1568 (window), 1570 (one panel
  is shown open), 2062 (windows), 2066, 2070, 2562 (box under the left window), 2566 and 2570.
* **Faces turned the wrong way:** none in 177 files (`validation/orientation_report.json`).
* **Validator:** 177 files, no failure; 85 files carry a notice (pivot outside the body, on purpose (50), texture finer or coarser than the nominal tile on a small part (40), seam x (2), uv area (2))

## Known weak points

* Nothing here has been seen in Unreal.
* There are no rooms behind the fronts. Put a floor at z = 0 and walls behind them before the player can enter. With see-through glass and no room you look into nothing.
* No mesh is above the triangle budget.
* The arcade slices have a ceiling but no upper floor. Without an upper wall at y = -2.40 m the back of the beams and a flat stone head show from above.
* 1570: with both panels turned the free way is only 0.64 m on either side. Use the left panel for people and both for goods.
* 1574: the scallops of the fan hang down to 1.57 m. Only for bays with a counter or a bench below.
* 2066: the storm doors have no parking place on the bay itself. They pass the end of the bay, where the pier `QuayPier_Battered` would stop them. Beside a pier they can only be lifted off the rail.
* 2070: the outer leaves need 1.60 m of free pavement when the gate is open.
* 2570: the raking shore takes 1.2 m of the pavement.
* Goods are always the same: jars, bread, fish, cloth. Leave out or mix the companion meshes on long streets. The ware in 2068 and the goods in the windows of 1564, 2064, 2065 and 2564 belong to the front and cannot be removed.
* Cloths are stiff. There is no wind.
* Two numbers (52, 9) have a blank version; for 48 there is a blank pair of tiles.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1566_FishArcade_Front`: the brick arch is closed at the back; seen from inside the passage it was open. Origin, size, connection points, collision and material names are unchanged.
