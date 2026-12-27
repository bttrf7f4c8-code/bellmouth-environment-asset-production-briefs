# Batch_066 - Signs and civic marks: sheltered, exposed to the weather, mended

Catalog rows **ORRA-1981 to 2000** (variant V4, sheltered mounting), **ORRA-2481 to 2500** (V5, weather-exposed marker and mount) and **ORRA-2981 to 3000** (V6, older sign with replaced panels or restored):
60 assets, 114 meshes. They continue `ORRA-0481` to `0500` (Batch_016) and the footpath and large versions (Batch_043).

None is a recoloured copy of an earlier sign. The purpose of a row stays the same, the object is another one:
* **V4, sheltered:** each sign brings its own roof, niche, hood or glass: a bench with a shake roof, a lantern niche, a wall cabinet, a half-round window over a door.
* **V5, exposed:** nothing that wind can lift and nothing that rots at the foot: open letters, slats, slung stones, cast caps, springs, stays, sandbags.
* **V6, old and mended:** a new course of stone, a scarfed post, letters in six materials, a gear wheel with a recast piece. What was sound was kept, and every new part can be told from the old.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the ground, z = 0, in the middle of the post, base or barrier. Feet and stones reach 0.05 to 0.25 m below z = 0, so they also stand on uneven ground.
* **Wall pieces:** on the wall face (y = 0) in the middle of the sign, body towards -Y. The "Pivot" column says where it differs. Hang them at the height given in the note.
* **Flags and cloth:** at the upper corner by the pole; the cloth runs along +X.
* The better side looks to -Y in Blender (Unreal: +Y).

