# Batch_019 - Modular town architecture, narrow and wide

Catalog rows **ORRA-0501 to ORRA-0520** (variant V2, narrow frontage, `P1_Map_Core`) and **ORRA-1001 to ORRA-1020** (variant V3, wide frontage,
`P2_Map_Variation`): 40 assets, one mesh per row, plus one end pier for 0517. They are the narrow and wide sisters of `ORRA-0001` to `0020` (Batch_005).

Every one of them has its own plan, openings and roof. None is a scaled copy of the first version. They do share materials and the same family of windows,
shutters, hoods and gutters, so that the town stays one town.

Staging only. Nothing here touches the live Orra project.

## How the pieces fit
* Same grid as Batch_005: storey 3.0 m for the wall kit, the first version is 4 m wide, the narrow panels are **2 m** and the wide ones **8 m**. All three widths join.
* Walls start at x = 0 and run along +X. The street face is y = 0 and looks to -Y (Unreal: +Y). z = 0 is the **floor**; most streets lie at z = -0.15.
* **Round corners** have their own foundations: `0504_..._Curve1m` under 0505, `0504_..._Curve2m` under ORRA-0005, `1004_..._Curve4m` under 1005. Same pivot and turn as the corner above.
* **0504 / 1004** hang below z = 0 and reach z = -1.0. Under a cellar light or the cellar doors, show the wall down to about z = -0.85.
* **0505** turns the street within 1 x 1 m, the next wall starts at (1, 1). Its top is square, so two panels or a square corner stand on it. **1005** needs 4 x 4 m, the next
  wall starts at (4, 4), and it can be stacked. **0506** needs 2 x 2 m, **1006** 6 x 6 m. The outgoing wall is turned +90 degrees in Blender, **-90 degrees of yaw in Unreal**.
* **0517 / 1017** have the depth and height of `ORRA-0017`: a 2 m bay on columns, a 4 m bay and a 6 m bay can stand in one row. Bays end in the middle of a support: the first
  and the last one are cut flat there. Close both ends of a row with a wall or a gateway, for the columns also with `ORRA-0517_ArcadeBayColumns_EndPier` (0.60 m).
* **0507 / 1007** are one-storey ground floors, as in their catalog rows. Repeat them every 3 m or 7 m. Do not stack two copies. The wall ring, roof bays, gables and terraces that go on top are in Batch_020
  (rows 0521, 0525, 1021 and 1025); its README lists the positions.
* **0519 / 1019** stand with their blind west side against a building: openings at z = 3.0 (0519) and at z = 3.2 and 6.4 (1019).
* **0509, 0513 and 0516** have a blind party wall on the west side (x = 0). A neighbour belongs there; seen alone, that side is bare.
* **0510 / 1010** are made for slopes, see the table. 0510 is for a steep one: the back ground lies 3.1 m above the front ground.
* Connection points are in `manifest.json` under `snap.connections`, in metres, with the direction pointing out of the piece.

## Sizes
Walls: rubble, plaster and brick **0.30 m**, timber frame **0.20 m**, boards **0.16 m**, partitions **0.12 m**. Openings are width x height in the wall; the clear passage is
0.16 m narrower for a single door and 0.21 m narrower for a double door. "Ground" is the street or ground height in front, measured from the ground floor.

