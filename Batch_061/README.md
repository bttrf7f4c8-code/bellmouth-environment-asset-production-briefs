# Batch_061 - School, clinic, hall and library: in use, well kept, and repaired

Catalog rows **ORRA-1841 to 1860** (variant V4, organised in-use layout), **ORRA-2341 to 2360** (V5, well-maintained public finish) and **ORRA-2841 to 2860** (V6, older but serviceable, repaired):
60 assets, 60 meshes. They continue `ORRA-0341` to `0360` (Batch_013) and its compact and larger versions (Batch_037).

None is a recoloured copy of an earlier piece. Every row was built again for its group:
* **V4, people are here right now:** half-marked papers, filled medicine cups, wet coats, a voyage pinned out on a globe. The notes say how much room each place needs.
* **V5, a town that looks after its public rooms:** varnish, cream tiles and enamel, brass, green iron, copper roofs.
* **V6, small places that make do:** crates, three old house doors as a counter, a split globe laced with leather. Every repair answers a break that can be seen.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the floor, z = 0, in the middle. The user stands at -Y in Blender (Unreal: +Y). `1845`, `1853`, `2345`, `2356`, `2845`, `2854` and `2856` stand against a wall and have the pivot on the wall plane, y = 0.
* **Curved counter** `2351`: the arc is open towards +Y, its centre lies 0.55 m behind the pivot.
* **Hanging pieces:**

| Piece | Where the pivot goes |
|---|---|
| `1844` lesson board, `2844` three slates | wall, lower edge of the frame, 0.85 m above the floor |
| `1854` dispensing cabinet | wall, lower edge, 0.55 m, so that the flap is at 0.95 m |
| `1859`, `2859` notice boards | wall, lower edge, 0.85 to 0.90 m |
| `2347` hook rail with pictures | wall, lower edge, 1.05 m for children, 1.45 m for adults |
| `2847` peg rail | wall, lower edge, 1.35 m |
| `2354` mirror cabinet | wall, lower edge, 1.15 m; over the basin `2356` 1.52 m |
| `2846` bell bracket | outside wall, post foot at 2.0 m or higher |
| `2346` bell turret | on the ridge of a roof with the slope 3:4 (Batch_008 and 020), ridge along X; z = 0 is the top of the ridge |

* **Table pieces** (`1848`, `1849`, `1850`, `1855`, `2348`, `2350`, `2355`, `2848`, `2849`, `2850`, `2855`): centre of the underside.

