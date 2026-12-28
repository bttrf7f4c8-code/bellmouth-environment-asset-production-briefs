# Batch_043 - Wayfinding and civic identity: footpath and large versions

Catalog rows **ORRA-0981 to ORRA-1000** (variant V2, compact pedestrian-scale marker) and **ORRA-1481 to ORRA-1500** (variant V3, large civic or distant-readable marker): 40 assets and
47 companion pieces. They are the small and the large sister of the sign set `ORRA-0481` to `0500` (Batch_016) and use the same letters, pictures and paint.

None is a scaled copy. The small signs are read from two to five metres and stand low, hang from a wall or lie in the path; the large ones work by their outline first (a wheel, a drop of
light, a diamond, a drum, a mast with a basket) and only then by their words.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing signs:** on the ground, z = 0. The front looks to -Y (Unreal: +Y); arrows point along +X unless the note says otherwise.
* **On a wall:** the pivot is on the wall face, y = 0, and the sign stands out to -Y. Fixing heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0982` fish on a bracket | 2.75 m |
| `0987` door number | 1.7 m, beside the door |
| `0991` clinic slide board | 1.5 m |
| `0993` library shelf sign | 2.6 m |
| `0994` crafts seal | 1.9 m, over a door knocker, or 2.4 m over a door |
| `0995` water plate | 1.35 m |
| `1000` door flag | 2.7 m |
| `1493` library blade | 5.2 m |
| `1494` crafts half round | lower edge at the top of the gate opening; the two supports hang 0.44 m lower beside it |

* **On a roof:** `1482` stands on a flat roof or on a level row of sleepers.
* **Hanging free:** `0989` berth float hangs from a bollard or a ring; `0997` chain hangs between two posts.

## Pieces with words, and the same pieces without
Letters are raised, painted strokes that belong to the mesh. Every sign with a word or a number has a sister `..._Blank` (or `_Empty`, `_NoWord`) on which the space is free, so that a different name, another language or
your own lettering can go there. The only exception is the clinic tag `0991`: its words are fixed, the slide shows OPEN or CLOSED. Words used: WELCOME TO, BELLMOUTH, HARBOR, COOPERATIVE, MARKET, RIVER CROSSING, FARMS, TRAIL, OPEN, CLOSED, CLINIC, SCHOOL, LIBRARY, PLOT, MERIDIAN. Spelling follows the catalog.

## Pieces that go together
* **Path map** `0988`: stone desk with map, desk without map and the loose plate share one origin. The same is true for the map wall `1488`.
* **Crossing posts** `0984`: 2.10 m apart along +X, the last one is `CrossingPost_RopeEnd`.
* **Market mast** `1483`: `MarketMast_Closed` has no basket; hang `MarketMast_Basket` on the point `basket`, or stand it at the foot.
* **Quarter column** `1487`: shows 12. For other numbers take `QuarterColumn_Blank` and the ten loose plates; the points `plate 1a` to `plate 4b` give place and direction.
* **Harbour mast** `1500` and **door flag** `1000`: pole and cloth are available separately. The flat cloths are meant for simulation or a wind material.
* **Verge rail** `1496`: lengths join every 4.0 m.

## Sizes
| Row | Footpath (V2) | Large (V3) |
|---|---|---|
| 81 Welcome | boundary stone with name tiles, 0.75 m | gantry over the road, 7.6 x 5.4 m |
| 82 Cooperative | carved fish on a bracket | roof sign, 8.5 m wide |
| 83 Market | post with basket and arrow, 1.8 m | mast with hoisted basket, 6.8 m |
| 84 Crossing | hand-rope post, 1.0 m | three-legged day mark, 5.3 m |
| 85 Farms | plough share on a stake | cart wheel over five boards, 4.4 m |
| 86 Trail | slab with paint band | cairn with open drum, 5.6 m |
| 87 Number | oval door plate | column with four faces, 4.1 m |
| 88 Map | knee-high stone desk | wall with three bays, 5 m |
| 89 Berth | cork float on a rope | two boards in a wedge, 4.6 m |
| 90 Timetable | board with pegs | departure board with glass hood, 5.1 m |
| 91 Clinic | slide board | lantern post, 4.1 m |
| 92 School | painted pickets with a bell | arch of three hoops, 4.9 m wide |
| 93 Library | five book spines | upright letters, 4.9 m |
| 94 Crafts | bronze ring seal | carved half round, 3.2 m |
| 95 Water | plate with cup | lit copper drop, 4.1 m |
| 96 Verge | willow hoops with a leaf | 4 m iron rail with three leaves |
| 97 Closed | chain with a red disc | barrier with two lamps, 3 m |
| 98 Plot | two pegs with string | board with a plan, 2.7 m |
| 99 Meridian | split stone with a stud | pylon with three rings, 5.2 m |
| 100 Flag | short staff on a wall | harbour mast, 13.3 m |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0981_BoundaryStone_NameTiles | primary | 1.49 x 0.74 x 0.96 | one-off | 14,856 | 1 | centre of the stone at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0981_BoundaryStone_Blank | companion | 1.56 x 0.85 x 0.95 | one-off | 12,192 | 1 | centre of the stone at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0982_CooperativeFish_Bracket | primary | 0.07 x 0.8 x 0.62 | one-off | 10,168 | 2 | wall line y = 0, middle of the fish; the sign stands out from the wall along -Y and is read from both sides |
| ORRA-0982_CooperativeFish_Blank | companion | 0.07 x 0.8 x 0.62 | one-off | 7,272 | 2 | wall line y = 0, middle of the fish; the sign stands out from the wall along -Y and is read from both sides |
| ORRA-0983_MarketPost_Basket | primary | 0.79 x 0.51 x 1.84 | one-off | 22,948 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-0983_MarketPost_Blank | companion | 0.82 x 0.46 x 1.84 | one-off | 21,088 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-0984_CrossingPost_HandRope | primary | 2.48 x 0.64 x 1.37 | one-off | 10,274 | 1 | centre of the post at ground level; the plate faces -Y, the hand rope runs along +X to the next post at x = 2.10 m |
| ORRA-0984_CrossingPost_RopeEnd | companion | 0.67 x 0.65 x 1.37 | one-off | 7,930 | 1 | centre of the post at ground level; the plate faces -Y, the hand rope runs along +X to the next post at x = 2.10 m |
| ORRA-0985_FarmStake_PlowShare | primary | 0.77 x 0.64 x 1.28 | one-off | 10,988 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the share points along +X |
| ORRA-0986_TrailSlab_PaintBand | primary | 1.03 x 0.79 x 0.97 | one-off | 11,058 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-0987_DoorNumber_OvalPlate | primary | 0.19 x 0.03 x 0.31 | one-off | 2,480 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0987_DoorNumber_Empty | companion | 0.19 x 0.03 x 0.31 | one-off | 2,016 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0988_PathMap_StoneDesk | primary | 0.76 x 0.58 x 1.05 | one-off | 3,330 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0988_PathMap_Empty | companion | 0.77 x 0.54 x 1.05 | one-off | 3,318 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-0988_PathMap_Plate | companion | 0.47 x 0.28 x 0.15 | one-off | 12 | 0 | same origin as ORRA-0988_PathMap_StoneDesk: put both at the same place |
| ORRA-0989_BerthFloat_RopeHung | primary | 0.39 x 0.06 x 0.41 | one-off | 5,456 | 1 | back on the face of the pile or wall, y = 0, middle of the float; it faces -Y (Unreal: +Y) |
| ORRA-0989_BerthFloat_Blank | companion | 0.39 x 0.06 x 0.41 | one-off | 5,048 | 1 | back on the face of the pile or wall, y = 0, middle of the float; it faces -Y (Unreal: +Y) |
| ORRA-0990_FerryPegs_LandingBoard | primary | 0.61 x 0.12 x 0.77 | one-off | 9,992 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-0991_ClinicTag_SlideOpen | primary | 0.24 x 0.06 x 0.4 | one-off | 7,188 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0991_ClinicTag_SlideClosed | companion | 0.24 x 0.06 x 0.4 | one-off | 7,188 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-0992_SchoolPickets_Bell | primary | 1.13 x 0.42 x 1.39 | one-off | 9,284 | 1 | middle of the fence piece at ground level; it faces -Y (Unreal: +Y) |
| ORRA-0992_SchoolPickets_Blank | companion | 1.12 x 0.41 x 1.39 | one-off | 7,368 | 1 | middle of the fence piece at ground level; it faces -Y (Unreal: +Y) |
| ORRA-0993_LibraryShelf_FiveBooks | primary | 0.57 x 0.16 x 0.51 | one-off | 7,428 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the shelf |
| ORRA-0993_LibraryShelf_Blank | companion | 0.57 x 0.16 x 0.51 | one-off | 5,340 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the shelf |
| ORRA-0994_CraftsSeal_DoorRing | primary | 0.29 x 0.06 x 0.36 | one-off | 2,820 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the seal |
| ORRA-0995_WaterPlate_CupChain | primary | 0.38 x 0.1 x 0.4 | one-off | 6,248 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the plate |
| ORRA-0996_VergeLeaf_WillowHoops | primary | 1.07 x 0.35 x 0.56 | one-off | 4,976 | 1 | foot of the stake at ground level; the leaf faces -Y (Unreal: +Y) |
| ORRA-0997_ChainClosure_RedDisc | primary | 1.57 x 0.04 x 0.47 | one-off | 14,440 | 1 | middle of the opening at the height of the two hooks |
| ORRA-0997_ChainClosure_Blank | companion | 1.57 x 0.04 x 0.47 | one-off | 10,656 | 1 | middle of the opening at the height of the two hooks |
| ORRA-0998_PlotPegs_String | primary | 1.39 x 0.36 x 0.61 | one-off | 7,360 | 2 | foot of the number peg at ground level; the second peg stands 1.0 m along +X |
| ORRA-0998_PlotPegs_Blank | companion | 1.38 x 0.37 x 0.61 | one-off | 6,900 | 2 | foot of the number peg at ground level; the second peg stands 1.0 m along +X |
| ORRA-0999_MeridianStud_SplitStone | primary | 0.99 x 0.94 x 0.74 | one-off | 11,888 | 3 | centre of the base stone at ground level; the brass line runs along Y and the plate faces -Y (Unreal: +Y) |
| ORRA-0999_MeridianStud_Blank | companion | 1.01 x 0.92 x 0.74 | one-off | 8,608 | 3 | centre of the base stone at ground level; the brass line runs along Y and the plate faces -Y (Unreal: +Y) |
| ORRA-1000_DoorFlag_AngledStaff | primary | 0.12 x 1.25 x 1.21 | one-off | 4,288 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the wall plate |
| ORRA-1000_DoorFlag_EmptyStaff | companion | 0.09 x 1.25 x 1.07 | one-off | 1,832 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the wall plate |
| ORRA-1000_DoorFlag_Cloth | companion | 0.84 x 0 x 0.56 | one-off | 1,736 | 0 | upper corner at the staff; the cloth runs along +X and hangs down |
| ORRA-1481_WelcomeGantry_StonePiers | primary | 7.65 x 0.95 x 5.52 | one-off | 56,472 | 5 | middle of the road between the piers at ground level; both sides can be read, front to -Y (Unreal: +Y) |
| ORRA-1481_WelcomeGantry_Blank | companion | 7.65 x 0.95 x 5.52 | one-off | 45,344 | 5 | middle of the road between the piers at ground level; both sides can be read, front to -Y (Unreal: +Y) |
| ORRA-1482_CooperativeRoofSign_8m | primary | 8.46 x 1.99 x 3.19 | one-off | 24,632 | 2 | middle of the front row of feet, on a flat roof or a ridge walk at z = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-1482_CooperativeRoofSign_Blank | companion | 8.46 x 1.99 x 3.19 | one-off | 19,192 | 2 | middle of the front row of feet, on a flat roof or a ridge walk at z = 0; the sign faces -Y (Unreal: +Y) |
| ORRA-1483_MarketMast_BasketUp | primary | 2.96 x 1.72 x 7.01 | one-off | 44,622 | 5 | centre of the steps at ground level; the arrow points along +X |
| ORRA-1483_MarketMast_Closed | companion | 2.96 x 1.72 x 7.01 | one-off | 15,780 | 5 | centre of the steps at ground level; the arrow points along +X |
| ORRA-1483_MarketMast_Basket | companion | 0.76 x 0.77 x 0.98 | one-off | 28,842 | 1 | ring at the top of the handle |
| ORRA-1483_MarketMast_Blank | companion | 2.96 x 1.72 x 7.01 | one-off | 40,902 | 5 | centre of the steps at ground level; the arrow points along +X |
| ORRA-1484_CrossingBeacon_Diamond | primary | 3.19 x 2.39 x 5.65 | one-off | 13,500 | 5 | middle of the front legs at ground level, 0.45 m behind their line; the sign faces -Y (Unreal: +Y), the arrow points along +X |
| ORRA-1484_CrossingBeacon_Blank | companion | 3.15 x 2.45 x 5.65 | one-off | 9,464 | 5 | middle of the front legs at ground level, 0.45 m behind their line; the sign faces -Y (Unreal: +Y), the arrow points along +X |
| ORRA-1485_FarmWheel_FiveBoards | primary | 3.28 x 0.97 x 4.9 | one-off | 28,984 | 5 | middle between the posts at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-1485_FarmWheel_Blank | companion | 3.2 x 1 x 4.9 | one-off | 27,280 | 5 | middle between the posts at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-1486_TrailBeacon_CairnDrum | primary | 2.9 x 2.85 x 5.83 | one-off | 100,102 | 4 | centre of the cairn at ground level; the arrow points along +X |
| ORRA-1486_TrailBeacon_Blank | companion | 2.9 x 2.93 x 5.83 | one-off | 96,990 | 4 | centre of the cairn at ground level; the arrow points along +X |
| ORRA-1487_QuarterColumn_FourFaces | primary | 1.12 x 1.12 x 4.38 | one-off | 10,944 | 5 | centre of the steps at ground level; all four sides show the number |
| ORRA-1487_QuarterColumn_Blank | companion | 1.12 x 1.12 x 4.38 | one-off | 7,584 | 5 | centre of the steps at ground level; all four sides show the number |
| ORRA-1487_NumberPlate_0 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,220 | 1 | centre of the back |
| ORRA-1487_NumberPlate_1 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,024 | 1 | centre of the back |
| ORRA-1487_NumberPlate_2 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,120 | 1 | centre of the back |
| ORRA-1487_NumberPlate_3 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,248 | 1 | centre of the back |
| ORRA-1487_NumberPlate_4 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,116 | 1 | centre of the back |
| ORRA-1487_NumberPlate_5 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,260 | 1 | centre of the back |
| ORRA-1487_NumberPlate_6 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,376 | 1 | centre of the back |
| ORRA-1487_NumberPlate_7 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,024 | 1 | centre of the back |
| ORRA-1487_NumberPlate_8 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,504 | 1 | centre of the back |
| ORRA-1487_NumberPlate_9 | companion | 0.24 x 0.02 x 0.36 | one-off | 1,392 | 1 | centre of the back |
| ORRA-1488_MapWall_ThreeBays | primary | 5 x 1.28 x 3.05 | one-off | 41,496 | 3 | middle of the wall at ground level; the map faces -Y (Unreal: +Y) |
| ORRA-1488_MapWall_Empty | companion | 5 x 1.28 x 3.05 | one-off | 41,484 | 3 | middle of the wall at ground level; the map faces -Y (Unreal: +Y) |
| ORRA-1488_MapWall_Sheet | companion | 1.94 x 0.01 x 1.29 | one-off | 12 | 0 | same origin as ORRA-1488_MapWall_ThreeBays: put both at the same place |
| ORRA-1489_BerthVee_TwoBoards | primary | 2.63 x 1.13 x 4.8 | one-off | 26,200 | 4 | middle of the foot at quay level; the edge of the wedge looks to -Y, the water side (Unreal: +Y) |
| ORRA-1489_BerthVee_Blank | companion | 2.63 x 1.13 x 4.8 | one-off | 25,832 | 4 | middle of the foot at quay level; the edge of the wedge looks to -Y, the water side (Unreal: +Y) |
| ORRA-1490_FerryBoard_GlassHood | primary | 5.15 x 1.38 x 3.7 | one-off | 41,904 | 5 | middle of the board at ground level; it faces -Y (Unreal: +Y) |
| ORRA-1491_ClinicLantern_Open | primary | 1.2 x 1.2 x 4.3 | one-off | 24,768 | 4 | centre of the steps at ground level; the opening hours look to -Y and +Y |
| ORRA-1491_ClinicLantern_Closed | companion | 1.2 x 1.2 x 4.3 | one-off | 25,848 | 4 | centre of the steps at ground level; the opening hours look to -Y and +Y |
| ORRA-1491_ClinicLantern_NoWord | companion | 1.2 x 1.2 x 4.3 | one-off | 20,304 | 4 | centre of the steps at ground level; the opening hours look to -Y and +Y |
| ORRA-1492_SchoolArch_ThreeHoops | primary | 5.32 x 0.79 x 4.76 | one-off | 24,806 | 13 | middle of the gateway at ground level; it is read from both sides, front to -Y (Unreal: +Y) |
| ORRA-1492_SchoolArch_Blank | companion | 5.28 x 0.77 x 4.76 | one-off | 20,974 | 13 | middle of the gateway at ground level; it is read from both sides, front to -Y (Unreal: +Y) |
| ORRA-1493_LibraryBlade_OpenBook | primary | 0.89 x 0.87 x 4.95 | one-off | 13,160 | 2 | wall line y = 0, middle height of the letter panel; the sign stands out from the wall along -Y and is read from both sides along the street |
| ORRA-1493_LibraryBlade_Blank | companion | 0.89 x 0.87 x 4.95 | one-off | 8,984 | 2 | wall line y = 0, middle height of the letter panel; the sign stands out from the wall along -Y and is read from both sides along the street |
| ORRA-1494_CraftsTympanum_CogRing | primary | 3.2 x 0.37 x 1.98 | one-off | 8,980 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the lower edge of the half round |
| ORRA-1495_WaterBeacon_CopperDrop | primary | 1.64 x 1.64 x 4.39 | one-off | 16,684 | 6 | centre of the steps at ground level; the same from all sides |
| ORRA-1496_VergeRail_ThreeLeaves | primary | 4.11 x 0.61 x 1.82 | one-off | 19,118 | 4 | start of the rail at ground level; it runs along +X, the planted side is +Y, the leaves face -Y (Unreal: +Y) |
| ORRA-1497_ClosedBarrier_TwoLamps | primary | 3 x 0.9 x 1.93 | one-off | 18,316 | 2 | middle of the barrier at ground level; the disc faces -Y (Unreal: +Y) |
| ORRA-1497_ClosedBarrier_Blank | companion | 3 x 0.9 x 1.93 | one-off | 16,424 | 2 | middle of the barrier at ground level; the disc faces -Y (Unreal: +Y) |
| ORRA-1498_PlotBoard_MeasuringStaff | primary | 3.88 x 1.35 x 3.5 | one-off | 21,790 | 4 | middle of the board at ground level; it faces -Y (Unreal: +Y) |
| ORRA-1498_PlotBoard_Blank | companion | 3.84 x 1.34 x 3.5 | one-off | 19,794 | 4 | middle of the board at ground level; it faces -Y (Unreal: +Y) |
| ORRA-1499_MeridianPylon_ThreeRings | primary | 2.43 x 2.2 x 5.44 | one-off | 17,270 | 5 | centre of the steps at ground level; the slit runs along Y, the plate faces -Y (Unreal: +Y) |
| ORRA-1499_MeridianPylon_Blank | companion | 2.51 x 2.2 x 5.44 | one-off | 13,990 | 5 | centre of the steps at ground level; the slit runs along Y, the plate faces -Y (Unreal: +Y) |
| ORRA-1500_HarborMast_YardFlags | primary | 6.2 x 2.6 x 13.41 | one-off | 21,304 | 7 | centre of the foot at ground level; the flags fly along +X |
| ORRA-1500_HarborMast_Bare | companion | 4.72 x 2.6 x 13.41 | one-off | 13,736 | 7 | centre of the foot at ground level; the flags fly along +X |
| ORRA-1500_HarborMast_FlagFlat | companion | 3.9 x 0 x 2.6 | one-off | 5,296 | 0 | upper corner at the mast; the cloth runs along +X and hangs down |

### Notes per asset

* **ORRA-0981_BoundaryStone_NameTiles**: Boundary stone for a footpath into town, 1.0 m wide and 0.8 m high: nine glazed letter tiles in a copper frame, the civic mark above. Letters: BELLMOUTH.
* **ORRA-0981_BoundaryStone_Blank**: Boundary stone for a footpath into town, 1.0 m wide and 0.8 m high: nine glazed letter tiles in a copper frame, the civic mark above. Tiles without letters, 9 x 12.6 cm each, for another name.
* **ORRA-0982_CooperativeFish_Bracket**: Projecting sign for the door of the harbour cooperative: a wooden fish 0.66 m long on a forged bracket with a small board under it. Hang it with the fish at 2.6 m. Raised letters on both sides: CO-OP.
* **ORRA-0982_CooperativeFish_Blank**: Projecting sign for the door of the harbour cooperative: a wooden fish 0.66 m long on a forged bracket with a small board under it. Hang it with the fish at 2.6 m. Board without letters.
* **ORRA-0983_MarketPost_Basket**: Market sign for a footpath, 1.78 m high: a short oak post that carries a woven basket with fruit, the red arrow board below. The arrow points along +X. Raised letters: MARKET.
* **ORRA-0983_MarketPost_Blank**: Market sign for a footpath, 1.78 m high: a short oak post that carries a woven basket with fruit, the red arrow board below. The arrow points along +X. Without the word.
* **ORRA-0984_CrossingPost_HandRope**: Post for a ford or a footbridge head, 1.0 m high: glazed plate with a bridge, a small brass arrow and paint bands for the water height. It brings 2.10 m of hand rope to the next post along +X; the last post of a row is `ORRA-0984_CrossingPost_RopeEnd`.
* **ORRA-0984_CrossingPost_RopeEnd**: Post for a ford or a footbridge head, 1.0 m high: glazed plate with a bridge, a small brass arrow and paint bands for the water height. Last post of a row: a short whipped rope end hangs from the ring.
* **ORRA-0985_FarmStake_PlowShare**: Field path marker 0.92 m high: an old plough share bolted to an oak stake is the arrow, a green plate shows an ear of barley, a straw ring hangs from the head. No words. The point looks along +X.
* **ORRA-0986_TrailSlab_PaintBand**: Knee-high trail slab for narrow mountain paths: dark stone 0.75 m high wedged between seven field stones, with painted peak, the pale-red-pale trail band and an arrow. The band is the same trail mark as on `ORRA-0486`. No words.
* **ORRA-0987_DoorNumber_OvalPlate**: Number for a single door: an oval oak plate 18 x 25 cm with brass rim, hung from a nail. Shows the number 4; for other numbers take the empty plate and a loose tile of `ORRA-0487`.
* **ORRA-0987_DoorNumber_Empty**: Number for a single door: an oval oak plate 18 x 25 cm with brass rim, hung from a nail. Empty: takes one of the ten loose tiles `ORRA-0487_LaneNumberSign_Tile0` to `Tile9` at (0, -0.0155, 0).
* **ORRA-0988_PathMap_StoneDesk**: Small stone desk with a map plate, 1.05 m high, for path junctions and viewpoints. The plate lies at 28 degrees and can be read by a seated person or a child. With map plate.
* **ORRA-0988_PathMap_Empty**: Small stone desk with a map plate, 1.05 m high, for path junctions and viewpoints. The plate lies at 28 degrees and can be read by a seated person or a child. Without the plate; `ORRA-0988_PathMap_Plate` fits at the same origin.
* **ORRA-0988_PathMap_Plate**: Loose enamel map plate for the stone desk, 47 x 31 cm, UV 0 to 1, one material slot. The drawing is a made-up coast, not Bellmouth: swap the texture when the map is final.
* **ORRA-0989_BerthFloat_RopeHung**: Berth number for small boats: a painted wooden net float 34 x 19 cm on a tarred rope, hung from a peg in the mooring pile. Raised figure: 3.
* **ORRA-0989_BerthFloat_Blank**: Berth number for small boats: a painted wooden net float 34 x 19 cm on a tarred rope, hung from a peg in the mooring pile. Without a number; the oval is 24 x 13 cm, tiles of `ORRA-0487` are too tall, use `make_word.py` of Batch_016.
* **ORRA-0990_FerryPegs_LandingBoard**: Ferry board for a small landing, 0.61 x 0.78 m: five empty fields for places and five rows of holes. A turned peg marks the next boat; spare pegs sit in the rail below. No words, no times. Hang the middle at 1.45 m.
* **ORRA-0991_ClinicTag_SlideOpen**: Door tag of the clinic, 24 x 37 cm: leaf mark, three empty lines and a wooden slide that covers one of the two words. This one shows OPEN. Raised letters: CLINIC.
* **ORRA-0991_ClinicTag_SlideClosed**: Door tag of the clinic, 24 x 37 cm: leaf mark, three empty lines and a wooden slide that covers one of the two words. This one shows CLOSED. Raised letters: CLINIC.
* **ORRA-0992_SchoolPickets_Bell**: School sign at the height of a child, 0.84 m wide and 1.09 m high: seven pickets cut like crayons, a name board and a small hand bell on an iron arm. Raised letters: SCHOOL.
* **ORRA-0992_SchoolPickets_Blank**: School sign at the height of a child, 0.84 m wide and 1.09 m high: seven pickets cut like crayons, a name board and a small hand bell on an iron arm. Board without letters.
* **ORRA-0993_LibraryShelf_FiveBooks**: Library sign for a narrow lane: a wall shelf 0.52 m wide with five carved and painted books, a small brass lamp and the name board under a copper hood. Hang the shelf at 1.9 m. Raised letters: LIBRARY.
* **ORRA-0993_LibraryShelf_Blank**: Library sign for a narrow lane: a wall shelf 0.52 m wide with five carved and painted books, a small brass lamp and the name board under a copper hood. Hang the shelf at 1.9 m. Board without letters.
* **ORRA-0994_CraftsSeal_DoorRing**: Door seal of the crafts cooperative, 31 cm across: mallet before a cog ring over two waves, the same signs as the large round `ORRA-0494`, with a ring to knock or to hang a notice on. No words.
* **ORRA-0995_WaterPlate_CupChain**: Marks a tap or well with drinking water: six cream tiles with a raised blue drop, 30 x 40 cm, beside it a copper cup on a chain. No words. Hang it at 1.3 m beside the tap.
* **ORRA-0996_VergeLeaf_WillowHoops**: Small marker for a planted strip: a fired clay leaf on a stake, 0.41 m high, with three low willow hoops, 0.84 m long. Set it every few metres along the edge of a bed. The hoops have no collision.
* **ORRA-0997_ChainClosure_RedDisc**: Closes a small gate or a landing: chain 1.50 m between two hooks, with a red disc 27 cm across and a padlock. Hooks at 0.95 m above the ground. Both sides are finished. Raised letters: CLOSED.
* **ORRA-0997_ChainClosure_Blank**: Closes a small gate or a landing: chain 1.50 m between two hooks, with a red disc 27 cm across and a padlock. Hooks at 0.95 m above the ground. Both sides are finished. Disc without the word.
* **ORRA-0998_PlotPegs_String**: Surveyor's pegs for a corner of a building plot: number peg 0.39 m high with a brass disc, a second peg 1.0 m further on, string and a red ribbon between them. Raised number: 14. The string has no collision.
* **ORRA-0998_PlotPegs_Blank**: Surveyor's pegs for a corner of a building plot: number peg 0.39 m high with a brass disc, a second peg 1.0 m further on, string and a red ribbon between them. Disc without a number. The string has no collision.
* **ORRA-0999_MeridianStud_SplitStone**: Low marker of the Meridian trail, 0.59 m high: a split stone with a slit of 27 mm and a brass line on the base stone; line up the slits of two markers to find the way. Raised letters: MERIDIAN TRAIL.
* **ORRA-0999_MeridianStud_Blank**: Low marker of the Meridian trail, 0.59 m high: a split stone with a slit of 27 mm and a brass line on the base stone; line up the slits of two markers to find the way. Plate without letters.
* **ORRA-1000_DoorFlag_AngledStaff**: Flag for a house front: green cast socket, staff 1.45 m long at 38 degrees, brass tip. The flag (0.84 x 0.56 m) hangs still in calm air and does not move; for moving cloth take the empty staff and the flat flag.
* **ORRA-1000_DoorFlag_EmptyStaff**: Flag for a house front: green cast socket, staff 1.45 m long at 38 degrees, brass tip. Staff without flag. The flag's upper corner belongs 55 mm below the tip.
* **ORRA-1000_DoorFlag_Cloth**: The small flag alone, flat, 0.84 x 0.56 m, 28 x 14 quads, for cloth simulation. Pin the vertices at x = 0. No collision.
* **ORRA-1481_WelcomeGantry_StonePiers**: Gateway sign over the road into town: green riveted girder on two limestone piers, 7.6 m wide, about 5.3 m high. Clear width 5.9 m, clear height 2.95 m under the hanging lanterns and 3.4 m under the name plate. Letters 0.6 m high on both sides: WELCOME TO BELLMOUTH.
* **ORRA-1481_WelcomeGantry_Blank**: Gateway sign over the road into town: green riveted girder on two limestone piers, 7.6 m wide, about 5.3 m high. Clear width 5.9 m, clear height 2.95 m under the hanging lanterns and 3.4 m under the name plate. Without letters: the space is 5.0 x 0.44 m on both sides.
* **ORRA-1482_CooperativeRoofSign_8m**: Roof sign of the harbour cooperative, 8.5 m wide and 3.2 m high, open iron frame with free letters, seen against the sky from the water. Six feet pairs, 1.45 m deep, need a level bearing: put sleepers or a flat roof below them. Letters 0.65 to 0.86 m high: HARBOR COOPERATIVE. Two lamps light it from above.
* **ORRA-1482_CooperativeRoofSign_Blank**: Roof sign of the harbour cooperative, 8.5 m wide and 3.2 m high, open iron frame with free letters, seen against the sky from the water. Six feet pairs, 1.45 m deep, need a level bearing: put sleepers or a flat roof below them. Without letters: upper line 5.0 x 0.9 m, lower line 7.9 x 0.7 m. Two lamps light it from above.
* **ORRA-1483_MarketMast_BasketUp**: Market mast for the edge of a square, 6.8 m high: a basket pulled up to the arm shows that the market is open, a striped valance ring and a red arrow board 1.95 m long point the way. Underside of the board 2.69 m. Raised letters on both sides: MARKET.
* **ORRA-1483_MarketMast_Closed**: Market mast for the edge of a square, 6.8 m high: a basket pulled up to the arm shows that the market is open, a striped valance ring and a red arrow board 1.95 m long point the way. Underside of the board 2.69 m. Basket lowered and taken away: market closed; use `ORRA-1483_MarketMast_Basket` separately. Raised letters on both sides: MARKET.
* **ORRA-1483_MarketMast_Basket**: The market basket alone, 0.73 m across. Hang it on the point `basket` of the mast when the market is open, or stand it on the ground.
* **ORRA-1483_MarketMast_Blank**: Market mast for the edge of a square, 6.8 m high: a basket pulled up to the arm shows that the market is open, a striped valance ring and a red arrow board 1.95 m long point the way. Underside of the board 2.69 m. Board without the word.
* **ORRA-1484_CrossingBeacon_Diamond**: Day mark at a ford, ferry or bridge head, 5.4 m high, to be seen from the other bank: slatted diamond 2.04 m across, half red and half cream, on a three-legged timber frame; below it an arrow board 2.3 m long and a water gauge. Raised letters: RIVER CROSSING.
* **ORRA-1484_CrossingBeacon_Blank**: Day mark at a ford, ferry or bridge head, 5.4 m high, to be seen from the other bank: slatted diamond 2.04 m across, half red and half cream, on a three-legged timber frame; below it an arrow board 2.3 m long and a water gauge. Board without words.
* **ORRA-1485_FarmWheel_FiveBoards**: Road board for the farm country, 4.4 m high and 2.9 m wide: a cart wheel 1.56 m across on a timber frame is the mark seen from far away. Five boards point left and right, each with a picture and an empty field 1.0 x 0.12 m for a farm name. Raised letters: FARMS.
* **ORRA-1485_FarmWheel_Blank**: Road board for the farm country, 4.4 m high and 2.9 m wide: a cart wheel 1.56 m across on a timber frame is the mark seen from far away. Five boards point left and right, each with a picture and an empty field 1.0 x 0.12 m for a farm name. Name board without the word.
* **ORRA-1486_TrailBeacon_CairnDrum**: Trail beacon for a saddle or a treeless slope, 5.6 m high: dry-stone cone 2.2 m across, pole with the pale-red-pale trail band, an open red and cream drum that shows against the sky and in fog, three stay wires. Raised letters on both sides: TRAIL. The wires have no collision.
* **ORRA-1486_TrailBeacon_Blank**: Trail beacon for a saddle or a treeless slope, 5.6 m high: dry-stone cone 2.2 m across, pole with the pale-red-pale trail band, an open red and cream drum that shows against the sky and in fog, three stay wires. Board without the word. The wires have no collision.
* **ORRA-1487_QuarterColumn_FourFaces**: Column at the corner of a quarter, 4.1 m high: four-sided head with the quarter or lane number in enamel figures 25 cm high, a lamp on top. Shows the number 12; for other numbers take the empty column and the loose plates.
* **ORRA-1487_QuarterColumn_Blank**: Column at the corner of a quarter, 4.1 m high: four-sided head with the quarter or lane number in enamel figures 25 cm high, a lamp on top. Without figures: put two of the ten loose plates on the points `plate 1a` to `plate 4b`.
* **ORRA-1487_NumberPlate_0**: Loose enamel plate with the figure 0, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_1**: Loose enamel plate with the figure 1, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_2**: Loose enamel plate with the figure 2, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_3**: Loose enamel plate with the figure 3, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_4**: Loose enamel plate with the figure 4, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_5**: Loose enamel plate with the figure 5, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_6**: Loose enamel plate with the figure 6, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_7**: Loose enamel plate with the figure 7, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_8**: Loose enamel plate with the figure 8, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1487_NumberPlate_9**: Loose enamel plate with the figure 9, 23.5 x 36 cm, for the four faces of `ORRA-1487_QuarterColumn_Blank`, for gate piers and berths.
* **ORRA-1488_MapWall_ThreeBays**: Map wall for the main square, 5.0 m wide and 3.0 m high, green cast posts, copper roof with gutter: a town map of 1.94 x 1.29 m in the middle and two lists of seven empty lines. The lanterns hang at 2.05 m above the edge of the paving; nobody walks under them because the plinth stands there. With map sheet.
* **ORRA-1488_MapWall_Empty**: Map wall for the main square, 5.0 m wide and 3.0 m high, green cast posts, copper roof with gutter: a town map of 1.94 x 1.29 m in the middle and two lists of seven empty lines. The lanterns hang at 2.05 m above the edge of the paving; nobody walks under them because the plinth stands there. Without the sheet; `ORRA-1488_MapWall_Sheet` fits at the same origin.
* **ORRA-1488_MapWall_Sheet**: Loose map sheet for the wall, 1.94 x 1.29 m, UV 0 to 1, one material slot. The drawing is a made-up coast, not Bellmouth: swap the texture when the map is final.
* **ORRA-1489_BerthVee_TwoBoards**: Berth sign that ships read from both directions, 4.6 m high: two boards of 1.65 x 1.85 m in a wedge on a green lattice foot, a lamp above. Set it 1 m behind the quay edge. Shows the number 7, figure 1.0 m high.
* **ORRA-1489_BerthVee_Blank**: Berth sign that ships read from both directions, 4.6 m high: two boards of 1.65 x 1.85 m in a wedge on a green lattice foot, a lamp above. Set it 1 m behind the quay edge. Boards without a number, field 1.4 x 1.1 m.
* **ORRA-1490_FerryBoard_GlassHood**: Departure board for the ferry quay, 5.1 m wide and 3.6 m high, under a curved glass hood on green cast columns: seven lines with four empty fields each (place, two times, note). No words, no times. A low stone bench stands in front; put it with 1.5 m of free paving before it.
* **ORRA-1491_ClinicLantern_Open**: Clinic post for a square, 4.2 m high: a glass lantern with the green leaf mark on four sides burns above it and is seen from every street; below, the opening hours as counting strokes and a plate that says OPEN. The hour lines are empty: write on them or swap the texture. Raised letters on four sides: CLINIC.
* **ORRA-1491_ClinicLantern_Closed**: Clinic post for a square, 4.2 m high: a glass lantern with the green leaf mark on four sides burns above it and is seen from every street; below, the opening hours as counting strokes and a plate that says CLOSED. The hour lines are empty: write on them or swap the texture. Raised letters on four sides: CLINIC.
* **ORRA-1491_ClinicLantern_NoWord**: Clinic post for a square, 4.2 m high: a glass lantern with the green leaf mark on four sides burns above it and is seen from every street; below, the opening hours as counting strokes and a plate that says OPEN. The hour lines are empty: write on them or swap the texture. Without the word CLINIC.
* **ORRA-1492_SchoolArch_ThreeHoops**: Gateway of the school, 4.9 m wide and 4.8 m high: three bent hoops in red, cream and blue, six wooden letter blocks like building bricks, a bell and an open book on top. Clear width 3.3 m between the feet, clear height 2.4 m under the blocks. Letters on both sides: SCHOOL.
* **ORRA-1492_SchoolArch_Blank**: Gateway of the school, 4.9 m wide and 4.8 m high: three bent hoops in red, cream and blue, six wooden letter blocks like building bricks, a bell and an open book on top. Clear width 3.3 m between the feet, clear height 2.4 m under the blocks. Blocks without letters.
* **ORRA-1493_LibraryBlade_OpenBook**: Upright sign for the front of the library, 3.7 m of letters, 0.86 m off the wall, with a carved open book above and a lantern below; it is read along the whole street. Fix the middle at 5.2 m: then the lantern ends 2.6 m above the pavement. Letters 34 cm high on both sides: LIBRARY.
* **ORRA-1493_LibraryBlade_Blank**: Upright sign for the front of the library, 3.7 m of letters, 0.86 m off the wall, with a carved open book above and a lantern below; it is read along the whole street. Fix the middle at 5.2 m: then the lantern ends 2.6 m above the pavement. Panels without letters.
* **ORRA-1494_CraftsTympanum_CogRing**: Carved half round over the gate of the crafts cooperative, 3.2 m wide and 2.0 m high: mallet and chisel, each over 1.3 m long, before a cog ring, bobbin and shears at the sides, under a copper moulding. Fits over an opening up to 2.6 m wide. No words.
* **ORRA-1495_WaterBeacon_CopperDrop**: Water mark for a square or a street corner, 4.1 m high: a lit drop of copper bars and glass 1.3 m tall on a green column, glazed plates with a drop on four sides of the stone foot. It tells from far away that there is drinking water; put the tap or fountain within 10 m. The marker itself gives no water. No words.
* **ORRA-1496_VergeRail_ThreeLeaves**: Edge of a protected flower bed in a public garden, 4.0 m long: low hooped iron rail 0.6 m high with three large sheet-metal leaves on stems, up to 1.7 m high. Lengths join every 4.0 m. The flowers and grass are part of the mesh. No words.
* **ORRA-1497_ClosedBarrier_TwoLamps**: Barrier for a closed street, bridge or gate, 3.0 m wide and 1.9 m high: two trestles with striped bars, a red disc 0.8 m across and two lamps. The bars are striped on both sides. Raised letters: CLOSED.
* **ORRA-1497_ClosedBarrier_Blank**: Barrier for a closed street, bridge or gate, 3.0 m wide and 1.9 m high: two trestles with striped bars, a red disc 0.8 m across and two lamps. The bars are striped on both sides. Disc without the word.
* **ORRA-1498_PlotBoard_MeasuringStaff**: Board at the entrance of a new part of the settlement, 2.7 m wide and 2.7 m high: a carved and painted plan with lanes, houses, stream and one plot in yellow, four empty lines and a 3 m measuring staff with marks every 10 cm. The plan is an example and shows no real place in Bellmouth. Raised letters: PLOT 14.
* **ORRA-1498_PlotBoard_Blank**: Board at the entrance of a new part of the settlement, 2.7 m wide and 2.7 m high: a carved and painted plan with lanes, houses, stream and one plot in yellow, four empty lines and a 3 m measuring staff with marks every 10 cm. The plan is an example and shows no real place in Bellmouth. Without words and numbers.
* **ORRA-1499_MeridianPylon_ThreeRings**: Main station of the Meridian trail, 5.0 m high: a stone pylon split by a slit of 6 cm that looks along the trail line, three brass rings 1.24 m across on top, name plate and a desk with an empty field of 0.58 x 0.38 m for project text. The rings are an ornament and claim no scientific function. Raised letters: MERIDIAN TRAIL.
* **ORRA-1499_MeridianPylon_Blank**: Main station of the Meridian trail, 5.0 m high: a stone pylon split by a slit of 6 cm that looks along the trail line, three brass rings 1.24 m across on top, name plate and a desk with an empty field of 0.58 x 0.38 m for project text. The rings are an ornament and claim no scientific function. Plate without letters.
* **ORRA-1500_HarborMast_YardFlags**: Harbour mast 13.3 m high with yard, shrouds, climbing pegs and brass turnbuckles on an eight-sided stone foot; the civic mark in brass stands on top. The flag (3.9 x 2.6 m) and six streamers are part of the mesh and do not move; for moving cloth take the bare mast and the flat flag. Shrouds and halyards have no collision.
* **ORRA-1500_HarborMast_Bare**: Harbour mast 13.3 m high with yard, shrouds, climbing pegs and brass turnbuckles on an eight-sided stone foot; the civic mark in brass stands on top. Without flags: hang them on the points `flag`, `yard left` and `yard right`. Shrouds and halyards have no collision.
* **ORRA-1500_HarborMast_FlagFlat**: The large flag alone, flat, 3.9 x 2.6 m, 52 x 24 quads, for cloth simulation or a wind material. Pin the vertices at x = 0. No collision.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_AwningStriped | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CivicFlag | picture atlas | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_MapSheet | picture atlas | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SignField | picture atlas | 1024 px |  |
| M_BM_SignPaintBlue | 1.0 | 1024 px |  |
| M_BM_SignPaintGreen | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 72 passed clean, 15 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0985_FarmStake_PlowShare: texel_density: M_BM_RopeFibre: 3.6x the density its 0.125 m tile implies
* ORRA-0988_PathMap_Plate: pivot: origin is 0.862 m outside the bounds
* ORRA-0989_BerthFloat_RopeHung: texel_density: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies
* ORRA-0989_BerthFloat_Blank: texel_density: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies
* ORRA-0992_SchoolPickets_Bell: texel_density: M_BM_RopeFibre: 3.9x the density its 0.125 m tile implies
* ORRA-0992_SchoolPickets_Blank: texel_density: M_BM_RopeFibre: 3.9x the density its 0.125 m tile implies
* ORRA-0996_VergeLeaf_WillowHoops: texel_density: M_BM_RopeFibre: 4.47x the density its 0.125 m tile implies
* ORRA-1483_MarketMast_BasketUp: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies
* ORRA-1483_MarketMast_Closed: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies
* ORRA-1483_MarketMast_Basket: texel_density: M_BM_RopeFibre: 2.85x the density its 0.125 m tile implies
* ORRA-1483_MarketMast_Blank: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies
* ORRA-1485_FarmWheel_FiveBoards: texel_density: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies
* ORRA-1485_FarmWheel_Blank: texel_density: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies
* ORRA-1488_MapWall_Sheet: pivot: origin is 0.875 m outside the bounds
* ORRA-1500_HarborMast_Bare: uv_area: 96 of 13736 triangles (0.70%) have no UV area

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Flames** are emissive (`M_BM_LampGlow`); the points `light ...` in the manifest (`snap.connections`) mark where a warm point light belongs.
* **Map** (`M_BM_MapSheet`), **flag** (`M_BM_CivicFlag`) and the **empty writing fields** are their own material slots: replace the texture without touching the mesh.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed).

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures put finished meshes into a stand-in place;
paving, walls and ground there are not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 87 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind, and for overlapping faces in one plane, which would flicker (`tools/coplanar_check`).
* **Walking test** with a body of 0.36 m radius and 1.92 m height: the gantry `1481` (free width 5 m) and the school arch `1492` can be walked through, both with the collision hulls and with the visible mesh.

## Decisions for the project
* **The emblem** (low sun over two waves in a ring) is the neutral civic mark of the earlier batches. It stands for the town only; it claims nothing about any group of the story. If the town already has a mark, change `civic()` in `orra_signs.py`.
* **The maps and the plan** are inventions without any real place in Bellmouth. Numbers (berth 7, quarter 12, plot 14) are examples.
* **The rings on the Meridian pylon** are an ornament. They must not be read as a hint about the research.
* **Opening hours** are shown as counting strokes, because the calendar and the hours of a place without day and night are a story decision.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Flags, pennants, basket and chain do not move by themselves.
* **Letters are part of the mesh.** To change a word, change the call in `sign_small.py` or `sign_large.py` and build again, or write on the blank sister.
* **Thin parts** (stay wires, halyards, lattice, chains) may shimmer in the distance and have no collision.
* **Large signs need a footing in the level:** the gantry, the masts and the pylon stand on flat ground; on a slope sink the foot or build a level pad.
* **Triangle counts** are in the table below. The heaviest pieces are the trail beacon (stones), the gantry, the market mast and the ferry board.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0994_CraftsSeal_DoorRing` and `1494_CraftsTympanum_CogRing`: on the head of the mallet, the grain of the wood now runs along the board, before it ran across it. Origin, connection points, collision and material names are unchanged.