| Piece | Plan (m) | Walls, bottom to top | Storeys (m) | Roof | Ground (m) | What is different from the first version |
|---|---|---|---|---|---|---|
| 0501 / 1001 | 2 / 8 run | rubble, stone by stone | 3.0 | none | 0 | barred slit window / three-light window under a relieving arch, walled-up doorway |
| 0502 / 1002 | 2 / 8 run | plaster | 3.0 | none | 0 | lamp niche / two set-back bays, wide arched window, tie plate |
| 0503 / 1003 | 2 / 8 run | timber frame | 3.0 | none | 0 | close studs, one window / four-light window band, saltire, bent braces |
| 0504 / 1004 | 2 / 8 run | brick, 0.34 thick | 1.0 below floor | none | below 0 | barred cellar light / two flat arches, cellar doors |
| 0505 / 1005 | r = 1.0 / r = 4.0 | dressed stone | 3.0 | none | 0 | square corbelled top / three windows |
| 0506 / 1006 | 2 x 2 / 6 x 6 | rubble + plaster / rubble + frame | 3.0 + 3.0 | none | -0.15 | single door / double doors, two shop windows, balcony |
| 0507 | 3 x 9.5 | plaster | 3.0 | none | -0.15 | two rooms one behind the other |
| 1007 | 7 x 8 | plaster | 3.0 | none | -0.15 | cart passage to the yard |
| 0508 | 4 x 7 + 3 x 2.8 | boards | 2 x 2.8 | gable to the street, 50 deg, shingle | -0.15 | net loft with its own doors behind |
| 1008 | 13.2 x 7 | rubble + plaster, boards | 2 x 2.9 | three roofs, 40 / 36 / 24 deg | -0.15 | boat shed and smokehouse at the sides |
| 0509 | 5 x 10 | rubble, frame, frame | 3 x 3.0 | gable to the street, 52 deg, clay | -0.15 | upper floors 0.45 m out over the street |
| 1009 | 13 x 9 | rubble, plaster, plaster | 3 x 3.2 | hip 32 deg, clay | -0.15 | arcade 2.2 m deep, two shops, balcony |
| 0510 | 4.5 x 6 | rubble, plaster | 2 x 2.7 | gable to the street, 46 deg, slate | -0.55 front, +2.55 back | front door below, back door above |
| 1010 | 8 x 5 + 5 x 4 | rubble; plaster | 2.9; 2.5 | gables 42 / 38 deg, slate | -1.15 front, +0.75 back | lower wing, two terraces |
| 0511 | 4 x 7 + porch 2.5 x 1.8 | rubble | 3.6; 2.7 | gables 56 / 50 deg, slate | -0.30 | porch, no chancel |
| 1011 | 6 x 12 + 2 x (3 x 4) | rubble | 4.4; 3.4 | gables 50 deg, slate | -0.33 | side rooms left and right |
| 0512 | 8 x 10 | rubble, plaster, plaster | 3 x 3.3 | hip 40 deg, slate, bell stage | -0.15 | three storeys, arcade 2.0 m deep |
| 1012 | 12 x 9 + 2 x (4 x 7) | rubble, plaster | 2 x 3.8; 2 x 3.1 | hips 30 deg copper, 36 deg slate | -0.15 | two pavilions |
| 0513 | 6 x 14 | brick, brick, boards | 3 x 3.1 | gable 45 deg, slate | -0.15 | hoist gable, one blind side |
| 1013 | 16 x 13 | brick | 2 x 3.6 | two gables 36 deg, clay | -0.15 | two joined halls |
| 0514 | 3 x 4.2 | boards | 2.75 | hip 54 deg, shingle | -0.85 | one room on six stones |
| 1014 | 8.5 x 5.5 | boards | 2.95 | gable 48 deg, clay | -0.95 | two rooms, loading hatch |
| 0515 | 4 x 7 | boards | 2.7 | gable to the water, 44 deg, shingle | -2.70 | deck in front and at the side |
| 1015 | 8 x 5 + 3 x 3.4 | boards | 2.7; 2.4 | gable 30 deg, lean-to 16 deg, copper | -2.70 | two rooms and a kitchen |
| 0516 | 8 x 6 | rubble, plaster, plaster, frame | 4 x 2.8 | gable 40 deg, slate | -0.15 | one stair, four floors, short galleries |
| 1016 | 18 x 6 + 5.5 x 6 | rubble, plaster; frame | 3 x 2.9; 2 x 2.9 | gables 32 / 36 deg, clay | -0.15 | wing along the yard |
| 0517 / 1017 | 2 / 6 run, 3 deep | arcade wall 0.46 | 4.0 | none | -0.15 | round columns, arches 1.4 x 2.9 / piers, flat arch 5.0 x 3.15 |
| 0518 | 2 x 0.6 | dressed stone | - | coping | 0 | for people on foot, 1.1 x 2.5 clear |
| 1018 | 6 x 2.4 | dressed stone | - | gable 36 deg, clay | 0 | for carts, 3.8 x 4.0 clear, own roof |
| 0519 | 2.5 x 7 | rubble, boards | 2 x 3.0 | lean-to 20 deg, slate | -0.15 | one straight flight |
| 1019 | 5 x 5 | rubble, rubble, frame | 3 x 3.2 | hip 42 deg, clay | -0.15 | stone stair 1.6 m wide, lookout |
| 0520 | 8 x 16 | open, posts on stone feet | eaves 3.6 | 42 deg, slate, lantern | -0.15 | narrow aisles |
| 1020 | 18 x 12 | open, posts on stone feet | eaves 3.6 | 27 deg, clay, lantern | -0.15 | nave 5 m, two rows of purlin posts |