## What each row is
| Row | In use (V4) | Well kept (V5) | Repaired (V6) |
|---|---|---|---|
| 41 Student desk | four places facing each other | iron column, seat swings on an arm | plank desk with bench for three |
| 42 Student chair | two chairs, jacket and books | bent wood, one hoop | ladder back, woven leather straps |
| 43 Teacher desk | marking desk with side return | roll-top desk, half open | high desk, half the lid new |
| 44 Chalkboard | wall board with chart, 2.60 m | endless cloth with a crank | three old slates in one frame |
| 45 Book shelf | twelve compartments and a trolley | three steps, brass labels | seven crates bolted together |
| 46 School bell | bell house on an iron post, 3.7 m | roof turret with copper dome | wall bracket, new outer beam |
| 47 Coat hooks | drying rack on a wet day | six places with pictures | seven pegs, five kinds |
| 48 Ink and quill | copying place, sheet half filled | brass stand, two glass wells | glued pot, splinted quill |
| 49 Globe | voyage in red thread | floor globe in brass rings | split, laced with leather |
| 50 Slate | box with six slots | bead slate on a wire stand | sewn with wire, branch as frame |
| 51 Clinic counter | high and low part, queue rail | round, cream tiles | three old doors, new top part |
| 52 Examination cot | made up, with trolley | buttoned leather, four drawers | canvas on crossed trestles |
| 53 Privacy curtain | swinging wall arm | half circle on four posts | rope between two posts |
| 54 Medicine cabinet | flap down, doses weighed out | mirror door, glass shelf | two parts that never belonged together |
| 55 Medicine bottles | tray with four filled cups | carrying rack for eight | willow case, odd stoppers |
| 56 Wash basin | stand with its own water | two foot pedals, copper pipes | stone trough, patched |
| 57 Lectern | side wing with water and notes | fluted column, brass rail | old post, new slope |
| 58 Folding bench | trolley with six, one set up | with a back, iron crosses | odd hinges, one half new |
| 59 Notice board | four ordered columns | outdoors, own copper roof | three kinds of wood |
| 60 Reading table | charts, wide drawers | round, bookcase in the centre | metal boots lengthen the legs |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1841_FacingDesks_SharedTrough | primary | 1.35 x 1.17 x 0.94 | one-off | 26,512 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1842_ChairPair_JacketAndBooks | primary | 1.15 x 0.6 x 0.78 | one-off | 19,110 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1843_MarkingDesk_SideReturn | primary | 2.02 x 1.41 x 1.19 | one-off | 56,458 | 8 | centre of the main table at floor level; the teacher sits at -Y (Unreal: +Y) and looks along +Y |
| ORRA-1844_WallBoard_LessonAndChart | primary | 2.6 x 0.12 x 1.22 | one-off | 13,276 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the frame; hang it 0.85 m above the floor |
| ORRA-1845_SortingCubby_BookTrolley | primary | 1.35 x 1.24 x 1.45 | one-off | 75,481 | 2 | floor, middle of the back edge; the back goes against the wall |
| ORRA-1846_BellHouse_OnIronPost | primary | 0.66 x 0.66 x 3.72 | one-off | 16,620 | 5 | centre of the stone foot at ground level; the rope hangs on -Y (Unreal: +Y) |
| ORRA-1847_WetDayRack_DripTray | primary | 1.97 x 0.67 x 1.7 | one-off | 56,436 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1848_CopyPlace_HalfFilledSheet | primary | 0.58 x 0.45 x 0.08 | one-off | 4,134 | 4 | on the desk, middle of the leather pad; the writer sits at -Y (Unreal: +Y) |
| ORRA-1849_RouteGlobe_PinsAndThread | primary | 0.7 x 0.43 x 0.37 | one-off | 9,396 | 3 | on the table, centre of the foot |
| ORRA-1850_SlateBox_FiveSlates | primary | 0.72 x 0.41 x 0.31 | one-off | 19,784 | 4 | on the table, centre of the box |
| ORRA-1851_AdmissionCounter_QueueRail | primary | 2.25 x 1.55 x 1.17 | one-off | 50,100 | 5 | middle of the counter at floor level; visitors stand at -Y (Unreal: +Y) |
| ORRA-1852_MadeCot_TrolleyAndStool | primary | 2.28 x 1.4 x 0.96 | one-off | 84,032 | 5 | centre of the cot at floor level; head towards -X, the examiner works from -Y (Unreal: +Y) |
| ORRA-1853_WallArmCurtain_HalfDrawn | primary | 1.02 x 1.77 x 2.15 | one-off | 44,956 | 2 | wall plane at floor level, below the hinge of the arm; the arm stands out along -Y (Unreal: +Y) |
| ORRA-1854_DispensingCabinet_FlapDown | primary | 1.48 x 0.73 x 1.18 | one-off | 59,358 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge; hang it 0.55 m above the floor, so that the flap is a worktop at 0.95 m |
| ORRA-1855_DoseTray_FourCups | primary | 0.57 x 0.37 x 0.19 | one-off | 10,864 | 2 | on the table, centre of the tray |
| ORRA-1856_WashStand_TankAndTowels | primary | 0.83 x 0.51 x 1.46 | one-off | 36,872 | 6 | floor, middle; the back edge is 0.25 m behind it |
| ORRA-1857_WingLectern_NotesAndWater | primary | 1.24 x 0.94 x 1.54 | one-off | 27,564 | 4 | centre of the step at floor level; the speaker stands on -Y (Unreal: +Y) and looks along +Y |
| ORRA-1858_BenchTrolley_SixFolded | primary | 1.77 x 1.62 x 0.99 | one-off | 50,404 | 5 | centre of the trolley at floor level |
| ORRA-1859_TownBoard_FourColumns | primary | 2.36 x 0.13 x 1.52 | one-off | 20,220 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the board; hang it 0.85 m above the floor or the street |
| ORRA-1860_ChartTable_DrawerOpen | primary | 1.68 x 1.68 x 1.39 | one-off | 43,664 | 5 | centre of the table at floor level; the drawers open to -Y (Unreal: +Y) |
| ORRA-2341_PedestalDesk_SwingSeat | primary | 0.96 x 0.89 x 0.91 | one-off | 12,088 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2342_BentHoopChair_KnittedPad | primary | 0.4 x 0.45 x 0.79 | one-off | 10,296 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2343_RollTopDesk_HalfOpen | primary | 1.42 x 0.76 x 1.4 | one-off | 49,052 | 4 | centre of the desk at floor level; the teacher sits at -Y (Unreal: +Y) |
| ORRA-2344_ClothLoopBoard_CrankStand | primary | 1.81 x 0.77 x 2.09 | one-off | 15,796 | 6 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2345_SteppedCubby_BrassLabels | primary | 1.53 x 0.38 x 1.46 | one-off | 54,165 | 3 | floor, middle of the back edge; the back goes against the wall |
| ORRA-2346_BellTurret_CopperDome | primary | 1.12 x 1.18 x 2.47 | one-off | 26,156 | 3 | on the ridge line of a roof (ridge along X, slopes 3:4, as in Batch_008 and 020); z = 0 is the top of the ridge |
| ORRA-2347_PictureHookRail_SixPlaces | primary | 1.72 x 0.24 x 1.1 | one-off | 57,516 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the board; hang it 1.05 m above the floor for children, 1.45 m for adults |
| ORRA-2348_BrassInkstand_GlassWells | primary | 0.3 x 0.18 x 0.11 | one-off | 5,960 | 4 | on the desk, centre of the tray |
| ORRA-2349_FloorGlobe_BrassMeridian | primary | 0.64 x 0.65 x 1.23 | one-off | 15,976 | 4 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2350_BeadSlate_BrassCorners | primary | 0.45 x 0.27 x 0.37 | one-off | 12,656 | 2 | on the table, centre of the stand |
| ORRA-2351_RoundCounter_CreamTiles | primary | 2.65 x 1.19 x 1.46 | one-off | 68,062 | 14 | floor; the arc opens towards +Y, its centre is 0.55 m behind the pivot; visitors come from -Y (Unreal: +Y) |
| ORRA-2352_LeatherCouch_HeadRoll | primary | 2.01 x 1.11 x 0.69 | one-off | 42,208 | 3 | centre of the couch at floor level; head towards -X, the examiner works from -Y (Unreal: +Y) |
| ORRA-2353_HalfRoundScreen_BrassRail | primary | 2.41 x 1.78 x 2.08 | one-off | 31,120 | 9 | floor; middle of the half circle, the open side looks to +Y (Unreal: -Y), 0.55 m in front of a bed or a wall |
| ORRA-2354_MirrorCabinet_GlassShelf | primary | 0.68 x 0.23 x 1.29 | one-off | 13,996 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the side boards; hang it 1.15 m above the floor over a basin |
| ORRA-2355_BottleRack_EightHoles | primary | 0.64 x 0.2 x 0.34 | one-off | 16,744 | 2 | on the table, centre of the rack |
| ORRA-2356_PedalBasin_CopperPipes | primary | 0.84 x 0.53 x 1.27 | one-off | 14,004 | 4 | floor at the wall (y = 0); the user stands at -Y (Unreal: +Y) |
| ORRA-2357_ColumnLectern_BrassRail | primary | 0.66 x 0.66 x 1.23 | one-off | 9,184 | 4 | centre of the foot; the speaker stands at -Y (Unreal: +Y) and looks along +Y |
| ORRA-2358_BackrestBench_IronCross | primary | 1.6 x 0.95 x 0.91 | one-off | 27,096 | 4 | centre of the open bench at floor level; people look to -Y (Unreal: +Y) |
| ORRA-2359_RoofedNoticeBoard_TwoPosts | primary | 2.28 x 0.87 x 2.48 | one-off | 25,384 | 4 | middle between the posts at ground level; notices look to -Y (Unreal: +Y) |
| ORRA-2360_RotundaTable_BookcaseCentre | primary | 2.11 x 2.12 x 1.46 | one-off | 23,176 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2841_PlankDesk_NewSeatBoard | primary | 1.85 x 0.96 x 0.72 | one-off | 29,188 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2842_LadderChair_StrapSeat | primary | 0.44 x 0.44 x 0.88 | one-off | 12,610 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2843_HighDesk_MendedLid | primary | 0.94 x 1.08 x 1.23 | one-off | 24,472 | 3 | centre of the desk at floor level; the writer stands at -Y (Unreal: +Y) |
| ORRA-2844_PatchedBoard_ThreeSlates | primary | 1.92 x 0.13 x 1.35 | one-off | 16,236 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the frame; hang it 0.85 m above the floor |
| ORRA-2845_CrateCubby_Bolted | primary | 1.74 x 0.36 x 1.13 | one-off | 75,080 | 2 | floor at the wall (y = 0); the shelf reaches from x = -0.66 to 1.08 m |
| ORRA-2846_BellBracket_SplicedBeam | primary | 0.72 x 0.92 x 1.68 | one-off | 33,980 | 4 | wall plane (y = 0), foot of the wall post; mount it with the bell at least 2.3 m above the ground (post foot at 2.0 m) |
| ORRA-2847_OddPegBoard_NewThird | primary | 1.72 x 0.22 x 0.84 | one-off | 16,412 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the board; hang it 1.35 m above the floor |
| ORRA-2848_MendedInkpot_BoundQuill | primary | 0.38 x 0.38 x 0.13 | one-off | 11,176 | 3 | on the desk, centre of the board |
| ORRA-2849_SplitGlobe_LeatherSeam | primary | 0.31 x 0.34 x 0.41 | one-off | 10,782 | 2 | on the table, centre of the foot |
| ORRA-2850_SewnSlate_BranchFrame | primary | 0.41 x 0.32 x 0.36 | one-off | 7,828 | 2 | on the table, middle of the lower edge of the slate |
| ORRA-2851_JoinedCounter_ThreeDoors | primary | 2.5 x 0.59 x 1.18 | one-off | 55,408 | 5 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2852_TrestleCot_TwoLacings | primary | 1.96 x 0.76 x 0.57 | one-off | 38,566 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2853_RopeCurtain_LetDownCloth | primary | 2.38 x 0.72 x 2.03 | one-off | 22,496 | 5 | floor, middle between the posts; the curtain hangs in the plane y = 0 |
| ORRA-2854_TwoPartCabinet_BoardedDoor | primary | 0.96 x 0.54 x 1.82 | one-off | 41,384 | 2 | wall plane at floor level, middle of the unit; it opens to -Y (Unreal: +Y) |
| ORRA-2855_WillowCase_OddStoppers | primary | 0.45 x 0.23 x 0.44 | one-off | 28,890 | 2 | on the table or floor, centre of the case |
| ORRA-2856_PatchedTrough_CordBoundPipe | primary | 1.74 x 0.58 x 1.43 | one-off | 30,492 | 8 | floor at the wall (y = 0); the user stands at -Y (Unreal: +Y) |
| ORRA-2857_OldLectern_NewSlope | primary | 0.73 x 0.66 x 1.2 | one-off | 10,508 | 4 | centre of the foot; the speaker stands at -Y (Unreal: +Y) and looks along +Y |
| ORRA-2858_MendedBench_OddHinges | primary | 1.62 x 0.31 x 0.51 | one-off | 20,252 | 3 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-2859_PatchworkBoard_ThreeWoods | primary | 1.62 x 0.12 x 1.09 | one-off | 10,834 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y), lower edge of the frame; hang it 0.90 m above the floor |
| ORRA-2860_LibraryDesk_BootedLegs | primary | 2.31 x 0.9 x 1.2 | one-off | 28,408 | 7 | centre at floor level; the front is on -Y (Unreal: +Y) |

