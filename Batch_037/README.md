# Batch_037 - School, clinic and community: compact and larger versions

Catalog rows **ORRA-0841 to ORRA-0860** (variant V2, small classroom or clinic) and **ORRA-1341 to ORRA-1360** (variant V3, larger community facility): 40 assets and one companion piece (the hall stool folded up). They
are the small and the large sister of the set `ORRA-0341` to `0360` (Batch_013).

None is a scaled copy. The compact pieces suit one room that is school, surgery or meeting place in turn: they fold, stack, hang on the wall or stand in a corner. The large ones serve many people at once: a bench
desk for five, a counter with two places, a trough for three, a table for eight readers. Large iron parts are the dark green iron of the project owner's concept pictures; the yard bell between two horns repeats the bell
of their harbour picture in small.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **On the floor:** z = 0 is the floor and the front is on -Y (Unreal: +Y). Free-standing pieces have the pivot in the middle of the footprint.
* **Seats and desks for pupils:** the pupil sits on the -Y side and looks to +Y. Turn the hall seats `1358` by 180 degrees to face a platform.
* **On a table:** `0848`, `0849`, `0850`, `0855`, `0857`, `1348` and `1355` stand on z = 0 as on a table top.
* **On the wall** the back is the plane y = 0. Heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0844` double board | 0.98 m (lower edge of the frame) |
| `0845` book pockets | 0.72 m (lower edge) |
| `0846` hand bell on its board | 1.30 m (lower edge) |
| `0854` first-aid cupboard | 1.40 m (lower edge) |
| `0859` notice case | 1.05 m (lower edge) |
| `1354` medicine cabinet | 1.40 m (lower edge; the towel rail hangs 0.36 m lower) |
| `0856` corner basin | floor point in the corner of the room; walls run along +X and -Y |
| `1353` curtain place, `1356` wash trough | floor point on the wall |

## Pieces that go together
* **Treatment place:** the examination table `1352` fits into the curtain place `1353` with its head to the wall (yaw -90 degrees). The ceiling rods end at 2.60 m; stretch or cut them for another room height.
* **Lecture room:** `1344` boards, `1343` demonstration desk 1.4 m in front of them, then rows of `1341` every 1.05 m or `1342` end to end every 1.98 m.
* **Hall:** `1357` platform and rows of `1358`; stools `0858` close the end of a row (same seat height).
* **Reading room:** `1360`, `1345` and `0860` take the class-room chair `ORRA-0342` or any other chair of the earlier sets.

## Sizes
| Row | Compact (V2) | Larger (V3) |
|---|---|---|
| 41 School desk | desk and seat in one for one pupil, 0.60 m | bench desk with five places, 2.60 m |
| 42 School chair | stack of four small chairs | three linked chairs with writing arms, 1.93 m |
| 43 Teacher's desk | writing cabinet with a flap, 0.78 m | demonstration desk with basin and wave trough, 2.44 m |
| 44 Slate board | wall board with two leaves, 0.96 m shut | two sliding boards in an iron frame, 2.90 m |
| 45 School books | cloth with nine pockets, 6 cm deep | book island with sixteen boxes and end seats, 2.54 m |
| 46 School bell | hand bell on a wall board | yard bell between two horns, 2.76 m high |
| 47 Coat rack | coat tree with nine pegs | two-sided stand with 32 hooks, 2.46 m |
| 48 Ink and quills | travelling writing box | tray with 24 wells and a filling can |
| 49 Globe | travelling globe of 12 cm in a box | floor globe of 90 cm with a lamp as sun |
| 50 Slate | two slates joined like a book | trolley with fifteen slates |
| 51 Clinic reception | standing desk with a register, 0.78 m | counter with two places and a wing, 2.96 m |
| 52 Examination cot | folding canvas couch | table on a cast base with a hand wheel |
| 53 Privacy curtain | folding screen, three leaves | curtain rail round a bed, 2.20 m |
| 54 Clinic cabinet | first-aid cupboard, 0.40 m | three glazed bays over nine drawers, 2.14 m |
| 55 Medicine bottles | healer's case with five bottles | stepped stand with jars, scale and mortar |
| 56 Clinic washbasin | corner basin with its own water tank | wash trough for three, 2.15 m |
| 57 Assembly lectern | table lectern with a lamp | platform with railing and speaker's desk |
| 58 Hall seating | folding stool, open and folded | four tip-up seats on cast standards |
| 59 Bulletin board | glazed notice case, 0.56 m | two-sided notice wall with lamps, 2.97 m |
| 60 Reading desk | reading place with side screens | table for eight readers, 3.70 m |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0841_PupilDesk_TipSeat | primary | 0.6 x 0.94 x 0.73 | one-off | 9,040 | 4 | floor point below the front edge of the desk; the pupil sits on -Y (Unreal: +Y) |
| ORRA-0842_StackedChairs_Four | primary | 0.4 x 0.57 x 0.9 | one-off | 9,840 | 2 | centre of the lowest chair at floor level; the seats open to -Y (Unreal: +Y) |
| ORRA-0843_DropFrontBureau_Open | primary | 0.84 x 0.89 x 1.37 | one-off | 15,576 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-0844_FoldingBoard_TwoLeaves | primary | 1.78 x 0.33 x 1.18 | one-off | 4,604 | 3 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge of the board, mount it at about 0.85 m |
| ORRA-0845_BookPockets_WallCloth | primary | 0.95 x 0.07 x 1.15 | one-off | 9,250 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge, mount it at about 0.45 m so that children reach the books |
| ORRA-0846_HandBell_WallBoard | primary | 0.26 x 0.14 x 0.37 | one-off | 8,600 | 1 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge, mount it at about 1.2 m |
| ORRA-0847_CoatTree_NinePegs | primary | 0.61 x 0.61 x 1.48 | one-off | 23,380 | 3 | centre at floor level |
| ORRA-0848_WritingBox_LeatherSlope | primary | 0.38 x 0.25 x 0.3 | one-off | 3,020 | 2 | centre of the underside |
| ORRA-0849_CaseGlobe_ReadingGlass | primary | 0.27 x 0.21 x 0.24 | one-off | 8,008 | 3 | centre of the underside of the box |
| ORRA-0850_SlateBook_TwoLeaves | primary | 0.34 x 0.19 x 0.09 | one-off | 6,424 | 2 | on the table, in the middle of the spine |
| ORRA-0851_StandingDesk_Register | primary | 0.78 x 0.81 x 1.23 | one-off | 21,380 | 2 | centre at floor level; the front is on -Y (Unreal: +Y); the clerk stands on -Y |
| ORRA-0852_FoldingCouch_CanvasLaced | primary | 1.98 x 0.73 x 0.71 | one-off | 23,432 | 2 | centre at floor level; the front is on -Y (Unreal: +Y); the head is on -X |
| ORRA-0853_FoldingScreen_ThreeLeaves | primary | 1.6 x 0.2 x 1.5 | one-off | 19,064 | 3 | floor, middle of the screen |
| ORRA-0854_FirstAidBox_LeafDoor | primary | 0.56 x 0.54 x 0.47 | one-off | 19,684 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge, mount it at 1.2 m |
| ORRA-0855_HealersCase_FiveBottles | primary | 0.36 x 0.18 x 0.27 | one-off | 16,232 | 2 | centre of the underside |
| ORRA-0856_CornerBasin_CopperTank | primary | 0.44 x 0.58 x 1.43 | one-off | 14,704 | 4 | in the corner of the room at floor level: one wall runs along +X, the other along -Y (Unreal: +X and +Y) |
| ORRA-0857_TableLectern_LampArm | primary | 0.48 x 0.34 x 0.45 | one-off | 2,956 | 2 | centre of the underside; the reader stands on -Y, the badge looks to +Y |
| ORRA-0858_HallStool_Slatted | primary | 0.36 x 0.36 x 0.46 | one-off | 2,776 | 2 | centre at floor level |
| ORRA-0858_HallStool_Folded | companion | 0.37 x 0.09 x 0.57 | one-off | 2,480 | 1 | lower edge, middle; it stands upright on its feet |
| ORRA-0859_NoticeCase_GlassDoor | primary | 0.62 x 0.32 x 0.83 | one-off | 4,530 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge, mount it at 1.05 m |
| ORRA-0860_ReadingCarrel_SideScreens | primary | 0.88 x 0.62 x 1.32 | one-off | 12,784 | 5 | centre at floor level; the front is on -Y (Unreal: +Y); the reader sits on -Y |
| ORRA-1341_BenchDesk_FivePlaces | primary | 2.6 x 1.08 x 0.87 | one-off | 14,600 | 4 | floor point below the front edge of the desk, middle; the pupils sit on -Y (Unreal: +Y) |
| ORRA-1342_LectureRow_WritingArms | primary | 1.87 x 0.69 x 0.83 | one-off | 11,704 | 5 | centre at floor level; the front is on -Y (Unreal: +Y); the seats open to -Y |
| ORRA-1343_DemonstrationDesk_WaveTrough | primary | 2.49 x 0.82 x 1.32 | one-off | 29,366 | 2 | centre at floor level; the front is on -Y (Unreal: +Y); the teacher stands on -Y, the class sits on +Y |
| ORRA-1344_SlidingBoards_IronFrame | primary | 2.91 x 0.92 x 2.94 | one-off | 16,484 | 5 | centre at floor level; the front is on -Y (Unreal: +Y); the class sits on -Y |
| ORRA-1345_BookIsland_EndSeats | primary | 2.53 x 0.83 x 1.24 | one-off | 54,304 | 3 | centre at floor level; both long sides are the same height and open |
| ORRA-1346_YardBell_TwoHorns | primary | 1.32 x 0.96 x 2.78 | one-off | 17,682 | 7 | centre at ground level; the rope hangs on -Y |
| ORRA-1347_HallCoatStand_TwoSides | primary | 2.53 x 0.84 x 1.83 | one-off | 84,100 | 3 | centre at floor level; both long sides are in use |
| ORRA-1348_InkTray_TwentyFourWells | primary | 0.94 x 0.34 x 0.27 | one-off | 23,800 | 4 | centre of the underside of the tray |
| ORRA-1349_FloorGlobe_SunLamp | primary | 1.83 x 1.21 x 1.54 | one-off | 29,556 | 5 | centre at floor level; the sun lamp stands on -X |
| ORRA-1350_SlateTrolley_ClassSet | primary | 1.03 x 0.4 x 0.73 | one-off | 23,360 | 2 | centre at floor level; the front is on -Y (Unreal: +Y) |
| ORRA-1351_ReceptionCounter_TwoPlaces | primary | 2.96 x 1.63 x 1.66 | one-off | 64,752 | 5 | floor, middle of the long counter; visitors stand on -Y (Unreal: +Y) |
| ORRA-1352_ExaminationTable_HandWheel | primary | 1.8 x 1.36 x 1.18 | one-off | 44,706 | 5 | centre at floor level; the front is on -Y (Unreal: +Y); the head is on -X |
| ORRA-1353_CurtainCubicle_CeilingRail | primary | 2.32 x 2.12 x 2.47 | one-off | 40,636 | 3 | floor point on the wall face (y = 0), middle of the cubicle; it stands out 2.05 m to -Y (Unreal: +Y); the three hangers need a ceiling at 2.60 m |
| ORRA-1354_DispensaryCabinet_ThreeBays | primary | 2.38 x 0.98 x 1.65 | one-off | 52,002 | 2 | on the wall face (y = 0), room side to -Y (Unreal: +Y); lower edge of the case, mount it at 0.95 m (the towel rail hangs 6 cm lower) |
| ORRA-1355_DrugJars_SteppedStand | primary | 1.36 x 0.63 x 0.76 | one-off | 34,752 | 3 | centre of the footprint on the counter |
| ORRA-1356_WashTrough_ThreePlaces | primary | 2.5 x 0.55 x 1.31 | one-off | 25,032 | 5 | on the wall face (y = 0), room side to -Y (Unreal: +Y); floor level, middle of the trough |
| ORRA-1357_SpeakersPlatform_Railing | primary | 2.4 x 2.18 x 1.75 | one-off | 35,194 | 8 | floor, middle of the platform; the audience is on -Y (Unreal: +Y), the steps are on +Y |
| ORRA-1358_TipSeatRow_Four | primary | 2.25 x 0.65 x 0.95 | one-off | 27,264 | 7 | centre at floor level; the front is on -Y (Unreal: +Y); the seats open to -Y |
| ORRA-1359_NoticeWall_ThreeBays | primary | 2.98 x 0.8 x 2.25 | one-off | 72,250 | 6 | centre at floor level; both sides are the same |
| ORRA-1360_ReadingTable_EightPlaces | primary | 3.7 x 1.36 x 1.39 | one-off | 36,488 | 6 | centre at floor level; readers sit on both long sides, 0.90 m apart |

### Notes per asset

* **ORRA-0841_PupilDesk_TipSeat**: Desk and seat in one piece for one pupil, 0.60 x 0.95 m, desk edge at 0.61 m: green cast side frames, sloped lid, ink well, slate, slatted seat with a back. It needs no chair and takes the room of a chair and half a desk.
* **ORRA-0842_StackedChairs_Four**: Four stacked chairs for small children, seat height 0.36 m, the stack is 0.90 m high: bent tube frames in green, wooden seats, one green, one blue. For single chairs use ORRA-0342; the stack is one mesh.
* **ORRA-0843_DropFrontBureau_Open**: Writing cabinet of a teacher for a small room, 0.78 x 0.42 m, 1.18 m high, the flap is open (0.83 m deep then): leather writing field, pigeon holes with papers and books, four drawers, candle and books on top.
* **ORRA-0844_FoldingBoard_TwoLeaves**: Wall board with two leaves that fold over the middle, 0.96 m wide shut and 1.75 m open, 0.92 m high: chalk drawings, chalk tray, wiper and a sponge on a string. The leaves stand open by 34 degrees. The drawings are parts of the picture M_BM_SchoolSlate.
* **ORRA-0845_BookPockets_WallCloth**: Hanging cloth with nine sewn pockets for school books, 0.84 x 1.10 m, only 6 cm deep: canvas with slate, sage and ochre pockets, about ten books and two slates showing their fronts, one pocket is empty.
* **ORRA-0846_HandBell_WallBoard**: Board beside the class door with a brass hand bell on a small shelf, a little bell on a hook and a cloth, 0.26 x 0.36 m. The bell can be heard, not rung: it is part of the mesh.
* **ORRA-0847_CoatTree_NinePegs**: Coat tree for a class room corner, 1.49 m high, 0.66 m across the feet: six pegs at 1.0 m for children and three at 1.34 m, three cloaks, a straw hat, an iron ring with a walking stick.
* **ORRA-0848_WritingBox_LeatherSlope**: Travelling writing box, 36 x 25 cm: sloped leather lid with a blank sheet and a pen, ink well with a quill, sand pot and three pens in the tray, brass corners and handles.
* **ORRA-0849_CaseGlobe_ReadingGlass**: Travelling globe, 12 cm across, in a wooden box lined with slate-blue cloth, the lid is open; a reading glass lies beside it. The globe can be lifted out only in the picture: it is one mesh. The coastlines are the free drawing of ORRA-0349 (M_BM_StudyGlobe), not a map of the game world.
* **ORRA-0850_SlateBook_TwoLeaves**: Two small slates joined like a book by brass rings, each 13.5 x 18.5 cm, with a chalk holder and a wool wiper on a string. One leaf lies flat, the other stands half open.
* **ORRA-0851_StandingDesk_Register**: Standing desk where one person signs patients in, 0.78 x 0.53 m, writing edge at 1.01 m, for a hall without room for ORRA-0351: sloping top with an open register, card box, bell, ink, two drawers and a cupboard with folded linen, right door open.
* **ORRA-0852_FoldingCouch_CanvasLaced**: Folding couch for home visits, 1.92 x 0.64 m, lying height about 0.58 m: two poles, three pairs of crossed legs, sage canvas laced underneath, a small pillow, a linen strip and a folded blanket. It is modelled open only.
* **ORRA-0853_FoldingScreen_ThreeLeaves**: Folding screen with three leaves, 1.60 m wide as it stands, 1.52 m high: wooden frames, green panels below, gathered linen on brass rods above, a towel over one leaf. It stands without wheels or feet and is one mesh.
* **ORRA-0854_FirstAidBox_LeafDoor**: Small first-aid cupboard, 0.40 x 0.46 m, 15 cm deep, the door stands open by 113 degrees: rolled bandages, four bottles, a covered pot, folded linen, instruments and a towel on the door. The door carries the leaf in a ring of ORRA-0351, our own neutral sign for care.
* **ORRA-0855_HealersCase_FiveBottles**: Leather case of a visiting healer, 36 x 15 cm, open: five stoppered bottles held by brass rings in a wooden rack, linen, a small mortar and six instruments strapped into the lid. Bottles are ceramic; nothing is lettered.
* **ORRA-0856_CornerBasin_CopperTank**: Hand basin for a room corner, 0.42 m along each wall, rim at 0.82 m, with tiles, a copper water tank of 13 litres on a shelf, one tap, a drain pipe, soap and a towel ring. It works without a water main.
* **ORRA-0857_TableLectern_LampArm**: Lectern to put on a table, 0.48 x 0.36 m, for small meetings: sloping top with an open book, a small lamp on a bent brass arm and the brass badge of ORRA-0357 (a low sun over two waves) on the side of the listeners.
* **ORRA-0858_HallStool_Slatted**: Folding stool for one person, 0.36 x 0.35 m, seat height 0.455 m like ORRA-0358, so stools can close the end of a bench row. The slats are nailed on two leather straps and fold up with the legs; ORRA-0858_HallStool_Folded shows it packed away.
* **ORRA-0858_HallStool_Folded**: ORRA-0858 folded, 0.36 m wide, 10 cm deep and 0.58 m high, the slats hang on both sides of the legs. Several can lean in a row against a wall.
* **ORRA-0859_NoticeCase_GlassDoor**: Small glazed notice case for a house front or a hallway, 0.56 x 0.83 m, 9 cm deep, green, with five notices on a slate-blue felt; the glass door stands a little open. The sheets come from the shared drawn notices (M_BM_NoticePaper).
* **ORRA-0860_ReadingCarrel_SideScreens**: Reading place for one person, 0.86 x 0.62 m, 1.32 m high, table top at 0.755 m: green side screens, a book rest with an open book, a shelf and a brass lamp. Several can stand side by side or back to back. Any chair of the set fits.
* **ORRA-1341_BenchDesk_FivePlaces**: Bench and desk in one for five older pupils, 2.60 x 1.09 m, desk edge at 0.75 m, seat at 0.445 m: three green cast frames, a sloped top with five ink wells, an open shelf with books. Rows stand 1.05 m apart. Pupils enter from the ends.
* **ORRA-1342_LectureRow_WritingArms**: Three linked chairs with writing arms for a lecture room, 1.93 m long, seat height 0.445 m: green bent tubes, wooden shells; two arms are down, the third is folded up. A scarf hangs over one back. Rows can be lined up end to end every 1.98 m.
* **ORRA-1343_DemonstrationDesk_WaveTrough**: Teacher's desk for showing experiments to a large class, 2.44 x 0.82 m, 0.90 m high: tiled top, basin with a brass swan-neck tap, a glass trough with a paddle that shows how waves run up a beach, a stand with a glass flask, two drawers, four doors and a knee space. The water uses the shared water material.
* **ORRA-1344_SlidingBoards_IronFrame**: Two large slate boards that slide up and down in a green iron frame, 2.90 m wide, 2.94 m high, each board 2.56 x 1.06 m, with ropes, pulleys and counterweights, chalk tray, wipers and a pointer. The drawings are parts of M_BM_SchoolSlate. The boards are fixed in the mesh. The feet have holes for floor screws.
* **ORRA-1345_BookIsland_EndSeats**: Book island for a shared reading room, 2.54 x 0.82 m with the two end seats, 1.24 m high: open on both sides, sixteen boxes with books, blankets and cubes, sloped tops that show about twenty covers, cushions on the seats. Leave 0.9 m all round.
* **ORRA-1346_YardBell_TwoHorns**: Bell for a school yard, 1.30 x 0.96 m, 2.76 m high: a bell of 41 cm between two curved green iron horns on an oval stone drum, with a small copper roof and a pull rope whose end hangs at 0.93 m. It repeats the horned bell of the owner's harbour picture in small. The bell does not move on its own.
* **ORRA-1347_HallCoatStand_TwoSides**: Free-standing coat stand for the hall of a school, 2.46 x 0.84 m, 1.81 m high, used from both sides: 32 brass hooks in two heights, benches, hat shelf of round bars, boot grid, six cloaks, hats, boots and two umbrellas.
* **ORRA-1348_InkTray_TwentyFourWells**: Ink for a whole class: carrying tray with places for 24 ceramic wells, two are out, one stands on the table; a clay filling can with a thin spout and a jar with seven quills, together 0.95 x 0.34 m. The wells fit the holes of the desks only by eye.
* **ORRA-1349_FloorGlobe_SunLamp**: Large floor globe, 0.90 m across, in a brass ring and a wooden horizon ring on four castors, 1.53 m high. A lamp on a fixed brass arm lights always the same side, to show why one side of the world has day, one has night and a ring between them has twilight. IMPORTANT: coastlines are the free drawing of ORRA-0349 (M_BM_StudyGlobe), not a map of the game world; the drawn day side of the texture must face the lamp (-X).
* **ORRA-1350_SlateTrolley_ClassSet**: Trolley with the slates of a class, 0.92 x 0.40 m, 0.75 m high: fifteen framed slates standing one behind the other, three places empty, bowls with sponges and a box of chalk below, a wiping cloth on the handle. The slates have the size of ORRA-0350.
* **ORRA-1351_ReceptionCounter_TwoPlaces**: Reception of a larger clinic, 2.96 m wide with a wing of 1.55 m, top at 1.04 m, two writing ledges at 1.23 m: two working places with a pane of glass between them, the brass leaf in a ring of ORRA-0351, drawers, linen, books and jars on the staff side. Staff enter at the open right end behind the counter; the wing stands against a wall.
* **ORRA-1352_ExaminationTable_HandWheel**: Examination table of a larger clinic, 2.0 x 0.68 m, lying height about 0.81 m: cast green base, three buttoned leather cushions, the head part raised by 36 degrees with a hand wheel, a linen strip from a roll, a blanket and a separate two-step stool in front (part of the mesh). It is modelled in one position.
* **ORRA-1353_CurtainCubicle_CeilingRail**: Curtain place for one bed in a ward, 2.20 x 2.05 m, rail at 2.05 m: brass rail with round corners, pleated sage curtains with a thin linen band above, the left one drawn back, a wall shelf with linen and hooks with a gown. Room for ORRA-1352. Only the rail has collision; the cloth is baked. The next place shares its side rail: repeat every 2.20 m and leave one side out.
* **ORRA-1354_DispensaryCabinet_ThreeBays**: Wall cabinet for the medicines of a clinic, 2.14 x 1.25 m, 0.35 m deep: three glazed bays with about ninety stoppered jars and bottles, blank labels, nine drawers with label holders, towel rail below; the right door stands open by 100 degrees. The leaf in a ring is the neutral sign of ORRA-0351.
* **ORRA-1355_DrugJars_SteppedStand**: Stepped stand with the ceramics of a dispensary, 1.36 x 0.60 m, 0.75 m high: four large lidded jars and a stoneware jar with a tap and a beaker under it, six medium jars, nine bottles, a brass powder scale and a mortar. All labels are blank paper. For a counter of 0.65 m depth, for example ORRA-1354 above it.
* **ORRA-1356_WashTrough_ThreePlaces**: Wash trough for three people side by side, 2.15 m wide, rim at 0.88 m, 0.53 m deep: ceramic trough on green cast brackets, tiled wall, two copper supply pipes, mixers with long levers that can be moved with the elbow, shower heads, drains and a roller towel at the left. The tiles need a wall behind them.
* **ORRA-1357_SpeakersPlatform_Railing**: Platform for a speaker in a hall, 2.40 x 1.60 m plus two steps behind, floor at 0.34 m, railing 0.88 m above it: speaker's desk with an open book, lamp, water jug and the brass sign of ORRA-0357 (a low sun over two waves), slate-blue cloth on the front rail. The way up is open on the whole back side; steps of 11 cm.
* **ORRA-1358_TipSeatRow_Four**: Row of four hall seats that tip up, 2.22 x 0.62 m, 0.93 m high, seat height 0.445 m: green cast standards with wooden arm rests, bent wooden seats, the two middle ones down, the outer ones up. Rows can share an end standard: repeat every 2.16 m. Leave 0.85 m between rows. Floor bolts are modelled.
* **ORRA-1359_NoticeWall_ThreeBays**: Notice wall for the entrance hall of a community house, 2.97 x 0.80 m, 2.25 m high, used from both sides: three bays with about 45 pinned sheets, a leaflet shelf and six small lamps. The sheets come from the shared drawn notices (M_BM_NoticePaper), no readable words.
* **ORRA-1360_ReadingTable_EightPlaces**: Library table for eight readers, 3.70 x 1.36 m, 0.76 m high, lamps to 1.39 m: green cast trestles, a double row of about 150 books along the middle, four brass lamps with long green shades, leather pads, open books and paper. Any chair of the set fits; leave 1.0 m behind the chairs.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SchoolSlate | 1.6 | 2048 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_StudyGlobe | 1.1 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 27 passed clean, 14 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0841_PupilDesk_TipSeat: texel_density: M_BM_SchoolSlate: 2.79x the density its 1.6 m tile implies
* ORRA-0845_BookPockets_WallCloth: texel_density: M_BM_SchoolSlate: 2.36x the density its 1.6 m tile implies
* ORRA-0846_HandBell_WallBoard: texel_density: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies
* ORRA-0849_CaseGlobe_ReadingGlass: texel_density: M_BM_StudyGlobe: 4.24x the density its 1.1 m tile implies
* ORRA-0850_SlateBook_TwoLeaves: texel_density: M_BM_SchoolSlate: 3.71x the density its 1.6 m tile implies
* ORRA-0856_CornerBasin_CopperTank: pivot: origin is 0.390 m outside the bounds
* ORRA-0857_TableLectern_LampArm: uv_area: 16 of 2956 triangles (0.54%) have no UV area
* ORRA-0858_HallStool_Folded: pivot: origin is 0.011 m outside the bounds
* ORRA-1341_BenchDesk_FivePlaces: texel_density: M_BM_SchoolSlate: 2.6x the density its 1.6 m tile implies
* ORRA-1344_SlidingBoards_IronFrame: texel_density: M_BM_SchoolSlate: 0.49x the density its 1.6 m tile implies; M_BM_RopeFibre: 4.08x the density its 0.125 m tile implies
* ORRA-1346_YardBell_TwoHorns: texel_density: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies
* ORRA-1350_SlateTrolley_ClassSet: texel_density: M_BM_SchoolSlate: 2.27x the density its 1.6 m tile implies
* ORRA-1353_CurtainCubicle_CeilingRail: pivot: origin is 0.132 m outside the bounds
* ORRA-1356_WashTrough_ThreePlaces: pivot: origin is 0.220 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Lamp bulbs** (`0857`, `0860`, `1349`, `1351`, `1357`, `1359`, `1360`) use `M_BM_LampGlow`: emissive colour, about 6 to 10. Real light comes from a spot or point light on the light points in the manifest.
* **Glass** (`0859`, `1343`, `1351`, `1354`) uses the clear pane material: Translucent or Masked, whichever the project uses for windows.
* **Water** in the wave trough `1343` uses the standing-water material of Batch_010.
* **Chalk drawings** come from `M_BM_SchoolSlate`, notices from `M_BM_NoticePaper`. Both are drawn pictures without readable words.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show ten furnished places with the finished
meshes; walls, floors, beams, paving and plain tables are stand-ins and not part of the delivery. The chairs in the reading room are `ORRA-0342` of Batch_013.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the furnished places (the reading room also needs `Batch_013.blend`, otherwise it is drawn without chairs).

## Tests
* **Re-import:** all 41 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **The study globes `0849` and `1349`** carry a free drawing, not a map of the game world. If the project has a map of the planet, replace the texture `T_BM_StudyGlobe_BC`.
* **The floor globe with its lamp** shows a world that always turns the same side to its sun: a day side, a night side and a ring of twilight. It follows the brief (a tidally locked planet) and adds nothing else. The day
  side of the texture must face the lamp (-X).
* **Signs:** the leaf in a ring (clinic) and the low sun over two waves (community hall) are the neutral signs introduced in Batch_013. They stand for no group of the story.
* **Bottles and jars** carry blank labels; nothing says what is in them.

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Sliding boards, bells, tip-up seats, the hand wheel, doors and curtains are modelled in one pose.
* **Books, coats, slates and jars are part of each mesh** and cannot be picked up one by one.
* **Cloth is stiff.** Curtains, coats and towels are baked shapes.
* **Curtain place `1353`:** only the rail has collision, so a character walks through the cloth.
* **Heavy pieces:** the coat stand `1347`, the notice wall `1359`, the counter `1351` and the book island `1345` have many small parts. Use Nanite, or a reduced LOD for distance.