## Enterable or closed
| Enterable | Walk-through, no rooms | Closed or facade only |
|---|---|---|
| 0507-0511, 0513-0516, 0519, 1007-1011, 1013-1016, 1019 | 0517, 0518, 0520, 1017, 1018, 1020 | 0501-0505, 1001-1005; 0506, 1006 (open back, corner door open); 0512, 1012 (only the arcade is open) |

Open doors are modelled open and fixed. They are not separate meshes, so they cannot be animated. Rooms are bare: floors, stairs, partitions and roof
timbers, no furniture and no lights. Attics are closed.

## Light and weather
Same rule as in Batch_005: the low sun comes from the front right (-Y and +X in Blender). Louvred shutters, hoods and galleries are on those sides, moss and
damp on the others. **Do not turn a building by 180 degrees.** Wetness, moss and grime are vertex colours (R, G, B).

## Materials
All materials exist in earlier batches (mostly Batch_005 and Batch_008); reuse the instances if you already have them. The three special cases are the same as there: painted timber
(`M_BM_PaintedTimber_*`: ORM blue is a paint mask, Metallic 0), tinted plaster and dark copper (`M_BM_LimePlaster_*`, `M_BM_CopperPatina_Downpipe`: tint everywhere) and glass (`M_BM_Glass*`: opaque,
dark, glossy).