### Notes per asset

* **ORRA-1841_FacingDesks_SharedTrough**: Four places at two desks that face each other, with a shared trough for books, pencils and chalk between them. 1.24 x 1.17 m, top at 0.72 m. Slates, a book and a sheet are in work, a satchel hangs at the end. Keep 0.8 m free on both long sides; chairs are ORRA-1842 or ORRA-0342. The drawings are lessons without text.
* **ORRA-1842_ChairPair_JacketAndBooks**: Two school chairs turned towards each other after a lesson: a knitted jacket over one back, a satchel on the other seat, books and an apple between them. Seats at 0.42 m, 1.1 m wide together. The same plain chair stands behind all desks of this set.
* **ORRA-1843_MarkingDesk_SideReturn**: Teacher's desk with a side return, in the middle of marking: open register, one stack done and one to do, pencils, lamp, hand bell, an apple. Main table 1.56 x 0.72 m, return 0.46 x 1.24 m, top at 0.76 m. The green panel faces the class. Keep 0.8 m free behind the chair. Pages carry pen strokes, not text.
* **ORRA-1844_WallBoard_LessonAndChart**: Classroom wall board 2.60 x 1.06 m in the middle of a lesson: a planet with its light side, a leaf and a lever in chalk, and a roll-down chart of a bay on the brass rail. Chalk, two dusters and the pointer lie on the ledge. The chart covers the right third; without it the slate behind is finished too. No letters anywhere.
* **ORRA-1845_SortingCubby_BookTrolley**: School shelf with twelve compartments, each with a label: books, slates, paper, chalk, cloths, all in their places, and a book trolley with two sloped troughs in front of it. Shelf 1.35 x 0.36 m, 1.16 m high. The trolley stands loose in front, 0.98 m from the wall; it is part of the mesh. Labels carry strokes, not text.
* **ORRA-1846_BellHouse_OnIronPost**: School bell in an open green house with a copper roof on an iron post, 3.7 m high, for a school yard. The rope runs down through two rings to a padded grip at 1.2 m; a slate at eye height marks the hours in strokes. Stone foot 0.60 m across. The bell does not move.
* **ORRA-1847_WetDayRack_DripTray**: Coat rack for a rainy day: five coats on six pegs, boots drying upside down on dowels, hats on the slats above, a lead tray with slats that catches the water. 1.86 m wide, 1.66 m high, 0.6 m deep. Stands free; 0.75 m free in front is enough. The water in the tray needs the project's still-water material.
* **ORRA-1848_CopyPlace_HalfFilledSheet**: A place for copying in the middle of the work: leather pad, half-filled sheet with the quill laid across it, two inks in a wooden block, rocker blotter, sand pot, candle stub and sealing wax. 0.58 x 0.45 m. The sheet shows pen strokes, not text.
* **ORRA-1849_RouteGlobe_PinsAndThread**: Study globe with a voyage laid out on it: five pins, red thread between them, and a brass ring along the line between the light and the dark side. Dividers, thread, pins and an open notebook beside it. Globe 0.31 m across, 0.37 m high. The coastlines are an invented picture, the same as on ORRA-0349; they are not the map of Orra.
* **ORRA-1850_SlateBox_FiveSlates**: Box with six slots for hand slates, five in it and one standing beside it with today's sums, a wet sponge in its jar, a cloth and a tray of chalk. Box 0.24 x 0.29 m, slates 0.24 x 0.30 m; about 0.72 m of table in all. Shapes and dots only, no letters or figures of a real script.
* **ORRA-1851_AdmissionCounter_QueueRail**: Reception counter of a clinic during the day: a high part at 1.06 m for people who stand, a low part at 0.78 m with leg room behind the panel's end for people who sit, card tray, register, bell, numbered-by-hand brass tokens. A cord between two brass posts keeps the queue 0.8 m away from the counter. 2.18 m wide, 0.63 m deep, 1.5 m with the queue posts. Keep 0.9 m free behind it.
* **ORRA-1852_MadeCot_TrolleyAndStool**: Examination cot made ready for the next visitor: head end raised, fresh cloth across the middle, blanket folded at the foot, linen and bandages on the shelf below. White enamelled tube on castors, 2.0 x 0.76 m, lying surface at 0.66 m. A trolley with basin and bottles and a stool stand on the working side, 1.0 m deep. Leave 0.6 m at the foot. The head end does not move.
* **ORRA-1853_WallArmCurtain_HalfDrawn**: Changing place in a clinic: a brass arm swings out 1.75 m from the wall and carries a washed linen curtain, half drawn; behind it a bench, a peg rail with the visitor's coat and hat, shoes and a basket. Curtain 0.80 m wide as drawn, from 2.0 m down to 0.22 m. The curtain has no collision. The arm does not move; give the curtain cloth simulation or leave it still.
* **ORRA-1854_DispensingCabinet_FlapDown**: Dispensing cabinet in use: glass doors open, the flap let down on two chains as a worktop, powder on the scales, two doses weighed out on papers, mortar, open jar. Eight small drawers below, about two dozen jars and bottles inside. 1.04 x 1.18 m, 0.24 m deep, 0.6 m with the flap. Labels carry no text. Two glass panes need a translucent material.
* **ORRA-1855_DoseTray_FourCups**: Tray for the morning round: six glazed medicine bottles, one open with its cork beside it, four small cups already filled, each on its card, a spoon and a sand glass. 0.56 x 0.35 m, 0.18 m high. Cards and labels carry pen strokes only. The sand glass needs a translucent material.
* **ORRA-1856_WashStand_TankAndTowels**: Washing place for hands between two visits: enamelled basin in a cream stand, copper tank with a brass tap, pail for the waste water below, soap, brush and two towels in use, clean towels stacked on the shelf. 0.72 x 0.50 m, basin rim at 0.83 m, 1.46 m high. Carries its own water, so it can stand anywhere. Water in basin and pail needs the still-water material.
* **ORRA-1857_WingLectern_NotesAndWater**: Lectern of the town assembly during a meeting: notes spread on the leather slope, lamp, water within reach on a side wing, hand bell and books on the shelves. Two shaped side boards on a step of 1.24 x 0.94 m, 0.14 m high; reading edge 1.19 m above the floor, so 1.05 m above the speaker's feet. The green back looks to the hall. Pages carry strokes, not text; carafe and glass need a translucent material.
* **ORRA-1858_BenchTrolley_SixFolded**: Trolley with six folding benches for the community hall, the seventh is already set up in front of it. Trolley 1.72 x 0.74 m, 0.98 m high; benches 1.60 x 0.30 m, seat at 0.45 m, four people sit on one. The open bench is part of the mesh; single benches are ORRA-0358, open and folded.
* **ORRA-1859_TownBoard_FourColumns**: Notice board of the town, kept in order: four columns under brass pictures of a fish, a house, a leaf and a bell, twenty-four sheets on white, buff, green and rose paper, three boxes for messages, pins and a pencil on a string. 2.36 x 1.38 m, 0.13 m deep. For indoors or under a roof. The sheets carry strokes and small drawings, no text; the four pictures are ours and stand for trades and places only.
* **ORRA-1860_ChartTable_DrawerOpen**: Reading table for charts in a public library: a chart of a bay under four brass weights, magnifier, dividers, rule, notes and lamp; five wide flat drawers, one open with more charts, rolls on the shelf below. 1.68 x 1.08 m, top at 0.92 m for reading while standing or from the stool. The open drawer needs 0.30 m, keep 1.2 m free in front. The chart is an invented bay, not a map of Orra.
* **ORRA-2341_PedestalDesk_SwingSeat**: Desk for one pupil on a cast iron column: the seat swings on an arm from the same foot, so nothing else touches the floor. Lid with brass corners held open by a stay, books and sheets inside, ink well and pencil groove behind. 0.68 x 0.48 m, writing edge at 0.65 m, seat 0.42 m. The seat arm is turned 35 degrees to the side for getting in; lid and arm do not move.
* **ORRA-2342_BentHoopChair_KnittedPad**: Small chair of steam-bent wood: round seat, hooped back in one piece with the rear legs, inner hoop, ring between the legs, dark feet so that the floor stays quiet. Knitted pad on the seat. Seat 0.42 m high, 0.41 m wide, 0.79 m tall.
* **ORRA-2343_RollTopDesk_HalfOpen**: Roll-top desk of the head teacher: a curtain of wooden slats runs back over the curved sides, half open here, with pigeon holes, rolls and small drawers behind. Two pedestals with three drawers each. 1.42 x 0.76 m, writing height 0.76 m, 1.21 m high without the globe. Knee space 0.58 m wide. The slats do not move; an open and a closed version would need a second mesh.
* **ORRA-2344_ClothLoopBoard_CrankStand**: Lesson board as an endless blackboard cloth: it runs over two rollers and is wound on with the crank, so the next lesson comes up from below; you can see the two lessons following each other. Green iron stand with brass caps. 1.80 m wide, 2.09 m high, writing area 1.44 x 1.10 m, 0.76 m deep at the feet. The back shows cloth too. The cloth does not move; sliding the texture along V would do it.
* **ORRA-2345_SteppedCubby_BrassLabels**: School shelf in three steps, so that small children reach the low part and it can stand under a stair or beside a window. Six compartments with brass label frames, brass guard rails at the two steps, green plinth. 1.53 x 0.37 m, tops at 0.48, 0.84 and 1.20 m. Labels are blank.
* **ORRA-2346_BellTurret_CopperDome**: Bell turret for the roof of a school: square cream base that sits astride the ridge, eight posts with green louvres, copper dome with raised seams, brass ball and spike. Made for ridges along X with a slope of 3:4; the lead aprons lie on the slates. Take the ridge tiles away under it, 0.84 m. 1.10 m wide, 2.0 m above the ridge. The bell is visible between the posts and does not move.
* **ORRA-2347_PictureHookRail_SixPlaces**: Coat rail for six pupils who cannot read yet: every place has an enamel plate with a picture (fish, leaf, house, wave, loaf, bell) over a double brass hook. Shelf with a brass guard rail on green brackets above. 1.72 m wide, 0.47 m high without what hangs on it, 0.24 m deep. Coat, scarf and satchel show the use; the pictures are ours.
* **ORRA-2348_BrassInkstand_GlassWells**: Brass ink stand for a public desk: two square glass wells with hinged lids, one open, a rest with a dark and a red pen, a small push bell between the wells and a green enamelled groove for wax and pencil. 0.30 x 0.18 m, 0.12 m high with the open lid. The glass needs a translucent material; the ink inside is a separate body.
* **ORRA-2349_FloorGlobe_BrassMeridian**: Floor globe of a reading room: globe of 0.43 m in a full brass meridian ring and a broad varnished horizon ring, on a cast green pillar with three brass-shod feet. A fine brass line runs from pole to pole between the light and the dark half. 0.64 m across, 1.25 m high, ring at 1.0 m. The coastlines are the invented ones of ORRA-0349; they are not the map of Orra. The globe does not turn.
* **ORRA-2350_BeadSlate_BrassCorners**: Children's slate for sums: varnished frame with brass corners, above the writing face two brass wires with ten clay and ten glazed green beads each, on a brass wire stand. Chalk holder, chalk and a wiping pad in front. 0.34 x 0.36 m, 0.37 m high on the stand. No figures or letters.
* **ORRA-2351_RoundCounter_CreamTiles**: Curved reception counter for a clinic hall: cream glazed tiles with two green lines on a round front, varnished top, brass foot rail on five brackets; behind it a desk at 0.76 m with shelves. The arc covers 140 degrees with a radius of 1.3 m, about 2.5 m wide and 1.4 m deep; counter at 1.02 m. The front consists of flat tiles, so it is a polygon seen from above. The clerk enters from behind.
* **ORRA-2352_LeatherCouch_HeadRoll**: Examination couch of a town clinic: buttoned leather on a varnished chest with four drawers, fixed head roll, turned legs with brass shoes, a roll of clean paper at the foot and a small step. 1.90 x 0.66 m, 2.07 m with the paper roll; lying surface at 0.55 m. One drawer stands open with fresh linen. The other cots of the set are iron.
* **ORRA-2353_HalfRoundScreen_BrassRail**: Free-standing privacy screen: a half-round brass rail on four posts with heavy feet, two lengths of washed linen on brass rings, a gap of 0.6 m to step in. Goes around the side of a cot or stands against a wall; stool with fresh linen inside. 2.1 m wide, 1.6 m deep, rail at 2.0 m, curtain down to 0.24 m. The linen has no collision; give it cloth simulation or leave it still.
* **ORRA-2354_MirrorCabinet_GlassShelf**: Small wall cabinet with a mirror door, to hang over a wash basin: bevelled mirror in a brass bead, below it an open glass shelf with cup, soap and small jars, a towel on a brass rail. 0.68 x 0.84 m, 0.19 m deep, towel 0.45 m further down. The mirror slot needs a reflective material (planar reflection or a cheap cube map); the door does not open.
* **ORRA-2355_BottleRack_EightHoles**: Carrying rack for eight glazed medicine bottles in two steps: each stands in a brass-ringed hole, brass handle over the back row, label frames on the front. Measuring cup and spoon beside it. 0.46 x 0.19 m, 0.33 m high with the handle. Bottles of four colours so that nobody takes the wrong one; labels are blank strokes.
* **ORRA-2356_PedalBasin_CopperPipes**: Wash basin that is worked with the foot, so that clean hands stay clean: two brass pedals with springs, copper supply pipes to one swan-neck tap, white enamelled bowl on a pillar, tiles behind. 0.72 m wide, 0.52 m deep, rim at 0.88 m, tiles up to 1.26 m. Two copper pipes leave through the wall 0.07 m above the floor. The pedals do not move and no water runs.
* **ORRA-2357_ColumnLectern_BrassRail**: Lectern on a single fluted column: eight-sided foot in two steps, brass brackets, leather slope with a low brass rail so that nothing slides off, large open book with two ribbons, a brass medallion with a leaf towards the hall. 0.66 m across the foot, slope 0.62 x 0.46 m, reading edge 1.04 m, 1.24 m high at the back. The pages carry strokes, not text. The leaf stands for no party or order.
* **ORRA-2358_BackrestBench_IronCross**: Folding bench with a back for hall and park: slats on three flat iron crosses with brass joints, painted green, and a second one folded flat behind it. Open 1.50 x 0.50 m, seat at 0.46 m, back 0.90 m; three people. Folded 0.12 m thick. Both are part of the mesh; the folded one leans by itself and wants a wall behind it.
* **ORRA-2359_RoofedNoticeBoard_TwoPosts**: Notice board of the street, under its own copper roof: green posts on stone feet, boarded panel, nine sheets, a small lantern under the eaves. 2.24 m long, 0.87 m deep at the eaves, 2.45 m high, panel from 0.86 to 1.92 m; 1.98 m clear under the eaves. Only one side is used, the back shows boards and two battens. The sheets carry strokes and drawings, no text. The posts are set in the ground, the stones reach 4 cm below it.
* **ORRA-2360_RotundaTable_BookcaseCentre**: Round reading table of a public library: eight leather places around a low revolving bookcase, over it four green shades on brass arms. 2.10 m across, top at 0.75 m, 1.45 m high with the lamps. Seats eight; keep 0.9 m free all around. The bookcase stands on its own brass ring, but it is part of the mesh and does not turn. Pages carry strokes, not text.
* **ORRA-2841_PlankDesk_NewSeatBoard**: Old plank desk with a bench for three, from a village school: grey wood full of scratched marks and ink, a crack held by wooden keys, a new seat board, one new sledge foot, iron straps on the trestles, half of the pencil ledge renewed. 1.84 x 0.96 m, top at 0.70 m, seat at 0.42 m. The marks are strokes and zigzags, no letters.
* **ORRA-2842_LadderChair_StrapSeat**: Small ladder-back chair that has lost its rush seat: re-seated with woven leather straps, a rung replaced by a barked branch tied on with cord, one new back slat, a cracked post bound with thread. Seat 0.42 m, 0.39 m wide, 0.87 m high.
* **ORRA-2843_HighDesk_MendedLid**: High desk of an old village teacher, for standing or a tall stool: half of the sloping lid renewed and joined with iron plates, one brass hinge beside an old iron one, two legs with new feet, a foot rail worn down and replaced, a hollowed step in front. 0.94 x 0.56 m, writing edge at 1.02 m, 1.20 m high. The desk box is empty and does not open.
* **ORRA-2844_PatchedBoard_ThreeSlates**: Blackboard put together from three slates of different age in one frame: the left one cracked from top to bottom and held by copper staples, the right one with a broken corner covered in lead, a new side and half a lower rail joined with an iron plate. It hangs on a rope from one hook. 1.92 x 0.98 m. No letters anywhere.
* **ORRA-2845_CrateCubby_Bolted**: Book shelf made of seven crates that came from anywhere: weathered, silver-grey, pale and one new one, bolted together with iron plates and set on two sleepers to keep the damp away; two boards make a top. 1.74 x 0.35 m, 1.13 m at the high end, 0.84 m on the boards. The crates are not all the same height, the shelves step a little.
* **ORRA-2846_BellBracket_SplicedBeam**: School bell under a small shake roof on a wall bracket that has been mended everywhere: the beam has a new outer half with iron cheeks, the brace is bound with tarred rope, a copper patch is riveted over a crack in the bell, the pull is two ropes knotted together, some shakes are new. 0.92 m out from the wall, 1.3 m high, the rope hangs 0.35 m below the post foot. The bell does not move.
* **ORRA-2847_OddPegBoard_NewThird**: Peg rail where no two pegs match any more: two turned ones are left, the others are whittled sticks, a branch, a bent iron and an empty thread spool. A third of the board is new and joined with an iron plate, a crack is held by two wooden keys. 1.72 x 0.17 m. Coat, scarf, straw hat and satchel hang on it, 0.7 m further down.
* **ORRA-2848_MendedInkpot_BoundQuill**: Inkpot that broke and was glued and wired: bright lines where the pieces meet, two turns of brass wire around it. The quill is splinted with a sliver of wood and thread and carries a steel nib, the writing sheet is mended with paper strips. Board 0.31 x 0.17 m, all together 0.31 x 0.34 m. No text on the sheet, only strokes.
* **ORRA-2849_SplitGlobe_LeatherSeam**: School globe that fell and split along the middle: closed again with a leather belt and cross lacing, a cloth patch over a hole, the lost brass ring replaced by a bent willow rod, the cracked foot held by a copper band. Globe 0.30 m, 0.42 m high. The coastlines are the invented ones of ORRA-0349, not the map of Orra.
* **ORRA-2850_SewnSlate_BranchFrame**: Hand slate that broke across: sewn together with brass wire through drilled holes, one side of the frame replaced by a stick with iron wire at both ends, leaning on a branch as a prop. The chalk drawing of the sun and the two halves of the planet runs on over the crack. 0.30 x 0.37 m, 0.36 m high as it stands.
* **ORRA-2851_JoinedCounter_ThreeDoors**: Reception counter built from three old house doors laid on their sides: one green, one cream, one bare, a brass knob still in place, a lock hole boarded up. The right part of the top is new and joined with iron plates. 2.50 x 0.59 m, 1.02 m high, open at the back with one shelf.
* **ORRA-2852_TrestleCot_TwoLacings**: Old camp cot of a country clinic on two crossed trestles: the canvas is laced to the rails with two kinds of cord and carries two patches, one side rail and one leg are new, a cracked stretcher is splinted and tied. 1.94 x 0.76 m, lying surface about 0.45 m. Pillow and folded blanket are part of the mesh.
* **ORRA-2853_RopeCurtain_LetDownCloth**: Room divider of a village clinic made from what was there: a rope tied between two posts on feet, weighted with stones, two old curtains on cord loops, both let down with a strip of other cloth. One post is new. 2.26 m wide, 0.72 m deep at the feet, rope at 1.94 to 1.99 m. The cloth has no collision and does not move by itself.
* **ORRA-2854_TwoPartCabinet_BoardedDoor**: Medicine cabinet put together from two pieces that did not belong to each other: a grey chest of drawers below, an oiled glass cabinet on top. The left door is the old glazed one, the right one is boarded, hung on new brass hinges and stands ajar; one drawer front is new. 0.96 x 0.42 m, 1.82 m high. Bottles and jars have blank labels; two places are empty.
* **ORRA-2855_WillowCase_OddStoppers**: Willow carrying case with six medicine bottles that lost their stoppers: a carved peg, a cloth cap, a cork, red sealing wax, a glazed ball and a twist of linen close them now. The handle has been bound twice, one inner divider is new. 0.43 x 0.22 m, 0.43 m high with the handle. Labels are blank strokes.
* **ORRA-2856_PatchedTrough_CordBoundPipe**: Old stone wash trough of a village clinic: one new end stone, a crack held by iron cramps, a lead patch, an iron strap round one end. The tap sits on a wooden post, its copper pipe is wrapped with cord at a leak; shelf and towel pegs are new. 1.24 x 0.51 m, rim at 0.84 m, 1.42 m high at the post. Water is a flat sheet 0.18 m below the rim, no water runs from the tap.
* **ORRA-2857_OldLectern_NewSlope**: Old lectern: the turned post is still the first one, cracked and held by two iron rings; the slope is new, made of pine boards on the old battens, one foot beam and one bracket are replaced, a small shelf for a candle has been added. Foot 0.62 m, slope 0.58 x 0.43 m, front edge 0.98 m, 1.13 m high at the back. The flame is an emissive material, there is no light in the mesh.
* **ORRA-2858_MendedBench_OddHinges**: Folding bench that has been mended often: one seat board and one pair of legs are new, brass hinges on one side and iron ones on the other, ropes underneath keep the legs from spreading, an iron edge holds a cracked board. 1.62 x 0.30 m, 0.45 m high, three people. The legs do not fold in the engine; the hinge axes lie just under the seat at x = 0.66 m on both sides.
* **ORRA-2859_PatchworkBoard_ThreeWoods**: Notice board patched from three kinds of wood: grey boards, pale ones laid across and brown ones from a cupboard, joined under two new battens; corner irons, a new top rail and a strip of oiled canvas against rain. Twelve sheets hang on it and the corners of torn-off ones. 1.62 x 1.09 m, 0.11 m deep under the canvas. The sheets carry strokes and drawings, no text.
* **ORRA-2860_LibraryDesk_BootedLegs**: Library table that has grown short legs: three iron boots and a brass one bring it back to height, one top board and one apron are new, the leather has a brown patch fixed with brass nails, a crack is held by wooden keys, the stretcher joined with iron plates. Reading lamp with a new copper shade, books between two wedges. 2.31 x 0.90 m, 0.77 m high, six people. Pages carry strokes, not text.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_CopperPipe_SheetBrown | 0.5 | 512 px | 0.8 x 0.68 x 0.62, everywhere |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_FlourHeap | 0.4 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCeramic_LeafGreen | 0.5 | 1024 px | 0.8 x 1.02 x 0.58, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_White | 0.5 | 1024 px | 1.22 x 1.26 x 1.32, everywhere |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LeatherTan_Raw | 0.5 | 1024 px | 1.75 x 1.75 x 1.7, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Clay | 1.0 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Washed | 1.0 | 1024 px | 1.1 x 1.14 x 1.18, everywhere |
| M_BM_LinenQuilted_Clay | 0.36 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_LinenQuilted_Ochre | 0.36 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_MirrorSilvered | 1.0 | 512 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_NoticePaper_Buff | 0.6 | 1024 px | 1.16 x 0.98 x 0.7, everywhere |
| M_BM_NoticePaper_Rose | 0.6 | 1024 px | 1.18 x 0.82 x 0.72, everywhere |
| M_BM_NoticePaper_Sage | 0.6 | 1024 px | 0.8 x 0.98 x 0.82, everywhere |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_PrintedCharts | 1.2 | 2048 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedGreen | 0.125 | 512 px | 0.46 x 0.62 x 0.36, everywhere |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_RopeFibre_Tarred | 0.125 | 512 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SlateLessons | 1.8 | 2048 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_StudyGlobe | 1.1 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Charred | 2.0 | 2048 px | 0.17 x 0.15 x 0.145, everywhere |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolCheck | 1.0 | 1024 px |  |
| M_BM_WoolKnit_Clay | 0.24 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_WoolKnit_Sage | 0.24 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_WoolKnit_Slate | 0.24 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 41 passed clean, 19 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1842_ChairPair_JacketAndBooks: texel_density: M_BM_FoodSkins: 2.69x the density its 1.0 m tile implies
* ORRA-1843_MarkingDesk_SideReturn: texel_density: M_BM_FoodSkins: 2.54x the density its 1.0 m tile implies
* ORRA-1844_WallBoard_LessonAndChart: texel_density: M_BM_SlateLessons: 0.373x the density its 1.8 m tile implies
* ORRA-1845_SortingCubby_BookTrolley: uv_area: 404 of 75481 triangles (0.54%) have no UV area
* ORRA-1845_SortingCubby_BookTrolley: texel_density: M_BM_NoticePaper_Sage: 8.69x the density its 0.6 m tile implies
* ORRA-1846_BellHouse_OnIronPost: texel_density: M_BM_RopeFibre: 2.91x the density its 0.125 m tile implies
* ORRA-1849_RouteGlobe_PinsAndThread: texel_density: M_BM_NoticePaper: 2.56x the density its 0.6 m tile implies; M_BM_DyedClothAtlas: 5.72x the density its 1.0 m tile implies
* ORRA-1855_DoseTray_FourCups: texel_density: M_BM_NoticePaper_Sage: 3.51x the density its 0.6 m tile implies; M_BM_NoticePaper_Buff: 3.51x the density its 0.6 m tile implies; M_BM_NoticePaper_Rose: 3.51x the density its 0.6 m tile implies
* ORRA-2341_PedestalDesk_SwingSeat: texel_density: M_BM_DyedClothAtlas: 2.09x the density its 1.0 m tile implies
* ORRA-2343_RollTopDesk_HalfOpen: texel_density: M_BM_DyedClothAtlas: 2.21x the density its 1.0 m tile implies; M_BM_StudyGlobe: 3.44x the density its 1.1 m tile implies
* ORRA-2842_LadderChair_StrapSeat: texel_density: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies
* ORRA-2844_PatchedBoard_ThreeSlates: texel_density: M_BM_SlateLessons: 0.435x the density its 1.8 m tile implies; M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies
* ORRA-2845_CrateCubby_Bolted: texel_density: M_BM_FoodSkins: 2.69x the density its 1.0 m tile implies
* ORRA-2846_BellBracket_SplicedBeam: texel_density: M_BM_RopeFibre: 2.79x the density its 0.125 m tile implies
* ORRA-2847_OddPegBoard_NewThird: texel_density: M_BM_RopeFibre: 3.59x the density its 0.125 m tile implies
* ORRA-2852_TrestleCot_TwoLacings: texel_density: M_BM_RopeFibre: 4.15x the density its 0.125 m tile implies
* ORRA-2853_RopeCurtain_LetDownCloth: texel_density: M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies
* ORRA-2855_WillowCase_OddStoppers: texel_density: M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-2858_MendedBench_OddHinges: texel_density: M_BM_RopeFibre: 3.15x the density its 0.125 m tile implies
* ORRA-2859_PatchworkBoard_ThreeWoods: texel_density: M_BM_PrintedCharts: 2.36x the density its 1.2 m tile implies; M_BM_RopeFibre: 4.31x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Mirror:** the door of `2354` uses `M_BM_MirrorSilvered`. As delivered it shows a painted reflection of a window; replace it with a reflective material if you have one.
* **Water** in `1847`, `1856` and `2856` uses `M_BM_WaterFilm` or the project's own still-water material.
* **Glow:** bulbs and the candle of `2857` use `M_BM_LampGlow`. No piece has a light of its own; lamps have a point named `light`.
* **Cloth:** the curtains `1853`, `2353` and `2853` are thin closed sheets without collision. They hang still; cloth simulation has to be added in Unreal.
* Slots ending in `_Replaced`, `_White`, `_Buff`, `_Sage`, `_Rose` and similar are tints of one texture set each; a material instance with another colour is enough.

