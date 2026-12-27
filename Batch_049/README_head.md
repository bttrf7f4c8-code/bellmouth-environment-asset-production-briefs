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