| Instance suffix | Tint (linear RGB) |
|---|---|
| HarborBlue / OxideRed | 0.115, 0.20, 0.27 / 0.255, 0.082, 0.058 |
| SageGreen / Cream | 0.20, 0.27, 0.17 / 0.80, 0.72, 0.55 |
| Ochre / Rose / SeaGrey (plaster) | 0.90, 0.72, 0.50 / 0.86, 0.64, 0.56 / 0.68, 0.77, 0.79 |
| Downpipe (gutters and downpipes, base `M_BM_CopperPatina`) | 0.44, 0.31, 0.235 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0501_LimestoneWallSlit | primary | 2 x 0.38 x 3 | 2 x 0 x 3 | 16,058 | 1 | start of the run (x = 0), outer face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 |
| ORRA-0502_PlasterWallNiche | primary | 2 x 0.43 x 3 | 2 x 0 x 3 | 4,292 | 3 | start of the run (x = 0), plaster face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 |
| ORRA-0503_TimberFrameClose | primary | 2 x 0.55 x 3 | 2 x 0 x 3 | 2,682 | 1 | start of the run (x = 0), face of the posts y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.20 |
| ORRA-0504_BrickFoundationCellar | primary | 2 x 0.4 x 1 | 2 x 0 x 0 | 6,630 | 1 | start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); wall reaches z = -1.0 and y = 0.34 |
| ORRA-0504_BrickFoundationCellar_Curve1m | companion | 1.05 x 1.05 x 1 | 1 x 1 x 0 | 6,642 | 4 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 1 facing +X, starting at y = 1; z = 0 = TOP of the wall (floor level), wall reaches z = -1.0 |
| ORRA-0504_BrickFoundationCellar_Curve2m | companion | 2.06 x 2.06 x 1 | 2 x 2 x 0 | 12,892 | 6 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 2 facing +X, starting at y = 2; z = 0 = TOP of the wall (floor level), wall reaches z = -1.0 |
| ORRA-0505_CurvedCornerCorbelled | primary | 1.05 x 1.04 x 3.25 | 1 x 1 x 3 | 6,492 | 6 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 1 facing +X, starting at y = 1 |
| ORRA-0506_ChamferedCornerSmall | primary | 2.24 x 2.24 x 6.51 | 2 x 2 x 6 | 9,700 | 11 | (0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = -0.15; the side-street face is x = 2 facing +X and ends at y = 2 |
| ORRA-0507_Rowhouse3m | primary | 3.01 x 10.21 x 4.56 | 3 x 0 x 3 | 16,658 | 22 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0508_FishermansHouseGable | primary | 5.03 x 11.33 x 9.61 | one-off | 65,896 | 39 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0509_MerchantHouseNarrow | primary | 5.75 x 11.69 x 13.52 | one-off | 107,560 | 33 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0510_HillsideHouseSplit | primary | 5.6 x 8.2 x 9.8 | one-off | 65,554 | 31 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0511_ChapelOratory | primary | 5.13 x 9.31 x 9.51 | one-off | 67,771 | 33 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0512_CouncilHouseNarrow | primary | 9.29 x 11.6 x 17.46 | one-off | 131,709 | 42 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0513_WarehouseTall | primary | 6.54 x 16.09 x 13.06 | one-off | 107,472 | 43 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0514_GranarySmall | primary | 3.88 x 6.2 x 6.3 | one-off | 20,112 | 20 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0515_PierCabin | primary | 5.98 x 13.54 x 8.71 | one-off | 49,908 | 39 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0516_ApartmentsNarrow | primary | 8.66 x 8.03 x 14.99 | one-off | 110,978 | 80 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0517_ArcadeBayColumns | primary | 2 x 3.1 x 4.51 | 2 x 0 x 0 | 10,208 | 15 | start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = -0.15 |
| ORRA-0517_ArcadeBayColumns_EndPier | companion | 0.6 x 0.67 x 4.51 | one-off | 1,524 | 1 | lower left corner of the face, y = 0 = arcade face, z = 0 = passage floor. Place it at x = the end of the last bay, or at x = -0.60 before the first |
| ORRA-0518_FootGateway | primary | 2.18 x 0.79 x 3.87 | 2 x 0.6 x 0 | 15,580 | 13 | left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5 |
| ORRA-0519_StairTowerStraight | primary | 2.99 x 7.83 x 7.58 | 2.5 x 7 x 3 | 31,580 | 25 | front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level |
| ORRA-0520_MarketHallNarrow | primary | 9.79 x 16.83 x 8.86 | one-off | 76,518 | 45 | front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = -0.15 |
| ORRA-1001_LimestoneWallWide | primary | 8 x 0.39 x 3 | 8 x 0 x 3 | 59,017 | 1 | start of the run (x = 0), outer face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 |
| ORRA-1002_PlasterWallBays | primary | 8 x 0.39 x 3 | 8 x 0 x 3 | 14,766 | 2 | start of the run (x = 0), plaster face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 |
| ORRA-1003_TimberFrameBand | primary | 8 x 0.28 x 3 | 8 x 0 x 3 | 5,198 | 1 | start of the run (x = 0), face of the posts y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.20 |
| ORRA-1004_BrickFoundationArches | primary | 8 x 0.4 x 1 | 8 x 0 x 0 | 19,098 | 1 | start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); wall reaches z = -1.0 and y = 0.34 |
| ORRA-1004_BrickFoundationArches_Curve4m | companion | 4.05 x 4.06 x 1 | 4 x 4 x 0 | 25,416 | 8 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 4 facing +X, starting at y = 4; z = 0 = TOP of the wall (floor level), wall reaches z = -1.0 |
| ORRA-1005_CurvedCornerBow | primary | 4.05 x 4.04 x 3 | 4 x 4 x 3 | 29,580 | 13 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 4 facing +X, starting at y = 4 |
| ORRA-1006_ChamferedCornerLarge | primary | 6.68 x 6.68 x 6.51 | 6 x 6 x 6 | 30,108 | 18 | (0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = -0.15; the side-street face is x = 6 facing +X and ends at y = 6 |
| ORRA-1007_RowhouseCartPassage | primary | 7.01 x 8.81 x 4.56 | 7 x 0 x 3 | 27,746 | 25 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1008_FishermansHouseBoatshed | primary | 14.36 x 7.96 x 9.81 | one-off | 118,934 | 54 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1009_MerchantHouseArcade | primary | 14.49 x 10.84 x 15.78 | one-off | 224,754 | 66 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1010_HillsideHouseWide | primary | 13.88 x 7.8 x 7.82 | one-off | 84,774 | 43 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1011_ChapelTransept | primary | 12.27 x 12.48 x 10.95 | one-off | 118,803 | 45 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1012_CouncilHallPavilions | primary | 21.18 x 10.49 x 14.67 | one-off | 168,924 | 63 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1013_WarehouseTwinGable | primary | 16.89 x 14.46 x 10.86 | one-off | 232,456 | 53 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1014_GranaryLong | primary | 10.03 x 7.73 x 7.57 | one-off | 56,924 | 37 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1015_PierHouseDouble | primary | 12.06 x 11.5 x 8.23 | one-off | 45,312 | 50 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1016_ApartmentsCorner | primary | 18.88 x 12.91 x 12.2 | one-off | 263,212 | 97 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1017_ArcadeBayWide | primary | 6 x 3.1 x 4.51 | 6 x 0 x 0 | 22,850 | 14 | start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = -0.15 |
| ORRA-1018_GatehouseArch | primary | 6.55 x 3.42 x 6.33 | 6 x 2.4 x 0 | 56,204 | 17 | left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5 |
| ORRA-1019_StairTowerLookout | primary | 5.72 x 6.39 x 12.86 | 5 x 5 x 3.2 | 63,202 | 48 | front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level |
| ORRA-1020_MarketHallWide | primary | 19.79 x 12.83 x 9.84 | one-off | 143,050 | 37 | front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = -0.15 |

### Notes per asset

* **ORRA-0501_LimestoneWallSlit**: Half-width panel, 2 m: two of them fill one 4 m bay, and it repeats every 2 m along +X. One barred slit window, 0.36 x 1.10 m, does not open. One stone per course bridges the joint. Joins 0001 and 1001 at both ends.
* **ORRA-0502_PlasterWallNiche**: Half-width panel, 2 m, with a stone-framed lamp niche (0.52 x 0.76 m, 0.19 m deep) on two corbels. A ring for a hanging lamp is there, the lamp itself is not. The soot above it is vertex colour, so it can be masked out. Low plinth, 0.34 m: next to the 0.48 m plinth of 0002 it makes a step, which is fine at a house boundary. Street level only.
* **ORRA-0503_TimberFrameClose**: Half-width panel, 2 m, close studding instead of the wide bays of 0003, with one narrow window under a small rain hood (does not open). Half a post at each end, as on 0003 and 1003, so the three widths mix freely. Upper floors, or on 0504 at street level.
* **ORRA-0504_BrickFoundationCellar**: Half-width foundation, 2 m, with a barred cellar light (0.78 x 0.45 m, dark behind, does not open). Its sill is 0.74 m below the floor: show at least 0.8 m of the wall there, elsewhere use 0004. Under 0501 to 0503, repeats every 2 m.
* **ORRA-0504_BrickFoundationCellar_Curve1m**: Quarter-round brick foundation, outer radius 1 m, 1 m deep, for the round corner ORRA-0505: same pivot, same turn. Joins 0004, 0504 and 1004 at both ends.
* **ORRA-0504_BrickFoundationCellar_Curve2m**: Quarter-round brick foundation, outer radius 2 m, 1 m deep, for the round corner ORRA-0005: same pivot, same turn. Joins 0004, 0504 and 1004 at both ends.
* **ORRA-0505_CurvedCornerCorbelled**: Tight quarter-round corner, outer radius 1.0 m, blind. The top 0.66 m steps out in three courses to a square corner, so a square upper floor (0006, 0506, or two panels meeting) stands on it. Ground floor only. Joins 0501, 0001 and 1001 at both ends; the outgoing wall is turned +90 degrees (Blender) and placed at (1, 1).
* **ORRA-0506_ChamferedCornerSmall**: Two-storey corner on a 2 x 2 m footprint, the cut corner is 1.41 m wide. The corner door stands open (1.0 m clear). NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof.
* **ORRA-0507_Rowhouse3m**: Enterable. Ground floor only: one storey of a terrace, 3 x 9.5 m, front room, back room and an open stair. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 3 m. Do not stack a second copy. No roof of its own.
* **ORRA-0508_FishermansHouseGable**: Enterable. Gable to the street, 4 m wide, boarded. Steep inner stair, net loft behind with its own double doors, hoist beam in the gable. Attic closed.
* **ORRA-0509_MerchantHouseNarrow**: Enterable. 5 m plot. The two timber-framed floors stand 0.45 m out over the shop front. West side is a blind party wall. Stair through all three levels, attic closed. About 108k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0510_HillsideHouseSplit**: Enterable. For a steep slope: ground 0.55 m below the lower floor at the front and 2.55 m above it at the back, so the lower door opens to the front and the upper door to the uphill side. Attic closed.
* **ORRA-0511_ChapelOratory**: Enterable. 4 m wide nave with open trusses behind a gabled porch, no furniture. The half-sun emblem is an original motif and stands for no real faith.
* **ORRA-0512_CouncilHouseNarrow**: Closed shell, NOT enterable. 8 m front, three storeys, bell stage on the roof. Only the arcade on the street side can be walked through (2 m deep). Windows have dark backing right behind the glass. About 132k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0513_WarehouseTall**: Enterable. 6 m front, three floors and a hoist gable. West side is a blind party wall. Hatches and hoist are fixed. About 107k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0514_GranarySmall**: Enterable. One room on six staddle stones, 0.85 m above ground, steep shingled hip. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.
* **ORRA-0515_PierCabin**: Enterable. 4 m wide, gable to the water. Floor 2.7 m above the sea bed (piles go to z = -3.4; water line painted at z = -1.7). Deck in front and along the west side, timber flight down.
* **ORRA-0516_ApartmentsNarrow**: Enterable. 8 m front, four floors, one stair, three short galleries on the yard side (+Y). West side is a blind party wall. Attic closed. About 111k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-0517_ArcadeBayColumns**: Walk-through. Repeats every 2 m along +X on round columns; each bay ends in the middle of a column; close both ends of a row with the end pier (_EndPier), a wall or a gateway. Passage 2.2 m wide and 3.2 m to the beams; arches 1.4 m wide, 2.9 m at the crown. Same depth and height as 0017, so both rhythms can be mixed.
* **ORRA-0517_ArcadeBayColumns_EndPier**: Closes a row of 0517 at either end. 0.60 m wide, same face, kerb, band and coping.
* **ORRA-0518_FootGateway**: Walk-through for people on foot. Free-standing or between two garden walls. Clear opening 1.1 m wide, 2.5 m at the crown; four iron pintles are ready for a gate (no gate included). Finished on all four sides.
* **ORRA-0519_StairTowerStraight**: Enterable. Stair wing 2.5 m wide with one straight flight. The west side is a party side with one opening at z = 3.0: it needs a matching opening in the building beside it.
* **ORRA-0520_MarketHallNarrow**: Open on all four sides, walk-through. 8 m front: nave 3.0 m clear between the inner posts, aisles about 1.7 m. Steep slate roof with a louvred lantern (a real opening). No stalls included.
* **ORRA-1001_LimestoneWallWide**: Double-width panel, 8 m, repeats every 8 m along +X. Left bay: three-light window with stone mullions (does not open), a flat stone lintel relieved by a rough arch. Right bay: an old doorway, walled up, still under its timber lintel. The three kinds of head are the point of the panel, so do not run more than two in a row.
* **ORRA-1002_PlasterWallBays**: Double-width panel, 8 m, repeats every 8 m along +X. Two 3 m bays set back 75 mm under flat arches, with piers and a moulding above. The left bay holds a wide three-part window with an arched head (does not open), the right one is blind and carries a tie plate. Street level only (plinth).
* **ORRA-1003_TimberFrameBand**: Double-width panel, 8 m: a four-light window band under one shaped head beam (does not open), a saltire in the left bay and two bent braces over close studs in the right one. Half a post at each end like 0003 and 0503. Upper floors, or on a stone base.
* **ORRA-1004_BrickFoundationArches**: Double-width foundation, 8 m, on two flat brick arches of 2.6 m span: the left one is walled up with headers set back 0.1 m, the right one closes a low cellar with board doors (fixed, nothing behind). Show the full metre of wall for the doors to make sense. Repeats every 8 m, under 1001 to 1003 or 0001 to 0003.
* **ORRA-1004_BrickFoundationArches_Curve4m**: Quarter-round brick foundation, outer radius 4 m, 1 m deep, for the round corner ORRA-1005: same pivot, same turn. Joins 0004, 0504 and 1004 at both ends.
* **ORRA-1005_CurvedCornerBow**: Wide quarter-round corner, outer radius 4.0 m, inner radius 3.7 m, three windows under flat arches that do not open. Joins 0001 to 0003, 0501 and 1001 at both ends; the outgoing wall is turned +90 degrees (Blender) and placed at (4, 4). Stacks every 3 m.
* **ORRA-1006_ChamferedCornerLarge**: Two-storey corner on a 6 x 6 m footprint, the cut corner is 2.83 m wide, with shop windows on both streets and a balcony over the doors. Timber-framed upper floor. The double doors stand open, the balcony door is closed. NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof.
* **ORRA-1007_RowhouseCartPassage**: Enterable. Ground floor only: 7 x 8 m, a cart passage straight through to the yard beside two rooms, open stair. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 7 m. Do not stack a second copy. No roof of its own.
* **ORRA-1008_FishermansHouseBoatshed**: Enterable. Two floors with a smokehouse on the left and a boat shed on the right that is open to both ends (doors 2.5 m wide). Attic closed. About 119k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1009_MerchantHouseArcade**: Enterable. 13 m front. Arcade 2.2 m deep along the street, two shop windows behind it, balcony over the entrance (its door is closed). Stair through all three levels, attic closed. About 225k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1010_HillsideHouseWide**: Enterable. 13 m front on a gentle slope: ground 1.15 m below the floor at the front and 0.75 m above it at the back. Two rooms, a lower wing with its own door, two terraces in front. Attic closed.
* **ORRA-1011_ChapelTransept**: Enterable. Nave with open trusses and a side room behind an arch on both sides, 12 m wide in all, no furniture. The half-sun emblem is an original motif and stands for no real faith. About 119k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1012_CouncilHallPavilions**: Closed shell, NOT enterable. 20 m front: hall with copper hip roof and bell stage between two lower pavilions. Only the arcade can be walked through (2.4 m deep, its ends are closed by the pavilions). Windows have dark backing right behind the glass. About 169k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1013_WarehouseTwinGable**: Enterable. Two 8 m halls under two gables, joined by an arch below and an opening above. Timber posts, one stair, double doors front and back in both. Hatches and hoists are fixed. About 232k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1014_GranaryLong**: Enterable. Two rooms on fifteen staddle stones, 0.95 m above ground, with a loading hatch and hoist in the east gable. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.
* **ORRA-1015_PierHouseDouble**: Enterable. Two rooms with a door each and a lower kitchen, 11 m wide in all. Floor 2.7 m above the sea bed (piles go to z = -3.4; water line painted at z = -1.7). One deck along the front, timber flight down.
* **ORRA-1016_ApartmentsCorner**: Enterable. 18 m front with a lower wing that closes one side of the yard. Three floors, two rows of galleries on the yard side (+Y), partitions, inner stair. Attics closed. About 263k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1017_ArcadeBayWide**: Walk-through. Repeats every 6 m along +X; each bay ends in the middle of a pier, so the first and last pier of a row need a wall or a gateway against them. Passage 2.2 m wide and 3.2 m to the beams; a flat arch 5.0 m wide, 3.15 m at the crown. Same depth and height as 0017 and 0517.
* **ORRA-1018_GatehouseArch**: Walk-through and wide enough for a cart. A vaulted passage 2.4 m long under its own tiled roof. Clear opening 3.8 m wide, 2.1 m to the springing, 4.0 m at the crown; pintles for a gate (no gate included). Finished on all four sides.
* **ORRA-1019_StairTowerLookout**: Enterable. Stone stair 1.6 m wide round a solid newel, two full turns, lookout room on top. The west side is a party side: two openings at z = 3.2 and z = 6.4 need matching openings in the building beside it.
* **ORRA-1020_MarketHallWide**: Open on all four sides, walk-through. 18 m front: nave 5.0 m clear between the inner posts, aisles about 5.5 m. Low tiled roof with a louvred lantern (a real opening). No stalls included. About 143k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_Ochre | 4.0 | 2048 px | 0.9 x 0.72 x 0.5, everywhere |
| M_BM_LimePlaster_Rose | 4.0 | 2048 px | 0.86 x 0.64 x 0.56, everywhere |
| M_BM_LimePlaster_SeaGrey | 4.0 | 2048 px | 0.68 x 0.77 x 0.79, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 41 passed clean, 3 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0511_ChapelOratory: pivot: origin is 0.258 m outside the bounds
* ORRA-1002_PlasterWallBays: seam_x: 33 of 269 capped seam vertices are more than 1 mm from the opposite edge (worst 30.1 mm): ends are closed, so a visible step, not a hole
* ORRA-1003_TimberFrameBand: seam_x: 8 of 70 capped seam vertices are more than 1 mm from the opposite edge (worst 47.0 mm): ends are closed, so a visible step, not a hole

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows the sunny front, `<name>_rear.png` the back, usually the shaded side (exposure raised), `<name>_detail.png` a close view. The white figure is 1.75 m
tall, the cube 1 m. `_assembly_narrow.png` and `_assembly_wide.png` place pieces only by their connection points and show that the ends meet.

## Rebuild
`python generator.py --previews` rebuilds everything in this folder. The shells come from the 22 JSON files in `specs/`; `building_generator.py` and the `orra_arch_*.py` files are
copies of `tools/A_building_generator`, whose README lists every key. The wall panels come from `wall_modules.py`, the corners, arcades, archways and market halls from
`town_parts.py`.

## What was measured
On the 22 shells: no triangle and no collision hull reaches into a door or passage, clear sizes of at least 0.95 x 2.10 m, inner and outer wall skin at the stated thickness, a
walking surface at every floor height, roof over the whole footprint, stairs with 0.155 to 0.195 m rise, no two parts in the same plane by more than 0.05 m2 per building.
On all pieces: faces point outward (`validation/orientation_report.json`), names, sizes, collision hulls, UVs and normals (`validation/validation_report.md`).

A body of 0.36 m radius and 1.92 m height walks from the street through every open door and up every stair of the twenty enterable pieces, once against the collision hulls and once
against the visible surface (`validation/walk_report.json`, tool: `tools/Q_walk_check`). In the first build four houses failed: the opening above the stair was too short
for their low storeys (0508, 0510, 0516), and a chimney stood in the stair (1009). The generator now sizes the opening from the storey height and refuses a chimney in
a stair. After that the body reaches every floor of all twenty. It is a grid test, not a replacement for a walk with the real character in Unreal.

## Known weak points
* **Triangle counts:** 0509 (108k), 0512 (132k), 0513 (106k), 0516 (111k), 1008 (119k), 1009 (225k), 1011 (119k), 1012 (168k), 1013 (232k), 1016 (263k), 1020 (143k) are above 100,000. Roof tiles, corner stones and jamb stones are single modelled pieces. Fine for Nanite, too
  heavy without it. There are no manual LODs.
* **Family likeness:** the shells share the window, shutter, hood, gutter and chimney designs of Batch_005. That is meant to look like one town, but plans, heights and roofs
  carry the variety, not the details.
* **Rubble** on the shells is a texture on a slightly uneven sheet; 0501 and 1001 are built stone by stone. Side by side, close up, the difference shows.
* **0504 / 1004** need to be sunk into the ground; their footing is not made to be seen.
* **0506 / 1006** are facades: open at the back, no floor slab, no roof.
* **0507 / 1007** are ground floors only. They need the wall ring and the roof (or roof terrace) from Batch_020.
* **0512 / 1012** can only be entered as far as the arcade; the windows show dark backing, not rooms.
* **0508, 0510 and 0516** have steep inner stairs (rise about 0.19 m, tread 0.24 to 0.25 m), because the plots are so small.
* **Interiors** are bare and need light in Unreal: with the low sun alone they are very dark. Doors do not move.
* **Collision** is a simple hull per wall section. Shutters, hoods, signs and the balusters of railings are only roughly covered or not at all.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0519` and `1019`: open wall and roof ends closed, doubled faces removed. `1005_CurvedCornerBow`: open edge at the end jambs closed; its underside moved by 1 mm. `0505_CurvedCornerCorbelled` was built again with the same parts so that source and mesh agree (nothing visible changes). Origin, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1012_CouncilHallPavilions`: the two chimneys now stand on the roofs of the side pavilions; before, they hung about 0.3 m above them. `0512_CouncilHouseNarrow`: the base of the roof lantern now goes down into the front slope; before, it stuck out over it and was open below. Origin, size, connection points and material names are unchanged; the collision of the chimneys and of the lantern base goes down as far as the parts themselves.
* `0512_CouncilHouseNarrow`, `1009_MerchantHouseArcade`, `1012_CouncilHallPavilions` (all three on the roof lantern) and `1019_StairTowerLookout`: the spike on the top of the roof now stands on a small metal boot that covers the ends of the four hip rolls; before, there were black gaps around its foot. Origin, size, connection points, collision and material names are unchanged.
* Twenty-seven houses and house fronts of this batch: the irons of the open shutters lie on the shutters (they stood up to 26 mm in front of them), the railings round the stair openings reach their corner posts, the door rings hang in a staple, the hooks of the arcades hang from a joist, the lamp ring of `0502_PlasterWallNiche` is fixed to the vault of the niche, the bracket under the projecting floor of `0509_MerchantHouseNarrow` reaches the wall and the bells of `0512_CouncilHouseNarrow` and `1012_CouncilHallPavilions` from a yoke in the turret. The windows in the thin boarded walls sat 17 to 20 mm behind the inside of the wall with an open joint round the frame; a timber strip on the inside now touches wall and frame (`0508`, `0513`, `0515`, `0519`, `1008`, `1015`). The bearers of `0514_GranarySmall` reach the floor joists (8 mm); those of `1014_GranaryLong` ran the same way as the joists and three of the five carried nothing (57 to 107 mm of air), so three bearers now run lengthwise under all joists, each on five stones. The stone benches of `0508` and `1008` stand against the plinth. Origin, module size, connection points, collision and material names are unchanged.