## Pictures and signs
All charts, chalk drawings and notices were drawn for this project. They show strokes and simple pictures, no letters or figures of a real script. The globes carry the invented coastlines of `ORRA-0349`; they are **not** the map of
Orra. The small pictures on `1859` and `2347` (fish, leaf, house, wave, loaf, bell) and the leaf on `2357` stand for trades and places only, not for a belief or a group in the story. If the project has its own signs, tell us and they change.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small and hanging pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors, windows and the slate roof under the turret are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 19 files carry a notice (texture finer or coarser than the nominal tile on a small part (19), uv area (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Bells, doors, drawers, the roll-top, the swinging seat, the curtain arm and the pedals are posed and part of one mesh.
* **Papers, books and coats are part of the piece.** The same half-marked page in two schools is noticed at once: use each V4 piece once per place.
* **The clearances are advice for placing the pieces**, taken from their size and a body of 0.72 m width. They were not walked in Unreal.
* **The front of `2351` is a polygon.** It is made of flat tiles, which shows when you look straight down on it.
* **The bell turret `2346` has only been set on a plain stand-in roof** with the slope 3:4, not on a roof of Batch_008 or 020. Take the ridge tiles away under it.
* **Heavy pieces:** none; no mesh has more than 100,000 triangles.
* **Faces in one plane:** `1851` has one place of 56 cm2 on the inside of the counter where two boards with the same paint lie in one plane. It may shimmer when you look at it from the staff side.