## What each row is
| Row | Sheltered (V4) | Exposed (V5) | Mended (V6) |
|---|---|---|---|
| 81 Welcome to the district | bench with roof and board | open letters on a low wall | stone with one renewed course |
| 82 Harbour cooperative | hanger in an arcade, brass letters | slats and an iron fish | stern of a boat, one new plank |
| 83 Market arrow | wall arrow under an awning | open arrow of iron bars | post with scarfed foot, new tip |
| 84 River crossing | niche with a glazed bridge | cutwater stone with level marks | broken stone, cramped together |
| 85 Farm road | post with a thatched hat | stone with a hole, iron arrows | gate post with new boards |
| 86 Trail marker | tent of shakes | tripod with a slung stone | post with old paint bands |
| 87 Street number | stone shelf with a lantern | corner stone, lead plates | odd tiles, one digit new |
| 88 District map | wall cabinet, two doors | cast relief on a stone table | stand with a patched roof |
| 89 Berth number | roundel hung from a pipe | cap on a pile head | two planks, old number struck out |
| 90 Ferry times | glazed case | slates in a wired frame | frame with three new fields |
| 91 Clinic hours | shell-shaped copper hood | enamel board on springs | old shutter leaf |
| 92 School letters | porch with letter blocks | block post with a pinwheel | letters in six materials |
| 93 Library | half-round window | stone book | book with a keyed-in board |
| 94 Crafts emblem | shadow box with real tools | open wheel on wall bolts | gear wheel, recast piece |
| 95 Water sign | niche with a copper drop | mark in the paving | patched copper drop |
| 96 Keep-off verge | woven hurdle | stones and chain | spliced willow hoops |
| 97 Road closure | three-sided roller | iron grid with sandbags | leaning door leaf |
| 98 Plot number | desk with a copper lid | cairn with a red pennant | stone with a new plate |
| 99 Research meridian | vault with an angle instrument | mast with wind cups | pillar with a bronze collar |
| 100 Civic flag | banner on a crossbar | torn flag on a stayed pole | patched flag, scarfed pole |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1981_WelcomeBench_ShakeRoof | primary | 3.43 x 1.81 x 2.92 | one-off | 30,974 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-1981_WelcomeBench_Blank | companion | 3.36 x 1.81 x 2.92 | one-off | 25,410 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-1982_CooperativeHanger_BrassLetters | primary | 2.56 x 0.08 x 0.84 | one-off | 20,800 | 1 | underside of the beam or vault, z = 0, middle of the piece; it hangs down from there |
| ORRA-1982_CooperativeHanger_Blank | companion | 2.56 x 0.08 x 0.84 | one-off | 9,920 | 1 | underside of the beam or vault, z = 0, middle of the piece; it hangs down from there |
| ORRA-1983_MarketArrow_StripedAwning | primary | 1.38 x 0.48 x 0.76 | one-off | 7,456 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y); the arrow points along +X; middle of the board |
| ORRA-1983_MarketArrow_Blank | companion | 1.38 x 0.48 x 0.76 | one-off | 5,596 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y); the arrow points along +X; middle of the board |
| ORRA-1984_CrossingNiche_GlazedBridge | primary | 1.69 x 1.01 x 1.91 | one-off | 21,428 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-1984_CrossingNiche_Blank | companion | 1.69 x 1.01 x 1.91 | one-off | 17,392 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-1985_FarmPost_ThatchedHat | primary | 1.16 x 1.01 x 2.7 | one-off | 16,476 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); four arrows at 6, 158, -32 and 215 degrees (Blender yaw) |
| ORRA-1986_TrailTent_ShakeSides | primary | 2.29 x 1.12 x 2.45 | one-off | 14,796 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-1987_LanternNumber_StoneShelf | primary | 0.66 x 0.37 x 0.56 | one-off | 4,848 | 4 | wall line y = 0, underside of the stone shelf above the door; the sign faces -Y (Unreal: +Y) |
| ORRA-1987_LanternNumber_Blank | companion | 0.66 x 0.37 x 0.56 | one-off | 4,384 | 4 | wall line y = 0, underside of the stone shelf above the door; the sign faces -Y (Unreal: +Y) |
| ORRA-1988_MapCabinet_TwoDoors | primary | 1.89 x 0.7 x 1.05 | one-off | 24,788 | 3 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the map |
| ORRA-1988_MapCabinet_Empty | companion | 1.89 x 0.7 x 1.05 | one-off | 24,776 | 3 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the map |
| ORRA-1988_MapCabinet_MapSheet | companion | 1.1 x 0.01 x 0.7 | one-off | 12 | 0 | same origin as ORRA-1988_MapCabinet_TwoDoors: put both at the same place |
| ORRA-1989_BerthRoundel_PipeHung | primary | 0.56 x 0.59 x 1.07 | one-off | 21,860 | 2 | underside of the beam or vault, z = 0, middle of the piece; it hangs down from there; the two faces look to -Y and +Y |
| ORRA-1989_BerthRoundel_Blank | companion | 0.56 x 0.59 x 1.07 | one-off | 21,020 | 2 | underside of the beam or vault, z = 0, middle of the piece; it hangs down from there; the two faces look to -Y and +Y |
| ORRA-1990_FerryCase_SlidingGlass | primary | 1.68 x 0.19 x 1.32 | one-off | 19,872 | 3 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the glass |
| ORRA-1991_ClinicShell_CopperHood | primary | 0.87 x 0.41 x 1.11 | one-off | 19,044 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-1991_ClinicShell_Blank | companion | 0.87 x 0.41 x 1.11 | one-off | 16,576 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-1992_SchoolPorch_LetterBlocks | primary | 2.74 x 0.98 x 1.67 | one-off | 20,846 | 5 | wall line y = 0, middle of the piece, underside of the lowest beam (z = 0); the brackets reach 0.07 m lower |
| ORRA-1992_SchoolPorch_Blank | companion | 2.75 x 0.98 x 1.67 | one-off | 18,930 | 5 | wall line y = 0, middle of the piece, underside of the lowest beam (z = 0); the brackets reach 0.07 m lower |
| ORRA-1993_LibraryFanlight_GiltLetters | primary | 1.44 x 0.12 x 0.72 | one-off | 11,636 | 1 | wall face y = 0 is the back of the frame, middle of the sill; the glass rises from z = 0 |
| ORRA-1993_LibraryFanlight_Blank | companion | 1.44 x 0.12 x 0.72 | one-off | 9,548 | 1 | wall face y = 0 is the back of the frame, middle of the sill; the glass rises from z = 0 |
| ORRA-1994_CraftsShadowBox_RealTools | primary | 0.93 x 0.25 x 1.06 | one-off | 8,952 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the wheel |
| ORRA-1995_WaterNiche_CopperDrop | primary | 0.83 x 0.47 x 1.27 | one-off | 16,612 | 5 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the back slab (1.20 m high) |
| ORRA-1996_VergeHurdle_WovenArc | primary | 2.17 x 0.7 x 1.19 | one-off | 33,040 | 4 | on the ground, middle of the planted hollow; the woven side faces -Y (Unreal: +Y) |
| ORRA-1997_ClosureRoller_ThreeSided | primary | 0.88 x 0.48 x 0.52 | one-off | 7,104 | 2 | middle of the board in height, y = 0 is the front of the gate |
| ORRA-1997_ClosureRoller_Housing | companion | 0.84 x 0.48 x 0.52 | one-off | 3,216 | 2 | middle of the board in height, y = 0 is the front of the gate; same origin for `ORRA-1997_ClosureRoller_Housing` and the two boards |
| ORRA-1997_ClosureRoller_Board | companion | 0.83 x 0.18 x 0.2 | one-off | 3,888 | 1 | middle of the board in height, y = 0 is the front of the gate; same origin for `ORRA-1997_ClosureRoller_Housing` and the two boards |
| ORRA-1997_ClosureRoller_BoardBlank | companion | 0.83 x 0.17 x 0.2 | one-off | 1,996 | 1 | middle of the board in height, y = 0 is the front of the gate; same origin for `ORRA-1997_ClosureRoller_Housing` and the two boards |
| ORRA-1998_PlotDesk_CopperLid | primary | 0.84 x 0.74 x 1.63 | one-off | 7,082 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-1998_PlotDesk_Blank | companion | 0.85 x 0.64 x 1.63 | one-off | 6,618 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-1999_MeridianVault_AngleInstrument | primary | 1.05 x 0.78 x 1.92 | one-off | 14,932 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-1999_MeridianVault_Blank | companion | 1.01 x 0.74 x 1.91 | one-off | 11,652 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-2000_HallBanner_Crossbar | primary | 2.1 x 0.21 x 1.34 | one-off | 15,382 | 2 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), axis of the crossbar |
| ORRA-2000_HallBanner_BracketOnly | companion | 2.1 x 0.21 x 0.74 | one-off | 4,496 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), axis of the crossbar |
| ORRA-2000_HallBanner_FlatCloth | companion | 1.65 x 0 x 1.1 | one-off | 4,136 | 0 | middle of the upper edge; the cloth hangs down in the plane y = 0 |
| ORRA-2481_WelcomeWall_OpenLetters | primary | 3.84 x 1.09 x 1.36 | one-off | 20,724 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2481_WelcomeWall_Blank | companion | 3.77 x 1.04 x 1 | one-off | 15,912 | 1 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2482_CooperativeSlats_IronFish | primary | 1.72 x 0.15 x 0.86 | one-off | 11,232 | 2 | axis of the railing's top rail (y = 0, z = 0), middle of the sign; it faces -Y (Unreal: +Y) |
| ORRA-2482_CooperativeSlats_Blank | companion | 1.72 x 0.15 x 0.86 | one-off | 5,792 | 2 | axis of the railing's top rail (y = 0, z = 0), middle of the sign; it faces -Y (Unreal: +Y) |
| ORRA-2483_MarketBars_OpenArrow | primary | 1.63 x 0.73 x 3.09 | one-off | 10,262 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-2483_MarketBars_Blank | companion | 1.64 x 0.66 x 3.09 | one-off | 7,918 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-2484_CrossingCutwater_LevelMarks | primary | 1.29 x 1.4 x 1.31 | one-off | 17,170 | 1 | centre of the foot at ground level; the nose with the level marks points to -Y (upstream), the plate looks to +Y (Unreal: -Y) |
| ORRA-2484_CrossingCutwater_Blank | companion | 1.24 x 1.39 x 1.31 | one-off | 13,134 | 1 | centre of the foot at ground level; the nose with the level marks points to -Y (upstream), the plate looks to +Y (Unreal: -Y) |
| ORRA-2485_FarmHoleStone_IronArrows | primary | 1.13 x 0.89 x 1.32 | one-off | 7,840 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); arrows to both sides |
| ORRA-2486_TrailTripod_SlungStone | primary | 2.12 x 1.7 x 2.62 | one-off | 13,430 | 5 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2487_LaneCornerStone_LeadPlates | primary | 0.69 x 0.67 x 1.23 | one-off | 5,934 | 1 | inner corner of the stone is the house corner: the faces x = -0.22 and y = +0.22 stand against the building; lane sides face -Y and +X (Unreal: +Y and +X) |
| ORRA-2487_LaneCornerStone_Blank | companion | 0.7 x 0.68 x 1.23 | one-off | 5,014 | 1 | inner corner of the stone is the house corner: the faces x = -0.22 and y = +0.22 stand against the building; lane sides face -Y and +X (Unreal: +Y and +X) |
| ORRA-2488_ReliefTable_CastCoast | primary | 1.17 x 1.2 x 1.02 | one-off | 16,664 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the ridge side of the relief points to +Y |
| ORRA-2488_ReliefTable_WithoutPlate | companion | 1.18 x 1.22 x 0.94 | one-off | 5,124 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the ridge side of the relief points to +Y |
| ORRA-2488_ReliefTable_Plate | companion | 1.04 x 1.04 x 0.08 | one-off | 11,204 | 1 | middle of the underside of the plate rim, lies on the table at 0.84 m (same yaw as the table) |
| ORRA-2489_BerthPileCap_FourNumbers | primary | 0.42 x 0.46 x 1.93 | one-off | 8,230 | 3 | axis of the pile, deck or quay level z = 0; the pile reaches 0.30 m lower and joins the piles of the harbour batches (0.30 m thick) |
| ORRA-2489_BerthPileCap_Blank | companion | 0.42 x 0.46 x 1.93 | one-off | 5,574 | 3 | axis of the pile, deck or quay level z = 0; the pile reaches 0.30 m lower and joins the piles of the harbour batches (0.30 m thick) |
| ORRA-2490_FerrySlates_WiredFrame | primary | 1.38 x 0.79 x 2.04 | one-off | 12,842 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2491_ClinicSpringStand_Enamel | primary | 0.78 x 0.48 x 1.15 | one-off | 11,772 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the back is the same |
| ORRA-2491_ClinicSpringStand_Blank | companion | 0.78 x 0.48 x 1.15 | one-off | 9,540 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the back is the same |
| ORRA-2492_SchoolPinwheel_BlockPost | primary | 0.78 x 0.7 x 2.83 | one-off | 15,246 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); same from the back |
| ORRA-2492_SchoolPinwheel_Post | companion | 0.85 x 0.74 x 2.71 | one-off | 11,470 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); same from the back |
| ORRA-2492_SchoolPinwheel_PostBlank | companion | 0.89 x 0.75 x 2.71 | one-off | 7,638 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); same from the back |
| ORRA-2492_SchoolPinwheel_Wheel | companion | 0.62 x 0.05 x 0.62 | one-off | 3,776 | 1 | hub on its axis; it turns about the Y axis |
| ORRA-2493_LibraryStoneBook_LeadLines | primary | 1.35 x 0.86 x 0.99 | one-off | 12,222 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the reader stands at -Y |
| ORRA-2493_LibraryStoneBook_Blank | companion | 1.25 x 0.83 x 0.99 | one-off | 10,134 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the reader stands at -Y |
| ORRA-2494_CraftsOpenWheel_WallBolts | primary | 0.98 x 0.14 x 0.97 | one-off | 5,040 | 5 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the wheel |
| ORRA-2495_WaterPavingMark_BronzeDrop | primary | 1.12 x 1.12 x 0.16 | one-off | 7,046 | 1 | paving level (z = 0), middle of the disc; the arrow points along +X |
| ORRA-2496_VergeChain_BronzeLeaf | primary | 3.24 x 1.16 x 0.72 | one-off | 12,240 | 5 | on the ground at the middle stone; the path runs along X on the -Y side |
| ORRA-2497_ClosureGrid_Sandbags | primary | 2.19 x 0.85 x 1.28 | one-off | 29,412 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2497_ClosureGrid_NoEntry | companion | 2.19 x 0.85 x 1.28 | one-off | 28,024 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2498_PlotCairn_RedPennant | primary | 1.21 x 1.19 x 1.94 | one-off | 12,364 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2498_PlotCairn_Blank | companion | 1.19 x 1.21 x 1.94 | one-off | 11,900 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2499_MeridianMast_WindCups | primary | 2.69 x 2.51 x 3.67 | one-off | 14,510 | 6 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2499_MeridianMast_WithoutCups | companion | 2.67 x 2.51 x 3.62 | one-off | 11,534 | 6 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2499_MeridianMast_WithoutCupsBlank | companion | 2.67 x 2.52 x 3.62 | one-off | 9,378 | 6 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2499_MeridianMast_Cups | companion | 0.4 x 0.44 x 0.11 | one-off | 2,976 | 1 | hub on the mast's axis; it turns about the Z axis |
| ORRA-2500_QuayFlag_TornEdge | primary | 3.63 x 3.19 x 6.62 | one-off | 15,148 | 6 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the flag flies along +X |
| ORRA-2500_QuayFlag_PoleOnly | companion | 2.66 x 3.19 x 6.61 | one-off | 7,912 | 6 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the flag flies along +X |
| ORRA-2500_QuayFlag_TornCloth | companion | 2.11 x 0.07 x 1.4 | one-off | 6,596 | 0 | upper corner at the pole; the cloth runs along +X and hangs down |
| ORRA-2981_WelcomeStele_RenewedCourse | primary | 2.21 x 1.31 x 2.13 | one-off | 17,706 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2981_WelcomeStele_Blank | companion | 2.22 x 1.25 x 2.13 | one-off | 12,142 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2982_CooperativeTransom_NewPlank | primary | 2.15 x 0.13 x 0.97 | one-off | 17,092 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-2982_CooperativeTransom_Blank | companion | 2.15 x 0.13 x 0.97 | one-off | 11,652 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-2983_MarketPost_ScarfedFoot | primary | 1.77 x 0.74 x 2.87 | one-off | 10,162 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-2983_MarketPost_Blank | companion | 1.72 x 0.72 x 2.87 | one-off | 6,442 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the arrow points along +X |
| ORRA-2984_CrossingStone_CrampedBreak | primary | 1.59 x 0.87 x 1.4 | one-off | 11,462 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2984_CrossingStone_Blank | companion | 1.64 x 0.9 x 1.39 | one-off | 7,426 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2985_FarmGatepost_NewBoards | primary | 1.26 x 1.03 x 1.86 | one-off | 7,034 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); two boards point along +X, one along -X |
| ORRA-2986_TrailPost_OldPaintBands | primary | 0.82 x 0.83 x 1.64 | one-off | 13,190 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2987_LaneTiles_OddPair | primary | 0.42 x 0.04 x 0.36 | one-off | 7,948 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the plate |
| ORRA-2987_LaneTiles_Blank | companion | 0.42 x 0.04 x 0.36 | one-off | 7,484 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the plate |
| ORRA-2988_MapStand_PatchedRoof | primary | 2.29 x 1.39 x 2.46 | one-off | 12,890 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2988_MapStand_WithoutSheet | companion | 2.3 x 1.4 x 2.46 | one-off | 12,878 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2989_BerthPlanks_Renumbered | primary | 0.94 x 0.09 x 0.56 | one-off | 5,460 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-2989_BerthPlanks_Blank | companion | 0.94 x 0.09 x 0.56 | one-off | 4,628 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-2990_FerryStand_RenewedFields | primary | 1.78 x 0.66 x 2.54 | one-off | 18,290 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2990_FerryStand_Blank | companion | 1.83 x 0.68 x 2.54 | one-off | 15,174 | 4 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2991_ClinicShutter_HoursPanel | primary | 0.61 x 0.08 x 1.36 | one-off | 6,524 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the leaf |
| ORRA-2991_ClinicShutter_Blank | companion | 0.61 x 0.08 x 1.36 | one-off | 5,408 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the leaf |
| ORRA-2992_SchoolLetters_SixMaterials | primary | 2.3 x 0.08 x 0.74 | one-off | 6,326 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-2992_SchoolLetters_Blank | companion | 2.3 x 0.06 x 0.73 | one-off | 4,356 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), middle of the board |
| ORRA-2993_LibraryBook_KeyedBoard | primary | 0.07 x 1.17 x 0.96 | one-off | 12,592 | 3 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), at the lower bolt of the bracket |
| ORRA-2993_LibraryBook_Blank | companion | 0.07 x 1.17 x 0.96 | one-off | 8,416 | 3 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), at the lower bolt of the bracket |
| ORRA-2994_CraftsWheel_RecastSegment | primary | 0.93 x 0.17 x 0.93 | one-off | 3,952 | 1 | centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y), centre of the wheel |
| ORRA-2995_WaterDrop_PatchedCopper | primary | 0.96 x 0.85 x 2.15 | one-off | 15,046 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2996_VergeHoops_SplicedWillow | primary | 2.18 x 0.53 x 0.8 | one-off | 10,734 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2997_ClosureDoor_LeaningLeaf | primary | 0.93 x 0.92 x 1.77 | one-off | 8,444 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2997_ClosureDoor_NoEntry | companion | 0.93 x 0.92 x 1.78 | one-off | 7,056 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2998_PlotStone_NewNumberPlate | primary | 1.1 x 1 x 1.13 | one-off | 7,288 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2998_PlotStone_Blank | companion | 1.14 x 0.9 x 1.13 | one-off | 5,776 | 2 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2999_MeridianPillar_BronzeCollar | primary | 1.58 x 1.54 x 2.31 | one-off | 11,874 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-2999_MeridianPillar_Blank | companion | 1.56 x 1.55 x 2.31 | one-off | 9,718 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y) |
| ORRA-3000_PatchedFlag_ScarfedPole | primary | 2.1 x 0.92 x 4.89 | one-off | 24,692 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the flag flies along +X |
| ORRA-3000_PatchedFlag_PoleOnly | companion | 1 x 0.88 x 4.89 | one-off | 4,732 | 3 | centre of the foot at ground level; the sign faces -Y (Unreal: +Y); the flag flies along +X |
| ORRA-3000_PatchedFlag_ClothOnly | companion | 1.65 x 0.01 x 1.1 | one-off | 19,480 | 0 | upper corner at the pole; the cloth runs along +X and hangs down |

