# Batch_035 - Homes, textiles and interiors: compact and larger versions

Catalog rows **ORRA-0801 to ORRA-0820** (variant V2, compact room layout) and **ORRA-1301 to ORRA-1320** (variant V3, larger family room): 40 assets and six companion pieces (bedding for four beds,
one wardrobe door, one rolling ladder). They are the small and the large sister of the home set `ORRA-0301` to `0320` (Batch_012).

None is a scaled copy. The compact pieces save floor: they stand in a corner, fold, hang on the wall, or hold two uses in one footprint. The larger ones serve several people: two berths, five rolled
mats, three wardrobe bays, nine drawers, a bench for two, a library with a ladder. Colours follow the project owner's kitchen picture (sage green joinery, warm oiled wood, brass) with slate blue, red clay
and ochre in the cloths.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the floor:** z = 0 is the floor. Pieces for a wall have their back at y = 0 and open to -Y (Unreal: +Y).
* **Free-standing furniture** has the pivot in the middle of the footprint; the distance to the wall is half the depth in the asset table.
* **Corner wardrobe `0806`:** the pivot is the corner of the room itself.
* **Hanging pieces:** heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0812` hanging shelf | 1.25 to 1.35 m |
| `0814` half curtain | height of the brass rod |
| `0817` wall vase | 1.35 m |
| `0818` group of four pictures | 1.5 m |
| `0819` hook board | 1.65 m |
| `0820` laundry sack | 0.95 m |
| `1318` harbour panorama | 1.55 m |

## Pieces that go together
* **Beds and bedding:** each bed has a point `bedding` in the manifest (`snap.connections`). The bunk bed has `lower bedding` and `upper bedding`; the same mesh is placed twice.
* **Wardrobe `1306`:** the right door is its own mesh. Hinge: point `right door hinge`; yaw 0 is shut, it opens towards the room (about 110 degrees).
* **Library `1312`:** the ladder stands under the brass rail, 0.055 m in front of the cupboards. Slide it along X between the two `ladder rail` points.
* **Seat pad `0811`** lies on the three-legged chair `0810` (seat at 0.445 m).
* **Settle cushions `1311`** need a bench with a back, for example the settles of the earlier sets; the pivot is the back edge of the seat.
* **Pictures and rugs with one whole picture** (`0816`, `0818`, `1313`, `1316`, `1318`) use 0 to 1 texture space. Do not tile these materials.

## Room sizes
* The loft bed `0802` needs a room at least 2.95 m high. The free height under its frame is 1.86 m: **a standing player of 1.92 m does not fit under the side frame.**
* The curtained bed `1302` is 2.27 m high, the library `1312` 2.42 m, the curtains `1314` 2.55 m.

## Sizes
| Row | Compact (V2) | Larger (V3) |
|---|---|---|
| 01 Single bed | captain's bed with three drawers, 2.0 x 0.9 m | bunk bed with ladder, 1.86 m high |
| 02 Double bed | loft bed on posts with ladder, 2.12 x 1.52 m | curtained bed for parents and child, 2.16 x 1.86 m |
| 03 Sleeping mat | standing roll with carrying strap, 0.62 m | stand with five rolled mats, 0.98 m |
| 04 Blanket | leaning ladder with two throws, 0.50 m | crate with eight blankets, 1.04 m |
| 05 Pillow | tied neck roll, 0.60 m | three floor cushions, 0.80 m |
| 06 Wardrobe | corner wardrobe with louvred door, 0.80 m a side | three bays, 2.06 m |
| 07 Chest | six drawers, 0.52 m wide, 1.35 m high | nine drawers, 1.57 m |
| 08 Side table | half-round folding table on the wall, 0.80 m | long table with shelf, 1.72 m |
| 09 Woven stool | folding stool with leather straps | rush bench for two, 1.00 m |
| 10 Chair | three legs and five spindles | rocking chair with ladder back |
| 11 Cushion | round tie-on pad, 40 cm | seat and back cushions for 1.5 m |
| 12 Bookshelf | hanging shelf, two boards | library wall with ladder, 2.52 m |
| 13 Screen | two leaves of reeds, 1.20 m | five painted leaves, 2.4 m |
| 14 Curtain | half curtain on a brass rod, 1.04 m | wide curtains with pelmet, 2.70 m |
| 15 Door cloth | bead strips for 0.80 m | pair of tied curtains for 1.6 to 1.8 m |
| 16 Rug | round braided rug, 1.10 m | shell rug, 3.35 x 2.30 m |
| 17 Vase | wall vase with teasels, 25 cm | floor jar with branches, 1.7 m |
| 18 Picture | four small frames | harbour panorama in three panels, 2.7 m |
| 19 Coat hooks | board with three hooks, hat and bag | hall stand with bench, 1.34 m |
| 20 Hamper | striped sack on a wall ring | trolley with three sacks, 1.18 m |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0801_CaptainBed_ThreeDrawers | primary | 2 x 1.04 x 1.03 | one-off | 16,098 | 4 | centre at floor level; the head end is on -X, the wall side on +Y (Unreal: -Y) |
| ORRA-0801_CaptainBed_Bedding | companion | 1.84 x 0.85 x 0.27 | one-off | 14,848 | 1 | centre of the underside; the pillow is on -X |
| ORRA-0802_LoftBed_Ladder | primary | 2.13 x 2.06 x 2.49 | one-off | 14,948 | 10 | centre at floor level; the ladder is on -Y (Unreal: +Y), the wall side on +Y |
| ORRA-0802_LoftBed_Bedding | companion | 1.94 x 1.39 x 0.3 | one-off | 22,476 | 1 | centre of the underside; the pillows are on -X |
| ORRA-0803_UprightMat_ShoulderStrap | primary | 0.31 x 0.34 x 0.64 | one-off | 8,296 | 1 | centre of the lower end; it stands upright |
| ORRA-0804_BlanketLadder_TwoThrows | primary | 0.49 x 0.39 x 1.54 | one-off | 7,468 | 1 | wall plane at floor level, middle of the ladder; it leans against the wall |
| ORRA-0805_NeckRoll_TiedEnds | primary | 0.62 x 0.18 x 0.17 | one-off | 8,524 | 1 | centre of the resting line; the roll lies along X |
| ORRA-0806_CornerWardrobe_LouvredDoor | primary | 0.86 x 0.86 x 1.96 | one-off | 6,960 | 1 | in the corner of the room at floor level: one wall along +X, the other along -Y (Unreal: +Y) |
| ORRA-0807_TallChest_SixDrawers | primary | 0.52 x 0.54 x 1.35 | one-off | 12,944 | 1 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-0808_WallTable_FoldingLeaf | primary | 0.8 x 0.41 x 0.5 | one-off | 2,652 | 2 | wall plane at floor level, middle of the table |
| ORRA-0809_FoldingStool_LeatherStraps | primary | 0.4 x 0.37 x 0.44 | one-off | 7,428 | 1 | centre between the feet at floor level |
| ORRA-0810_SpindleChair_ThreeLegs | primary | 0.44 x 0.53 x 0.89 | one-off | 2,912 | 2 | centre of the seat at floor level; it faces -Y (Unreal: +Y) |
| ORRA-0811_RoundSeatPad_TieOn | primary | 0.41 x 0.5 x 0.05 | one-off | 6,388 | 1 | centre of the underside; the ties are on +Y (Unreal: -Y) |
| ORRA-0812_HangingShelf_CurvedSides | primary | 0.68 x 0.2 x 0.62 | one-off | 6,052 | 1 | wall plane, lower edge in the middle; hang it with the lower edge at about 1.25 m |
| ORRA-0813_ReedScreen_TwoLeaves | primary | 1.19 x 0.35 x 1.56 | one-off | 25,352 | 2 | floor under the middle hinge line, 0.16 m in front of the hinge |
| ORRA-0814_HalfCurtain_BrassRod | primary | 1.1 x 0.08 x 0.66 | one-off | 22,352 | 0 | wall or window frame plane, at the height of the brass rod; the cloth hangs 0.62 m below it |
| ORRA-0815_BeadStrips_NarrowDoor | primary | 0.94 x 0.06 x 1.93 | one-off | 83,704 | 0 | wall plane at floor level, middle of the doorway (the pole is at z = 2.06) |
| ORRA-0816_RoundRug_BraidedCoil | primary | 1.11 x 1.1 x 0.02 | one-off | 6,828 | 0 | centre on the floor |
| ORRA-0817_WallVase_DriedTeasels | primary | 0.32 x 0.16 x 0.62 | one-off | 8,012 | 0 | wall plane at the foot of the vase; hang it with the foot at about 1.35 m |
| ORRA-0818_SmallPictures_GroupOfFour | primary | 0.62 x 0.03 x 0.69 | one-off | 2,412 | 0 | wall plane in the middle of the group, which faces -Y (Unreal: +Y); hang it at 1.5 m |
| ORRA-0819_HookBoard_HatAndBag | primary | 0.68 x 0.16 x 0.81 | one-off | 7,098 | 0 | wall plane at the middle of the board, which faces -Y (Unreal: +Y); hang it at 1.65 m |
| ORRA-0820_WallSack_IronHoop | primary | 0.42 x 0.43 x 0.71 | one-off | 20,640 | 0 | wall plane at the height of the iron ring; hang it at about 0.95 m |
| ORRA-1301_BunkBed_TwoBerths | primary | 2.02 x 0.96 x 1.86 | one-off | 16,426 | 6 | centre at floor level; the ladder is on -Y (Unreal: +Y), the wall side on +Y |
| ORRA-1301_BunkBed_Bedding | companion | 1.85 x 0.84 x 0.25 | one-off | 14,272 | 1 | centre of the underside; the pillow is on -X |
| ORRA-1302_FamilyBed_CurtainPosts | primary | 2.21 x 1.93 x 2.27 | one-off | 48,974 | 8 | centre at floor level; the head end is on -X |
| ORRA-1302_FamilyBed_Bedding | companion | 1.96 x 1.71 x 0.4 | one-off | 34,736 | 1 | centre of the underside; the pillows are on -X |
| ORRA-1303_MatRack_FiveRolls | primary | 1 x 0.45 x 1.48 | one-off | 32,484 | 2 | centre at floor level; the rolls lie on both sides |
| ORRA-1304_BlanketCrate_TwoStacks | primary | 1.07 x 0.58 x 0.49 | one-off | 28,324 | 1 | centre of the crate at floor level |
| ORRA-1305_FloorCushions_PileOfThree | primary | 0.87 x 0.84 x 0.46 | one-off | 16,464 | 1 | centre of the pile at floor level |
| ORRA-1306_FamilyWardrobe_ThreeBays | primary | 2.16 x 0.78 x 2.22 | one-off | 76,688 | 6 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-1306_FamilyWardrobe_Door | companion | 0.65 x 0.1 x 1.83 | one-off | 2,318 | 1 | hinge line at the lower edge; the leaf runs to -X and opens towards -Y (Unreal: turn yaw 0 to -110) |
| ORRA-1307_LowChest_NineDrawers | primary | 1.57 x 0.64 x 0.82 | one-off | 22,268 | 1 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-1308_LongSideTable_LowerShelf | primary | 1.72 x 0.47 x 0.8 | one-off | 58,624 | 2 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-1309_RushBench_TwoSeats | primary | 1.01 x 0.41 x 0.46 | one-off | 28,552 | 1 | centre between the feet at floor level |
| ORRA-1310_RockingChair_LadderBack | primary | 0.64 x 0.97 x 1.17 | one-off | 26,920 | 3 | floor contact line of the rockers, in the middle; it faces -Y (Unreal: +Y). For rocking, roll the chair about this line by 8 degrees each way |
| ORRA-1311_SettleCushions_SeatAndBack | primary | 1.52 x 0.53 x 0.63 | one-off | 22,716 | 2 | on the seat of the bench, in the middle of the back edge; the back cushion leans on the backrest |
| ORRA-1312_LibraryWall_ThreeBays | primary | 2.62 x 0.44 x 2.42 | one-off | 40,152 | 2 | wall plane at floor level, middle of the unit; it opens to -Y (Unreal: +Y) |
| ORRA-1312_LibraryWall_RollingLadder | companion | 0.49 x 0.59 x 2.24 | one-off | 4,356 | 1 | floor level under the ladder rail, middle of the ladder; slide it along X between the two rail points |
| ORRA-1313_FiveLeafScreen_PaintedMarsh | primary | 2.4 x 0.28 x 1.78 | one-off | 9,442 | 5 | floor level in the middle; the painting faces -Y (Unreal: +Y) |
| ORRA-1314_WideCurtain_Pelmet | primary | 2.77 x 0.22 x 2.53 | one-off | 43,552 | 0 | wall plane at floor level, middle of the window |
| ORRA-1315_DoublePortiere_TiedBack | primary | 2.22 x 0.17 x 2.29 | one-off | 36,084 | 0 | wall plane at floor level, middle of the opening |
| ORRA-1316_HallRug_ShellPattern | primary | 3.37 x 2.31 x 0.03 | one-off | 22,908 | 0 | centre on the floor; the short ends have fringes (X axis) |
| ORRA-1317_FloorJar_Branches | primary | 0.78 x 0.71 x 1.65 | one-off | 7,523 | 1 | centre of the foot at floor level |
| ORRA-1318_Triptych_HarbourPanorama | primary | 2.73 x 0.04 x 0.97 | one-off | 3,576 | 0 | wall plane in the middle of the centre panel; hang it at 1.55 m |
| ORRA-1319_HallStand_BenchAndHooks | primary | 1.41 x 0.44 x 2.19 | one-off | 51,324 | 5 | wall plane at floor level, middle of the stand; it faces -Y (Unreal: +Y) |
| ORRA-1320_HamperTrolley_ThreeSacks | primary | 1.2 x 0.54 x 0.92 | one-off | 63,180 | 1 | centre between the wheels at floor level; the handle is on +X |

### Notes per asset

* **ORRA-0801_CaptainBed_ThreeDrawers**: Bed for a small room, 2.00 x 0.90 m, with three drawers under it (the middle one stands open with linen in it) and a narrow shelf along the wall. The bedding is a separate mesh.
* **ORRA-0801_CaptainBed_Bedding**: Mattress, patchwork quilt with a turned linen edge and one pillow, 1.84 x 0.77 m, for the captain's bed.
* **ORRA-0802_LoftBed_Ladder**: Bed for two on posts, 2.12 x 1.52 m, with a free height of 1.86 m under the frame, a ladder of seven treads, rails and a row of clothes pegs. Standing room below for the player (1.92 m) is NOT given under the side frame, only between the slats' underside at 2.02 m; crouch to get in. The room must be at least 2.95 m high.
* **ORRA-0802_LoftBed_Bedding**: Mattress for two, check blanket with a turned linen edge, two pillows, 1.94 x 1.32 m, for the loft bed.
* **ORRA-0803_UprightMat_ShoulderStrap**: Sleeping mat rolled tight and stood on end, in a sage linen sleeve with a leather carrying strap; 62 cm high, 19 cm thick. Rolled out it would be 62 cm wide.
* **ORRA-0804_BlanketLadder_TwoThrows**: Slim leaning ladder, 0.50 m wide and 1.55 m high, with a check throw and a lozenge blanket hung over two rungs. Takes 0.4 m of floor where a chest would take a metre.
* **ORRA-0805_NeckRoll_TiedEnds**: Neck roll filled with husks: sage linen gathered and tied at both ends, three stitched cords, 60 cm long, 17 cm thick.
* **ORRA-0806_CornerWardrobe_LouvredDoor**: Wardrobe for a room corner: 0.80 m along each wall, one louvred door across the corner, 1.96 m high, sage green. The door is part of the mesh.
* **ORRA-0807_TallChest_SixDrawers**: Tall narrow chest of six drawers that get lower towards the top, 0.52 x 0.42 m, 1.35 m high, slate blue with brass pulls. The fourth drawer stands open with a folded blanket.
* **ORRA-0808_WallTable_FoldingLeaf**: Half-round table that folds down on two brass hinges, 0.80 m wide, 0.41 m deep, top at 0.74 m. The curved bracket is drawn turned out; there is no folded pose.
* **ORRA-0809_FoldingStool_LeatherStraps**: Folding stool with crossed ash legs on brass pins and a seat woven from leather straps, 39 x 36 cm, 45 cm high. Drawn open; there is no folded pose.
* **ORRA-0810_SpindleChair_ThreeLegs**: Small three-legged chair with a thick shaped seat and five spindles under a curved crest, 44 cm wide, seat at 44.5 cm. Three legs stand firm on an uneven floor.
* **ORRA-0811_RoundSeatPad_TieOn**: Round tie-on seat pad with eight stitched segments, a leather button and a corded edge, 40 cm across, 5 cm thick. Fits the three-legged chair 0810 and the stool ORRA-0309.
* **ORRA-0812_HangingShelf_CurvedSides**: Hanging shelf of two boards between curved sides, 0.68 x 0.20 m, 0.60 m high, with about thirty single books, a glazed jar and a brass candlestick. Thin brass rails keep the books in place.
* **ORRA-0813_ReedScreen_TwoLeaves**: Two-leaf screen of reeds bound with thread on light round frames, 1.20 m wide as it stands, 1.55 m high. Light shows between the reeds. The leaves are one mesh in this position.
* **ORRA-0814_HalfCurtain_BrassRod**: Short linen curtain for the lower half of a window: brass rod 1.04 m long, two cloths with a gathered head and three red threads above the hem. The cloth does not move; no collision.
* **ORRA-0815_BeadStrips_NarrowDoor**: Door strips for a narrow opening of 0.80 m: 27 threads with reed pieces and beads of wood, glazed clay and terracotta; the lower edge rises to an arch in the middle. Modelled at rest, no movement, no collision.
* **ORRA-0816_RoundRug_BraidedCoil**: Round rug of one long plait of cloth strips wound into a disc, 1.10 m across, 1.3 cm thick, 17 turns. One texture shows the whole rug; do not tile it. No collision.
* **ORRA-0817_WallVase_DriedTeasels**: Half-round glazed vase that hangs on one nail, 14 cm wide, 25 cm high, 7 cm deep, with dried teasels and seed coins. No collision.
* **ORRA-0818_SmallPictures_GroupOfFour**: Group of four small pictures for a narrow wall, 0.63 x 0.62 m: a red-sailed boat, a fern, evening hills and a jug, in wood, brass and painted frames on nails and cords. All painted for this set.
* **ORRA-0819_HookBoard_HatAndBag**: Short board with three forged double hooks, 0.52 m wide, with a straw hat and a linen bag. No collision.
* **ORRA-0820_WallSack_IronHoop**: Laundry sack of striped cloth folded over an iron ring on two wall arms, 0.40 m deep, 0.66 m long, full of washing with a towel over the edge. Leaves the floor free. No collision.
* **ORRA-1301_BunkBed_TwoBerths**: Bunk bed for two, 2.00 x 0.96 m, 1.86 m high: slatted green ends, guard rail, fixed ladder, a small shelf by the lower berth. The bedding is one separate mesh that is placed twice.
* **ORRA-1301_BunkBed_Bedding**: Mattress, lozenge blanket with a linen edge and one slate pillow, 1.85 x 0.77 m; used for both berths of the bunk bed.
* **ORRA-1302_FamilyBed_CurtainPosts**: Wide bed for parents and a small child, 2.16 x 1.86 m, with four turned posts 2.27 m high, a scalloped cloth border and sage curtains tied to the head posts. The curtains are part of the mesh and do not move. The bedding is a separate mesh.
* **ORRA-1302_FamilyBed_Bedding**: Mattress, wide patchwork quilt, two large pillows, a small ochre one and a folded check blanket at the foot, 1.95 x 1.63 m, for the family bed.
* **ORRA-1303_MatRack_FiveRolls**: Stand with five rolled sleeping mats on curved pegs, three on one side and two on the other, 0.98 m wide and 1.48 m high. The mats have cloth edges in five colours so that everyone finds their own.
* **ORRA-1304_BlanketCrate_TwoStacks**: Slatted crate with rope handles and eight folded blankets in two stacks, an ochre one hanging over the front, 1.04 x 0.59 m, 0.51 m high.
* **ORRA-1305_FloorCushions_PileOfThree**: Three big floor cushions with corded seams and leather handles, piled up out of the way, 0.80 x 0.80 m, 0.45 m high. Slate, check and ochre.
* **ORRA-1306_FamilyWardrobe_ThreeBays**: Wardrobe for a whole family, 2.06 x 0.58 m, 2.2 m high: a shut left bay, a middle bay with three drawers and shelves of folded linen, a right bay with clothes on a brass rail, boots and a hat. The right door is a separate mesh.
* **ORRA-1306_FamilyWardrobe_Door**: Right door of the family wardrobe, 0.64 x 1.83 m, with a scarf on a cord inside. Hinge on the point 'right door hinge'.
* **ORRA-1307_LowChest_NineDrawers**: Low chest with nine drawers in three rows that get lower towards the top, 1.57 x 0.50 m, 0.82 m high, sage green with an oiled top and brass pulls. One drawer stands open, one is not quite shut.
* **ORRA-1308_LongSideTable_LowerShelf**: Long narrow table for a hall or behind a sofa, 1.72 x 0.38 m, 0.80 m high: three drawers, eight turned legs and a shelf with two baskets and three books.
* **ORRA-1309_RushBench_TwoSeats**: Bench for two on six turned legs with two rush seats, 1.00 x 0.40 m, 0.45 m high. Each strand of rush runs over the rail and ends at the diagonal seam, as in a real seat.
* **ORRA-1310_RockingChair_LadderBack**: Rocking chair with a ladder back, bent arms and a rush seat, 0.62 m wide, 1.17 m high, with a check cushion. One mesh.
* **ORRA-1311_SettleCushions_SeatAndBack**: Cushion set for a bench or settle of 1.5 m: a buttoned seat cushion, a back cushion and two loose ones, striped cloth with slate cord. Needs a backrest behind it (leaning 9 degrees).
* **ORRA-1312_LibraryWall_ThreeBays**: Built-in library, 2.52 m wide, 0.36 m deep, 2.42 m high: six cupboard doors below, three bays with five shelves of single modelled books above, a brass rail for the rolling ladder, which is a separate mesh. The doors do not open.
* **ORRA-1312_LibraryWall_RollingLadder**: Rolling ladder of seven treads for the library wall, 0.44 m wide, with leather-tyred wheels and brass hooks over the rail. Set its pivot under the rail: 0.055 m in front of the cupboards.
* **ORRA-1313_FiveLeafScreen_PaintedMarsh**: Folding screen with five leaves, 2.4 m wide as it stands, 1.77 m high, with one painting across all leaves: a coastal marsh with reeds, grey waders and a low sun over the water. Plain linen behind. Original painting made for this set; the leaves are one mesh in this position.
* **ORRA-1314_WideCurtain_Pelmet**: Curtains for a wide window or a glazed garden door: a painted wooden pelmet 2.70 m wide with a scalloped lower edge, two heavy slate-blue cloths on brass rings, 2.55 m high. Leaves an opening of 1.44 m. The cloth does not move; no collision.
* **ORRA-1315_DoublePortiere_TiedBack**: Pair of ochre door curtains for an opening of 1.6 to 1.8 m, on wooden rings and a pole at 2.26 m, held back with cords and tassels on brass hooks. A person can walk through the middle: 0.80 m free width at the hem, 1.3 m at the cords. No movement, no collision.
* **ORRA-1316_HallRug_ShellPattern**: Large rug for a hall or a family room, 3.35 x 2.30 m with the fringes: rows of tide shells on slate, a border of sails. One texture shows the whole rug; do not tile it. One corner is lifted 2 cm. No collision.
* **ORRA-1317_FloorJar_Branches**: Large glazed floor jar with three handles, 0.44 m across and 0.60 m high, with seven dry branches that still hold a few brown leaves, 1.8 m in all. Collision only for the jar.
* **ORRA-1318_Triptych_HarbourPanorama**: One painted view of a bay across three framed panels, 2.72 x 1.0 m in all: a town on a headland, a bridge, boats with red sails and a low sun. Painted for this set. No collision.
* **ORRA-1319_HallStand_BenchAndHooks**: Hall stand for a family: a bench 1.34 m wide with a slatted shelf for boots, a panelled back with six brass double hooks and a hat shelf, 2.0 m high, slate blue. Two cloaks, a hat, two pairs of boots, a basket and a cushion are part of the mesh.
* **ORRA-1320_HamperTrolley_ThreeSacks**: Laundry trolley on four castors with three hanging sacks for sorting, 1.18 x 0.54 m, 0.91 m high, handle at one end, a leather tag on each sack.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaintedPanorama | 1.4 | 2048 px |  |
| M_BM_PaintedScreen | 1.8 | 2048 px |  |
| M_BM_PaintedSmall | 0.6 | 1024 px |  |
| M_BM_QuiltPatch | 0.9 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RugBraided | 1.1 | 1024 px |  |
| M_BM_RugShells | 2.7 | 2048 px |  |
| M_BM_RushCord | 0.25 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_StrawPacked_Reed | 0.5 | 1024 px | 0.86 x 0.8 x 0.62, everywhere |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |
| M_BM_WoolCheck | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 28 passed clean, 18 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0801_CaptainBed_Bedding: uv_area: 288 of 14848 triangles (1.94%) have no UV area
* ORRA-0802_LoftBed_Bedding: uv_area: 352 of 22476 triangles (1.57%) have no UV area
* ORRA-0804_BlanketLadder_TwoThrows: pivot: origin is 0.014 m outside the bounds
* ORRA-0808_WallTable_FoldingLeaf: pivot: origin is 0.244 m outside the bounds
* ORRA-0811_RoundSeatPad_TieOn: uv_area: 128 of 6372 triangles (2.01%) have no UV area
* ORRA-0811_RoundSeatPad_TieOn: degenerate_triangles: 16 of 6388 triangles have (near) zero area
* ORRA-0812_HangingShelf_CurvedSides: degenerate_triangles: 4 of 6052 triangles have (near) zero area
* ORRA-0815_BeadStrips_NarrowDoor: pivot: origin is 0.160 m outside the bounds
* ORRA-0815_BeadStrips_NarrowDoor: uv_area: 2820 of 83704 triangles (3.37%) have no UV area
* ORRA-0816_RoundRug_BraidedCoil: uv_area: 192 of 6828 triangles (2.81%) have no UV area
* ORRA-0818_SmallPictures_GroupOfFour: uv_area: 104 of 2412 triangles (4.31%) have no UV area
* ORRA-1301_BunkBed_Bedding: uv_area: 272 of 14272 triangles (1.91%) have no UV area
* ORRA-1302_FamilyBed_CurtainPosts: texel_density: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies
* ORRA-1302_FamilyBed_Bedding: uv_area: 440 of 34736 triangles (1.27%) have no UV area
* ORRA-1304_BlanketCrate_TwoStacks: texel_density: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies
* ORRA-1306_FamilyWardrobe_Door: texel_density: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies
* ORRA-1315_DoublePortiere_TiedBack: texel_density: M_BM_RopeFibre: 2.23x the density its 0.125 m tile implies
* ORRA-1316_HallRug_ShellPattern: uv_area: 448 of 22908 triangles (1.96%) have no UV area
* ORRA-1318_Triptych_HarbourPanorama: uv_area: 24 of 3576 triangles (0.67%) have no UV area
* ORRA-1320_HamperTrolley_ThreeSacks: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Cloth:** `M_BM_LinenOat`, `_Sage`, `_Slate` and `_Ochre` are one set of maps with a tint each; the tint is already in the exported textures, so four plain instances work. A cloth shading model is
  optional; the maps are made for the default one.
* **Leaves** (`1317`) use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). Set the wind strength to zero indoors.
* **Reed screen `0813`:** the gaps between the reeds are real gaps, not a mask.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures furnish six rooms with the
finished meshes; walls, floors, the window and the plain bench under the settle cushions are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the room pictures.

## Tests
* **Re-import:** all 46 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **Paintings and rugs** show only landscape, boats, birds, plants, a jug, shells and sails. They were drawn for this set and tell no story. If a picture should show a particular place of Bellmouth, send a
  sketch or a name; only the texture changes.
* **The wave mark** on beds, chests and sacks is plain ornament and stands for nobody.

## Known weak points
* Nothing here has been seen in Unreal.
* **Drawers and most doors do not move.** Open drawers are modelled open. Only the right door of `1306` is separate.
* **Cloth does not move**, and folding pieces (`0808`, `0809`) have no folded pose.
* **Contents are part of the mesh:** books, folded linen, boots, cloaks and hats cannot be taken away one by one.
* **Curtains, strips, rugs and small wall pieces have no collision** on purpose.
* **Heavy pieces:** the bead strips `0815`, the wardrobe `1306`, the library `1312` and the rush seats have many small parts (see the asset table). Use Nanite, or a reduced LOD for distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0801_CaptainBed_ThreeDrawers`, `0807_TallChest_SixDrawers`, `1306_FamilyWardrobe_ThreeBays`, `1307_LowChest_NineDrawers` and `1308_LongSideTable_LowerShelf`: on the drawer bottoms, the grain of the wood now runs along the board, before it ran across it. In `1308` the folded cloths are smaller and no longer stick out through the side of the basket. Origin, size, connection points, collision and material names are unchanged.
* `1306_FamilyWardrobe_ThreeBays`: the sides now reach the closed door; before, there was a gap of 5 mm. Origin, size, connection points, collision and material names are unchanged.