### Notes per asset

* **ORRA-1981_WelcomeBench_ShakeRoof**: Welcome sign as a place to rest on the road into town: a boarded panel between two oak posts under a shake roof 3.3 m long, a bench on two stones in front of it. The roof keeps rain off panel and bench. Raised letters: WELCOME TO BELLMOUTH.
* **ORRA-1981_WelcomeBench_Blank**: Welcome sign as a place to rest on the road into town: a boarded panel between two oak posts under a shake roof 3.3 m long, a bench on two stones in front of it. The roof keeps rain off panel and bench. Panel without letters.
* **ORRA-1982_CooperativeHanger_BrassLetters**: Sign of the harbour cooperative for the arcade: a varnished board 2.6 m long hung on two brass rods, the same on both sides, so people read it from both ends of the walk. Lower edge 0.84 m below the beam: beam at 3.2 m or higher. Raised brass letters: HARBOR COOPERATIVE.
* **ORRA-1982_CooperativeHanger_Blank**: Sign of the harbour cooperative for the arcade: a varnished board 2.6 m long hung on two brass rods, the same on both sides, so people read it from both ends of the walk. Lower edge 0.84 m below the beam: beam at 3.2 m or higher. Without letters.
* **ORRA-1983_MarketArrow_StripedAwning**: Market arrow for a house wall under its own small striped awning with a scalloped edge. Hang the board at 2.3 m; the awning stands out 0.46 m. The arrow points along +X. Raised letters: MARKET.
* **ORRA-1983_MarketArrow_Blank**: Market arrow for a house wall under its own small striped awning with a scalloped edge. Hang the board at 2.3 m; the awning stands out 0.46 m. The arrow points along +X. Board without the word.
* **ORRA-1984_CrossingNiche_GlazedBridge**: Wayside niche of limestone before a crossing: the glazed picture of a bridge is protected in the depth of the niche, a small lantern hangs in front of it, slate covers the head. The arrow on the brass plate points along +X. Letters on the plate: RIVER CROSSING.
* **ORRA-1984_CrossingNiche_Blank**: Wayside niche of limestone before a crossing: the glazed picture of a bridge is protected in the depth of the niche, a small lantern hangs in front of it, slate covers the head. The arrow on the brass plate points along +X. Plate without words.
* **ORRA-1985_FarmPost_ThatchedHat**: Farm road post at a meeting of field tracks: four painted arrows with an ear of barley, a leaf, a drop and a house, kept dry by a thatched straw hat 0.86 m across. No words; the arrows are part of the mesh, turn the whole post to fit the place.
* **ORRA-1986_TrailTent_ShakeSides**: Trail board in a small tent of shakes, 2.4 m high and 2 m across its feet: four crossed poles, roofs that come down to knee height against driving rain, a seat of three field stones. Peak, the pale-red-pale trail band and three empty cards for distances. No words.
* **ORRA-1987_LanternNumber_StoneShelf**: House number that is lit from behind: a square lantern below a stone shelf over the door, the figures stand on two bars in front of the pane. Underside of the shelf at 2.7 m, clear height 2.2 m. Shows the number 27.
* **ORRA-1987_LanternNumber_Blank**: House number that is lit from behind: a square lantern below a stone shelf over the door, the figures stand on two bars in front of the pane. Underside of the shelf at 2.7 m, clear height 2.2 m. Lantern without figures.
* **ORRA-1988_MapCabinet_TwoDoors**: Town map in a wall cabinet with two doors, for a passage or a station hall. Open, the leaves show seven empty cards on the left and six pictograms with cards on the right; a small lamp sits under the copper hood. Middle of the map at 1.5 m. With the map sheet.
* **ORRA-1988_MapCabinet_Empty**: Town map in a wall cabinet with two doors, for a passage or a station hall. Open, the leaves show seven empty cards on the left and six pictograms with cards on the right; a small lamp sits under the copper hood. Middle of the map at 1.5 m. Without the sheet; `ORRA-1988_MapCabinet_MapSheet` fits at the same origin.
* **ORRA-1988_MapCabinet_MapSheet**: Loose map sheet on a thin board for the map cabinet, 1.10 x 0.70 m, one material slot, UV 0 to 1. The drawing is a made-up coast, not Bellmouth: swap the texture when the map is final.
* **ORRA-1989_BerthRoundel_PipeHung**: Berth number for the roofed part of the harbour: an enamelled disc 0.54 m across on a pipe below the beam, readable from land and water, lit from both sides by two small shades. Shows the number 5.
* **ORRA-1989_BerthRoundel_Blank**: Berth number for the roofed part of the harbour: an enamelled disc 0.54 m across on a pipe below the beam, readable from land and water, lit from both sides by two small shades. Disc without a number.
* **ORRA-1990_FerryCase_SlidingGlass**: Ferry timetable behind glass for a waiting room: seven lines with four empty cards each, two sliding sashes in green iron (the right one stands open), a shelf for booklets below. Middle of the glass at 1.55 m. No words and no times: pictures head the columns.
* **ORRA-1991_ClinicShell_CopperHood**: Clinic board beside a door under a fluted copper shell 0.8 m wide with a small lamp: cup sign, three cards for hours with a bell, a house (home visits) and a leaf (remedies), a blue flap on brass hinges at the bottom. Middle of the board at 1.5 m. Letters: CLINIC, and OPEN on the flap.
* **ORRA-1991_ClinicShell_Blank**: Clinic board beside a door under a fluted copper shell 0.8 m wide with a small lamp: cup sign, three cards for hours with a bell, a house (home visits) and a leaf (remedies), a blue flap on brass hinges at the bottom. Middle of the board at 1.5 m. No words.
* **ORRA-1992_SchoolPorch_LetterBlocks**: Porch roof over a school door: two wall posts with braces, a shaked gable 2.7 m wide that stands out 0.92 m, six painted blocks on the front beam, a hand-rung bell behind them with a red pull. Set it with z = 0 at 1.75 m above the step: the front beam then lies at 2.4 m, the pull ends at 1.7 m. The blocks spell SCHOOL.
* **ORRA-1992_SchoolPorch_Blank**: Porch roof over a school door: two wall posts with braces, a shaked gable 2.7 m wide that stands out 0.92 m, six painted blocks on the front beam, a hand-rung bell behind them with a red pull. Set it with z = 0 at 1.75 m above the step: the front beam then lies at 2.4 m, the pull ends at 1.7 m. Blocks without letters.
* **ORRA-1993_LibraryFanlight_GiltLetters**: Half-round window over the library door, 1.32 m wide: oak frame, iron bars, an open book on the sill and letters carried by fine brass rods behind the porch front. Fits a round-headed opening of 1.32 m, or stands as a blind arch on the wall. One-sided letters. Gilt letters along the arch: LIBRARY.
* **ORRA-1993_LibraryFanlight_Blank**: Half-round window over the library door, 1.32 m wide: oak frame, iron bars, an open book on the sill and letters carried by fine brass rods behind the porch front. Fits a round-headed opening of 1.32 m, or stands as a blind arch on the wall. One-sided letters. Glass without letters.
* **ORRA-1994_CraftsShadowBox_RealTools**: Emblem of the crafts cooperative for a doorway, as a glazed eight-sided box 0.94 m across: real tools (hammer, brush, chisel, pliers, file, shears) round a brass wheel with fourteen teeth, six spools of yarn between them, a small copper hood above. Middle at 2.7 m over a door or 1.6 m beside it. No words.
* **ORRA-1995_WaterNiche_CopperDrop**: Marker for a public tap as a small stone niche on the wall: a hammered copper drop hangs before blue and green tiles, a basin with wet pebbles below it. The thin sheet of water uses `M_BM_WaterFilm`. Middle at 1.6 m. No words, no pipe: it shows the way to a tap, it is none.
* **ORRA-1996_VergeHurdle_WovenArc**: Marker for young planting beside a path: a woven willow hurdle bent into an arc 1.7 m wide keeps wind and feet away, an oval plate with a leaf is lashed to it. A little grass and hedge planting belongs to it; both move in the wind (second UV set). No words.
* **ORRA-1997_ClosureRoller_ThreeSided**: Closing sign for a service gate or railing: a three-sided board turns under a small green iron roof and shows CLOSED on red, a wrench for work in progress, or an arrow for free passage. The two hooks at the back go over a rail. Raised letters on the red side: CLOSED.
* **ORRA-1997_ClosureRoller_Housing**: Housing of the turning gate sign alone. 
* **ORRA-1997_ClosureRoller_Board**: Three-sided board of the turning gate sign alone, with axle and crank; it turns about the X axis through (0, -0.16, 0): 120 degrees for each side. Raised letters on the red side: CLOSED.
* **ORRA-1997_ClosureRoller_BoardBlank**: Three-sided board of the turning gate sign alone, with axle and crank; it turns about the X axis through (0, -0.16, 0): 120 degrees for each side. No word on the red side.
* **ORRA-1998_PlotDesk_CopperLid**: Post at the edge of a building plot with a sloping desk: under a copper-covered lid (open, on a brass stay) lies the drawing of the plot, four pins hold it. The drawing is only an example. Number plate: 12.
* **ORRA-1998_PlotDesk_Blank**: Post at the edge of a building plot with a sloping desk: under a copper-covered lid (open, on a brass stay) lies the drawing of the plot, four pins hold it. The drawing is only an example. Number plate without figures.
* **ORRA-1999_MeridianVault_AngleInstrument**: Station on the research trail: a brass angle instrument with thirteen marks and a pointer, sheltered by a barrel roof of copper on four brass posts; below it the sign of the meridian line and an arrow board. The pointer is part of the mesh. Letters: MERIDIAN and TRAIL.
* **ORRA-1999_MeridianVault_Blank**: Station on the research trail: a brass angle instrument with thirteen marks and a pointer, sheltered by a barrel roof of copper on four brass posts; below it the sign of the meridian line and an arrow board. The pointer is part of the mesh. Boards without words.
* **ORRA-2000_HallBanner_Crossbar**: Civic banner for a hall or a covered passage without wind: it hangs by nine loops from a crossbar 1.9 m long, with fringe, cords and tassels. Crossbar at 3.2 m. The cloth is part of the mesh and hangs still.
* **ORRA-2000_HallBanner_BracketOnly**: Civic banner for a hall or a covered passage without wind: it hangs by nine loops from a crossbar 1.9 m long, with fringe, cords and tassels. Crossbar at 3.2 m. Bracket without cloth; `ORRA-2000_HallBanner_FlatCloth` fits below the bar: its upper edge 32 mm below the axis, 0.17 m from the wall.
* **ORRA-2000_HallBanner_FlatCloth**: The banner alone, flat, 1.65 x 1.10 m, 44 x 22 quads, for cloth simulation: pin the upper edge. Same civic picture as the flags of the earlier batches. No collision.
* **ORRA-2481_WelcomeWall_OpenLetters**: Town name at the roadside for an open, windy place: a dry-stone wall 3.6 m long and 0.54 m high carries open copper letters, 0.35 m high, on an iron rail. Wind and rain go through them; from behind they read mirrored. Letters: BELLMOUTH.
* **ORRA-2481_WelcomeWall_Blank**: Town name at the roadside for an open, windy place: a dry-stone wall 3.6 m long and 0.54 m high carries an iron rail for letters; without letters.
* **ORRA-2482_CooperativeSlats_IronFish**: Sign of the harbour cooperative for an open quay railing: three silver-grey slats with gaps for the wind, two iron uprights that grip the top rail (up to 58 mm thick) from both sides, a fish cut from iron plate, two empty cards for today's catch. Raised letters: HARBOR COOPERATIVE.
* **ORRA-2482_CooperativeSlats_Blank**: Sign of the harbour cooperative for an open quay railing: three silver-grey slats with gaps for the wind, two iron uprights that grip the top rail (up to 58 mm thick) from both sides, a fish cut from iron plate, two empty cards for today's catch. Slats without letters.
* **ORRA-2483_MarketBars_OpenArrow**: Market arrow for an open square by the sea: a cast post, an arrow of flat bars and a basket of iron rods. Nothing on it catches the wind. Underside of the arrow 1.88 m above ground: keep it over planting or at the edge of the walk. Open letters: MARKET; mirrored from behind.
* **ORRA-2483_MarketBars_Blank**: Market arrow for an open square by the sea: a cast post, an arrow of flat bars and a basket of iron rods. Nothing on it catches the wind. Underside of the arrow 1.88 m above ground: keep it over planting or at the edge of the walk. Arrow without letters.
* **ORRA-2484_CrossingCutwater_LevelMarks**: Stone at a river crossing that floods: pointed plan like a bridge pier so that flood water and driftwood slide past, 1.17 m high. Bronze lines on the nose show the water level every 10 cm, the wide one at 50 cm. The plate on the back shows a bridge and an arrow. Letters: RIVER CROSSING.
* **ORRA-2484_CrossingCutwater_Blank**: Stone at a river crossing that floods: pointed plan like a bridge pier so that flood water and driftwood slide past, 1.17 m high. Bronze lines on the nose show the water level every 10 cm, the wide one at 50 cm. The plate on the back shows a bridge and an arrow. No words.
* **ORRA-2485_FarmHoleStone_IronArrows**: Farm track marker made to last in open fields: a lichened field stone 1.14 m high with a drilled hole, through it an iron axle with two painted iron arrows (grain to the right, vegetables to the left). The nut can be loosened to turn them; here they are one mesh. No words.
* **ORRA-2486_TrailTripod_SlungStone**: Trail marker for bare, stormy ground where no post can be dug in: three silver-grey poles lashed at 2 m, held down by a stone in a rope sling. Two arrow boards on a cross pole (the pass one way, houses the other), each with an empty card for the walking time. No words.
* **ORRA-2487_LaneCornerStone_LeadPlates**: Corner stone at the entrance of a lane, 1.06 m high: it guards the house corner against cart wheels and carries the lane number on both street sides, on lead plates set into the stone. Shows the number 14 twice.
* **ORRA-2487_LaneCornerStone_Blank**: Corner stone at the entrance of a lane, 1.06 m high: it guards the house corner against cart wheels and carries the lane number on both street sides, on lead plates set into the stone. Plates without figures.
* **ORRA-2488_ReliefTable_CastCoast**: Map to touch, for a viewpoint in wind and rain: a cast plate 1.04 m across with the coast in relief lies on a turned limestone table 0.84 m high. Nothing on it can fade or tear. The red stud means `you are here`. The coast is made up, not Bellmouth: replace the plate when the map is final.
* **ORRA-2488_ReliefTable_WithoutPlate**: Limestone table of the relief map without its plate; `ORRA-2488_ReliefTable_Plate` lies on it at 0.84 m. 
* **ORRA-2488_ReliefTable_Plate**: Cast relief plate of the map table alone, 1.04 m across. The coast is made up, not Bellmouth: replace the plate when the map is final.
* **ORRA-2489_BerthPileCap_FourNumbers**: Berth number as a cast-iron cap on the head of a pile: it keeps rain out of the end grain and shows the number to all four sides, so skippers and people on the pier read it from anywhere. With mooring ring and a rope fender. Shows the number 8 on four sides.
* **ORRA-2489_BerthPileCap_Blank**: Berth number as a cast-iron cap on the head of a pile: it keeps rain out of the end grain and shows the number to all four sides, so skippers and people on the pier read it from anywhere. With mooring ring and a rope fender. Enamel plates without numbers.
* **ORRA-2490_FerrySlates_WiredFrame**: Ferry board for an open landing stage: five roof slates wired with copper into an iron frame with stays. Chalk writing (or a decal) goes on the free part of each slate; rain washes it off and nothing swells or rots. A picture at the left of each line, a ferry of bent bar above. No words, no times.
* **ORRA-2491_ClinicSpringStand_Enamel**: Clinic board that stands on the pavement in the wind: an enamelled panel on two steel springs above an iron base 0.78 m wide; it nods in a gust and stands up again. Same on both sides, three empty cards for hours. The arrow points along +X on the front and along -X on the back, seen by the reader always to the right. Letters: CLINIC.
* **ORRA-2491_ClinicSpringStand_Blank**: Clinic board that stands on the pavement in the wind: an enamelled panel on two steel springs above an iron base 0.78 m wide; it nods in a gust and stands up again. Same on both sides, three empty cards for hours. The arrow points along +X on the front and along -X on the back, seen by the reader always to the right. No words.
* **ORRA-2492_SchoolPinwheel_BlockPost**: School sign for a windy corner: painted blocks down a white post, a copper pinwheel on top that a class could have made. The blocks read SCHOOL from top to bottom on both sides.
* **ORRA-2492_SchoolPinwheel_Post**: School sign for a windy corner: painted blocks down a white post, a copper pinwheel on top that is left out here; `ORRA-2492_SchoolPinwheel_Wheel` belongs at (0, -0.135, 2.42). The blocks read SCHOOL from top to bottom on both sides.
* **ORRA-2492_SchoolPinwheel_PostBlank**: School sign for a windy corner: painted blocks down a white post, a copper pinwheel on top that is left out here; `ORRA-2492_SchoolPinwheel_Wheel` belongs at (0, -0.135, 2.42). Blocks without letters.
* **ORRA-2492_SchoolPinwheel_Wheel**: Pinwheel of the school post alone, 0.6 m across, eight copper blades, bright and green in turn. Turn it about the Y axis; at the post it belongs at (0, -0.135, 2.42).
* **ORRA-2493_LibraryStoneBook_LeadLines**: Open book of limestone on a plinth in front of the library: pages with lead lines (no text), a copper ribbon, basalt covers. The sloping pages let rain run off to the front. Letters on the bronze plate: LIBRARY.
* **ORRA-2493_LibraryStoneBook_Blank**: Open book of limestone on a plinth in front of the library: pages with lead lines (no text), a copper ribbon, basalt covers. The sloping pages let rain run off to the front. Plate without letters.
* **ORRA-2494_CraftsOpenWheel_WallBolts**: Emblem of the crafts cooperative for a gable in the weather: a cut iron wheel 0.98 m across with eighteen teeth stands 0.1 m off the wall on four bolts, so rain and wind pass behind it. Inside it a hammer, shears, a brass wrench and two woven threads. Sunlight throws its shadow on the wall. No words.
* **ORRA-2495_WaterPavingMark_BronzeDrop**: Way mark to the next public tap, let into the paving: a slightly domed stone with a bronze drop, waves and an arrow, a lead-lined drain ring, ten wedges of limestone and basalt around it, 1.12 m across. Highest point 23 mm above the paving, no edge to stumble over. Cut a hole of 0.56 m radius into the paving or lay it on terrain. No words.
* **ORRA-2496_VergeChain_BronzeLeaf**: Edge of a planted verge that people must not cross, for open coast: three field stones, a galvanised chain between eye bolts leaded into them, a bronze leaf on the middle stone. 3.1 m long; the chain hangs 0.2 to 0.4 m above the ground. No words.
* **ORRA-2497_ClosureGrid_Sandbags**: Barrier for a work site on the open quay: a grid of green iron rods 1.9 m wide that wind passes through, sandbags on its feet, a red plate lashed on with tarred cord. Panels stand side by side. Raised letters: CLOSED.
* **ORRA-2497_ClosureGrid_NoEntry**: Barrier for a work site on the open quay: a grid of green iron rods 1.9 m wide that wind passes through, sandbags on its feet, a red plate lashed on with tarred cord. Panels stand side by side. Plate with the no-entry sign instead of a word.
* **ORRA-2498_PlotCairn_RedPennant**: Marker for a building plot on a bare, windy slope: six flat field stones piled round an iron rod, an enamel plate at eye level of a sitting surveyor, a red pennant that shows the corner from far off. Shows the number 12.
* **ORRA-2498_PlotCairn_Blank**: Marker for a building plot on a bare, windy slope: six flat field stones piled round an iron rod, an enamel plate at eye level of a sitting surveyor, a red pennant that shows the corner from far off. Plate without a number.
* **ORRA-2499_MeridianMast_WindCups**: Wind station of the research line on open rock: an iron mast 3.4 m high with three stays, copper wind cups, a vane and a box with the counter; its plate serves as the way mark. Stays reach 1.32 m out. Letters: MERIDIAN.
* **ORRA-2499_MeridianMast_WithoutCups**: Wind station of the research line on open rock: an iron mast 3.4 m high with three stays, copper wind cups, a vane and a box with the counter; its plate serves as the way mark. The cups are left out: `ORRA-2499_MeridianMast_Cups` belongs at (0, 0, 3.415). Stays reach 1.32 m out. Letters: MERIDIAN.
* **ORRA-2499_MeridianMast_WithoutCupsBlank**: Wind station of the research line on open rock: an iron mast 3.4 m high with three stays, copper wind cups, a vane and a box with the counter; its plate serves as the way mark. The cups are left out: `ORRA-2499_MeridianMast_Cups` belongs at (0, 0, 3.415). Stays reach 1.32 m out. No words.
* **ORRA-2499_MeridianMast_Cups**: Wind cups of the meridian mast alone, 0.5 m across: three copper half shells on brass arms. Turn it about the Z axis; at the mast it belongs at (0, 0, 3.415).
* **ORRA-2500_QuayFlag_TornEdge**: Flag pole for the end of an open quay: painted timber 6.5 m high in a cast socket, three wire stays with tension screws, halyard on a cleat. The flag is torn at its free edge by the constant wind; it is frozen in the wind here.
* **ORRA-2500_QuayFlag_PoleOnly**: Flag pole for the end of an open quay: painted timber 6.5 m high in a cast socket, three wire stays with tension screws, halyard on a cleat. Without a flag; `ORRA-2500_QuayFlag_TornCloth` belongs at (0.075, 0, 6.24).
* **ORRA-2500_QuayFlag_TornCloth**: The torn flag alone, flat, 2.10 x 1.40 m, 44 x 24 quads plus loose threads, for cloth simulation: pin the vertices at x = 0. No collision.
* **ORRA-2981_WelcomeStele_RenewedCourse**: Old welcome stone of the district, 2 m high: the head with the civic mark and the foot are original, the course between them had crumbled and was cut anew; the paler stone shows it. Iron cramps at the sides, an old crack run full of lead. Bronze letters: WELCOME TO BELLMOUTH.
* **ORRA-2981_WelcomeStele_Blank**: Old welcome stone of the district, 2 m high: the head with the civic mark and the foot are original, the course between them had crumbled and was cut anew; the paler stone shows it. Iron cramps at the sides, an old crack run full of lead. New course without letters.
* **ORRA-2982_CooperativeTransom_NewPlank**: Sign of the harbour cooperative made from the stern of a retired boat, 2.1 m wide: green planks under a cream sheer strake, one replaced by new timber, the rudder irons still in place. Painted wooden letters HARBOR COOPERATIVE; one of them was lost and replaced in brass.
* **ORRA-2982_CooperativeTransom_Blank**: Sign of the harbour cooperative made from the stern of a retired boat, 2.1 m wide: green planks under a cream sheer strake, one replaced by new timber, the rudder irons still in place. No letters.
* **ORRA-2983_MarketPost_ScarfedFoot**: Market sign that has been mended more than once: the rotten foot of the post was cut away and new oak scarfed on with two iron bands, the broken arrow tip renewed and held by dovetail keys, a new brace fitted. MARKET on both sides; one letter per side is a copper replacement.
* **ORRA-2983_MarketPost_Blank**: Market sign that has been mended more than once: the rotten foot of the post was cut away and new oak scarfed on with two iron bands, the broken arrow tip renewed and held by dovetail keys, a new brace fitted. Board without letters.
* **ORRA-2984_CrossingStone_CrampedBreak**: River-crossing stone that once broke in two: joined with lead and two iron cramps and set on a new foot, the mended break runs straight between picture and writing. A brass arrow was added later. Lead letters: RIVER CROSSING.
* **ORRA-2984_CrossingStone_Blank**: River-crossing stone that once broke in two: joined with lead and two iron cramps and set on a new foot, the mended break runs straight between picture and writing. A brass arrow was added later. No words.
* **ORRA-2985_FarmGatepost_NewBoards**: An old gate post kept as a farm sign, 1.7 m high; the pintles still show where the gate hung. Two of the three boards are new, the ochre one is from the earlier sign. Pictures for grain, vegetables and the farm shop; the strokes count the minutes in fives.
* **ORRA-2986_TrailPost_OldPaintBands**: Trail post that generations have marked: a white ring, over it a red band and under it the remains of older ochre and white paint, a copper disc with the peak from the present keepers. The rotten foot is splinted with a new oak stake and iron wire. 1.5 m high.
* **ORRA-2987_LaneTiles_OddPair**: House number of odd tiles, 0.42 m wide: only one digit of the old glazed pair is left, the other was made anew by hand in red clay; the rest of the frame is filled with spare tiles. Shows 27.
* **ORRA-2987_LaneTiles_Blank**: House number of odd tiles, 0.42 m wide: only one digit of the old glazed pair is left, the other was made anew by hand in red clay; the rest of the frame is filled with spare tiles. Without digits, for own numbers.
* **ORRA-2988_MapStand_PatchedRoof**: District map stand that has been kept going for a long time: one post with a new foot, one new board and top rail, a cracked pane held by lead tape, a copper patch and a field of new shakes on the mossy roof. 2.4 m high. The map is a separate sheet with its picture on UV 0 to 1.
* **ORRA-2988_MapStand_WithoutSheet**: District map stand that has been kept going for a long time: one post with a new foot, one new board and top rail, a cracked pane held by lead tape, a copper patch and a field of new shakes on the mossy roof. 2.4 m high. Without the map sheet, 1.24 x 0.78 m; put your own in front of the boards.
* **ORRA-2989_BerthPlanks_Renumbered**: Berth board made of one old and one new ship's plank, 0.94 m wide. The old painted number is struck out in red, the valid one stands on an enamel disc screwed over it. Old 4, now 6.
* **ORRA-2989_BerthPlanks_Blank**: Berth board made of one old and one new ship's plank, 0.94 m wide. The old painted number is struck out in red, the valid one stands on an enamel disc screwed over it. Without numbers, for your own.
* **ORRA-2990_FerryStand_RenewedFields**: Ferry timetable stand, 2.4 m high: the old timber frame with one new rail and one new board; three of the five rows carry new enamel fields, two are still the painted ones. Every row has a sign for the direction and four card holders for the times. The cards are empty. Letters: RIVER FERRY.
* **ORRA-2990_FerryStand_Blank**: Ferry timetable stand, 2.4 m high: the old timber frame with one new rail and one new board; three of the five rows carry new enamel fields, two are still the painted ones. Every row has a sign for the direction and four card holders for the times. The cards are empty. No words.
* **ORRA-2991_ClinicShutter_HoursPanel**: Sign of the clinic made from an old shutter leaf, 0.56 x 1.36 m: louvres above, two of them new; an enamelled panel below with three empty card holders for the hours. Still on its old hinges. Letters: CLINIC.
* **ORRA-2991_ClinicShutter_Blank**: Sign of the clinic made from an old shutter leaf, 0.56 x 1.36 m: louvres above, two of them new; an enamelled panel below with three empty card holders for the hours. Still on its old hinges. No word.
* **ORRA-2992_SchoolLetters_SixMaterials**: School sign 2.3 m wide on two old boards and one new: every lost letter was made anew by the class that was in the workshop that year, so painted wood, brass, oak, slate-blue wood, fired clay and copper stand side by side. Letters: SCHOOL.
* **ORRA-2992_SchoolLetters_Blank**: School sign 2.3 m wide on two old boards and one new: every lost letter was made anew by the class that was in the workshop that year, so painted wood, brass, oak, slate-blue wood, fired clay and copper stand side by side. Boards and bell without letters.
* **ORRA-2993_LibraryBook_KeyedBoard**: Hanging sign of the library, 1.17 m out from the wall: a wooden book whose middle board is new and keyed in with dovetails; four letters on each side were lost and are copper now. The broken arm of the bracket is held by a copper sleeve. LIBRARY across the open pages, both sides.
* **ORRA-2993_LibraryBook_Blank**: Hanging sign of the library, 1.17 m out from the wall: a wooden book whose middle board is new and keyed in with dovetails; four letters on each side were lost and are copper now. The broken arm of the bracket is held by a copper sleeve. Book without letters.
* **ORRA-2994_CraftsWheel_RecastSegment**: Sign of the craft yard, 0.94 m across: a real cast gear wheel with sixteen teeth. Three of them broke away with a piece of the rim; the piece was cast anew in bronze and is held by two steel keys. A hammer and a chisel lie across the hub. No words.
* **ORRA-2995_WaterDrop_PatchedCopper**: Water sign that shows the way to the well: a hollow copper drop, dented and mended with two riveted patches, on a post with a new foot and brass bands. The arrow is a separate brass plate. 2.0 m high.
* **ORRA-2996_VergeHoops_SplicedWillow**: Low border of willow hoops round planted ground, 2.0 m long: two hoops are new and still brown, two broken ones are splinted with a rod and cord, the rest is weathered grey. The small board asks people to keep off by pictures: a leaf and a planted plot.
* **ORRA-2997_ClosureDoor_LeaningLeaf**: An old door leaf used as a barrier: it leans on two struts weighted with a stone. One board is bare and one is new; the green paint, hinges and ring handle are those of the door. Red plate with the letters CLOSED. An arrow points to the way round.
* **ORRA-2997_ClosureDoor_NoEntry**: An old door leaf used as a barrier: it leans on two struts weighted with a stone. One board is bare and one is new; the green paint, hinges and ring handle are those of the door. A red plate with the no-entry sign. An arrow points to the way round.
* **ORRA-2998_PlotStone_NewNumberPlate**: Old boundary stone of a garden plot, 0.8 m high: the plots were numbered anew, so a plate of fresh limestone was let into the mossy stone and fixed with brass cramps; the struck-out old number is still there below. A survey peg with a red head stands beside it. Old 5, now 38.
* **ORRA-2998_PlotStone_Blank**: Old boundary stone of a garden plot, 0.8 m high: the plots were numbered anew, so a plate of fresh limestone was let into the mossy stone and fixed with brass cramps; the struck-out old number is still there below. A survey peg with a red head stands beside it. Without numbers.
* **ORRA-2999_MeridianPillar_BronzeCollar**: Measuring pillar of the research line, 1.9 m high: it broke in two and was joined again with a bronze collar, slightly turned; the head was cut anew. Brass disc with the meridian sign, on top a plate with a sighting line and pin. Lead letters: MERIDIAN.
* **ORRA-2999_MeridianPillar_Blank**: Measuring pillar of the research line, 1.9 m high: it broke in two and was joined again with a bronze collar, slightly turned; the head was cut anew. Brass disc with the meridian sign, on top a plate with a sighting line and pin. No words.
* **ORRA-3000_PatchedFlag_ScarfedPole**: Flag pole of a small town square, 4.8 m high: the pole has a new foot joined to the old painted part with a long scarf and three copper bands, on a stone base with a renewed upper block. The flag is patched in four places with other cloth, stitched on both sides; it is frozen in a light wind.
* **ORRA-3000_PatchedFlag_PoleOnly**: Flag pole of a small town square, 4.8 m high: the pole has a new foot joined to the old painted part with a long scarf and three copper bands, on a stone base with a renewed upper block. Without a flag; `ORRA-3000_PatchedFlag_ClothOnly` belongs at (0.06, 0, 4.56).
* **ORRA-3000_PatchedFlag_ClothOnly**: The patched flag alone, flat, 1.65 x 1.10 m, 40 x 20 quads plus patches with stitches, for cloth simulation: pin the vertices at x = 0. No collision.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CivicFlag | None | 1024 px |  |
| M_BM_ClothStripedYellow | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCeramic_LeafGreen | 0.5 | 1024 px | 0.8 x 1.02 x 0.58, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_SlateBlue | 0.5 | 1024 px | 0.3 x 0.43 x 0.56, everywhere |
| M_BM_GlazedCream_White | 0.5 | 1024 px | 1.22 x 1.26 x 1.32, everywhere |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_IronPaintRusted | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Clay | 1.0 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_LinenOat_Washed | 1.0 | 1024 px | 1.1 x 1.14 x 1.18, everywhere |
| M_BM_MapSheet | None | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedOchre | 0.125 | 512 px | 1.3 x 0.82 x 0.3, everywhere |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_RopeFibre_Tarred | 0.125 | 512 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SignField | None | 1024 px |  |
| M_BM_SignPaintBlue | 1.0 | 1024 px |  |
| M_BM_SignPaintGreen | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 91 passed clean, 23 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1985_FarmPost_ThatchedHat: texel_density: M_BM_RopeFibre: 3.02x the density its 0.125 m tile implies
* ORRA-1986_TrailTent_ShakeSides: texel_density: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies
* ORRA-1988_MapCabinet_MapSheet: pivot: origin is 0.020 m outside the bounds
* ORRA-1994_CraftsShadowBox_RealTools: texel_density: M_BM_DyedClothAtlas: 4.32x the density its 1.0 m tile implies
* ORRA-1996_VergeHurdle_WovenArc: texel_density: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies
* ORRA-1997_ClosureRoller_Board: pivot: origin is 0.047 m outside the bounds
* ORRA-1997_ClosureRoller_BoardBlank: pivot: origin is 0.047 m outside the bounds
* ORRA-1999_MeridianVault_AngleInstrument: degenerate_triangles: 2 of 14932 triangles have (near) zero area
* ORRA-1999_MeridianVault_Blank: degenerate_triangles: 2 of 11652 triangles have (near) zero area
* ORRA-2481_WelcomeWall_OpenLetters: texel_density: M_BM_JointGrit: 0.333x the density its 1.0 m tile implies
* ORRA-2481_WelcomeWall_Blank: texel_density: M_BM_JointGrit: 0.333x the density its 1.0 m tile implies
* ORRA-2497_ClosureGrid_Sandbags: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-2497_ClosureGrid_NoEntry: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-2499_MeridianMast_WindCups: degenerate_triangles: 2 of 14510 triangles have (near) zero area
* ORRA-2499_MeridianMast_WithoutCups: degenerate_triangles: 2 of 11534 triangles have (near) zero area
* ORRA-2499_MeridianMast_WithoutCupsBlank: degenerate_triangles: 2 of 9378 triangles have (near) zero area
* ORRA-2500_QuayFlag_TornEdge: texel_density: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies
* ORRA-2500_QuayFlag_PoleOnly: texel_density: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies
* ORRA-2996_VergeHoops_SplicedWillow: texel_density: M_BM_RopeFibre: 4.49x the density its 0.125 m tile implies
* ORRA-2999_MeridianPillar_BronzeCollar: degenerate_triangles: 2 of 11874 triangles have (near) zero area
* ORRA-2999_MeridianPillar_Blank: degenerate_triangles: 2 of 9718 triangles have (near) zero area
* ORRA-3000_PatchedFlag_ScarfedPole: texel_density: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies
* ORRA-3000_PatchedFlag_PoleOnly: texel_density: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Words, numbers and pictures
* **Every sign with words has a companion without them** (names ending in `_Blank`, `_NoEntry`, `_BoardBlank` or `_WithoutPlate`), so other words or another language can be used. Card holders and slates are empty on purpose.
* Words used: BELLMOUTH, WELCOME TO, HARBOR, COOPERATIVE, MARKET, RIVER CROSSING, RIVER FERRY, CLINIC, SCHOOL, LIBRARY, OPEN, CLOSED, MERIDIAN, TRAIL. They were all used on signs in earlier batches or are plain descriptions of the place.
* Letters, pictograms and the civic mark (ring, low sun, two waves) are our own drawings, the same as in Batches 013, 015, 016 and 043. The letters are raised geometry, not textures.
* **The emblem in the concept pictures (a circle over the horned bell tower) is not used here**, because we do not know what it stands for. Tell us if it should replace the civic mark.
* The coast on the map sheet and the relief table is made up and **does not show Bellmouth**. Replace the picture or the plate when the real map is final.

## Parts that belong together
* **Turning parts:** `ORRA-2492_SchoolPinwheel_Wheel` turns about Y, `ORRA-2499_MeridianMast_Cups` about Z, `ORRA-1997_ClosureRoller_Board` about X. The full piece shows them in place; for movement use the version without the part and add it. Positions are in the notes.
* **Cloth:** the flags and the banner are frozen in a wind or hang still. The flat versions (`..._FlatCloth`, `..._TornCloth`, `..._ClothOnly`) are for cloth simulation. Pin the vertices at x = 0.
* **Rows of a kind:** closure grids, verge hurdles, chains and hoops stand side by side; the connection points are in the manifest.

## Materials to set up by hand
* **Glass:** `M_BM_LampGlass` (`1984`, `1987`, `1994`) and `M_BM_PaneGlass` (`1990`, `1993`, `2988`) have no texture. For a see-through material switch Nanite off on these meshes or split the glass off (`UNREAL_IMPORT.md`, 4c).
* **Lamps:** the flames and bulbs in `1984`, `1987`, `1988`, `1989` and `1991` use `M_BM_LampGlow` (emissive). The FBX has no light; add a warm point light of low strength at the lamp.
* Slots ending in `_Replaced`, `_Silver`, `_Tarred`, `_White` and similar are tints of one texture set each. The exact colours are in the materials table above and, for all batches, in `MATERIAL_TINTS.csv` (`UNREAL_IMPORT.md`, 4d).

## Using them
* **Do not mix the three states at one place without a reason.** V4 fits arcades, passages and yards, V5 the quay, the headland and open fields, V6 the old quarter.
* **Before and after:** `2984`, `2989`, `2993` and `2999` show the break or the old number, so they can tell that something happened here.
* **Reading distance:** letters are 0.05 to 0.29 m high. As a rule of thumb, 0.1 m can be read from about 25 m; check it in the game view, not in the previews.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; walls, paving and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 114 files, no failure; 23 files carry a notice (texture finer or coarser than the nominal tile on a small part (13), degenerate triangles (7), pivot outside the body, on purpose (3)). Results per piece are in `validation/`.
* **Direction of the faces:** all 114 meshes face outward (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves** except what is delivered as a separate part. Doors of `1988`, the chain of `2496` and the hanging boards are posed.
* **Triangles:** the heaviest are `1996_VergeHurdle_WovenArc` (33,040), `1981_WelcomeBench_ShakeRoof` (30,974) and `2497_ClosureGrid_Sandbags` (29,412). For a row of hurdles or grids use instances.
* **Collision is simple.** Letters, stays and grass have none; the stay ropes of `2499` and `2500` can be walked through, their foot stones cannot.
* **Grass at the feet is part of the mesh** and fits a moist verge. On paving or rock use a piece without it or hide the foot in your own ground.
* **The flags are frozen.** Two of the same in one view give it away; use the cloth version there.
