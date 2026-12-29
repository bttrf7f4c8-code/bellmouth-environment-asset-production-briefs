# Batch_044 - Modular town architecture: quayside, hillside and repaired

Catalog rows **ORRA-1501 to ORRA-1520** (variant V4, quayside), **ORRA-2001 to ORRA-2020** (variant V5, hillside) and **ORRA-2501 to ORRA-2520** (variant V6, repaired legacy),
all `P2_Map_Variation`: 60 assets. Row 2016 is a stepped apartment wing in three pieces (lower end, middle, upper end), so there are 62 meshes. They are sisters of
`ORRA-0001` to `0020` (Batch_005) and of the narrow and wide versions in Batch_019.

Each piece has its own plan, openings and roof; none is a scaled or repainted copy. What they share on purpose: materials, windows, shutters, hoods, gutters and chimneys, so that the town stays one town.

| Version | What it is for | How you recognise it |
|---|---|---|
| V4 quayside | next to salt water | floor 0.9 to 1.35 m above the paving on a dressed plinth, a slate damp course, a boarded porch or canopy at the door, mooring rings, fenders, flood boards |
| V5 hillside | plots with a height difference | footings that step with the ground, doors on two levels, retaining walls whose ends are connection points |
| V6 repaired | the oldest streets | walled-up openings, new stones, brick patches, new timbers beside old ones, tie plates, filled cracks, shores, copper sheet on the roof |

Staging only. Nothing here touches the live Orra project.

## How the pieces fit
* Same grid as Batch_005 and 019: wall panels and foundations are **4 m** long, storeys **3.0 m**. Walls start at x = 0 and run along +X. The street face is y = 0 and looks to -Y (Unreal: +Y).
  z = 0 is the **floor**, not the street.
* **Quayside walls 1501 to 1503 bring their own plinth** down to z = -1.2 or lower; the paving belongs at z = -0.90. **1504** is a tall foundation instead: it goes under the ordinary panels 0001 to 0003, with the quay at z = -2.20.
* **Hillside walls 2001 to 2003** carry a deep base and a retaining wall. The ground line each one is made for is in its note in the table below. **2004** goes under ordinary panels: ground at -0.55 at its start, -2.25 at its end.
* **Repaired walls 2501 to 2503** have a low base and stand on a street at z = -0.15; **2504** goes under them or under 0001 to 0003.
* **Round corners 1505, 2005, 2505** have the size of ORRA-0005 (2 x 2 m). The outgoing wall starts at (2, 2) and is turned +90 degrees in Blender, **-90 degrees of yaw in Unreal**.
* **Street corners 1506, 2006, 2506** are facades: open at the back, no roof, corner door open.
* **Arcade bays 1517, 2017, 2517** are 4 m long, 3 m deep and 4 m high like ORRA-0017. **2017 climbs**: the next bay stands 4 m further and 0.64 m higher.
* **2016** stands on a street that rises 0.95 m per house: middle piece at x + 5.4 m, z + 0.95 m, upper piece at x + 10.8 m, z + 1.90 m. The middle piece can be repeated.
* **1507, 2007, 2507** are one-storey ground floors, as in their catalog row. They repeat every 4.5 m or 4 m, need the wall ring and roof from Batch_020 and must not be stacked.
* **Stair towers 1519, 2019, 2519** stand with the blind west side against a building; it needs openings at z = 3.0 and z = 6.0 (2019: 3.1 and 6.2, the floor heights of the merchant house 2009).
* All connection points, also the free ends of the retaining walls, are in `manifest.json` under `snap.connections`, in metres, with the direction pointing out of the piece.

## Sizes of the buildings
Walls: rubble, plaster and brick 0.30 m, timber frame 0.20 m, boards 0.16 m. "Ground" is the ground height in front and behind, measured from the ground floor.

| Piece | Plan (m) | Walls, bottom to top | Storeys (m) | Roof | Ground front / back (m) |
|---|---|---|---|---|---|
| 1507 / 2007 / 2507 | 4.5 x 8 / 4 x 8 / 4 x 8 | plaster / rubble / plaster | 3.0 | none | -0.90 / -1.05 to -0.15 / -0.15 |
| 1508 | 7.4 x 5.6 + 2.8 x 4 | rubble, plaster; boards | 2 x 3.0; 2.6 | gable 40 deg slate, lean-to shingle | -1.05 / -0.90 |
| 2008 | 6.4 x 5.8 | rubble, boards | 2 x 2.9 | gable 44 deg shingle | -0.15 / +2.75 |
| 2508 | 6.2 x 5.6 + 2.4 x 3.6 | rubble, boards; brick | 2 x 2.9; 2.5 | gable 42 deg slate, lean-to clay | -0.15 |
| 1509 | 9 x 9 | rubble, plaster, plaster | 3 x 3.0 | hip 30 deg clay, lookout | -1.20 / -1.05 |
| 2009 | 8.4 x 9 | rubble, plaster, plaster | 3 x 3.1 | gable 40 deg clay | -0.15 / +2.95 |
| 2509 | 8.6 x 9 | rubble, plaster, frame | 3 x 3.1 | hip 36 deg clay | -0.15 |
| 1510 | 7.8 x 5 + 2.3 x 3.2 | plaster; rubble | 2.8; 2.5 | gable 42 deg slate, lean-to | -1.25 / -1.10 |
| 2010 | 8.4 x 5 + 3 x 5 | rubble | 2.8; 3.6 | gables 44 deg clay | -0.45 / -0.35, falls 1.35 along the front |
| 2510 | 4.4 x 5 + 3.6 x 5 | rubble; brick | 2.8 | gable 44 deg, half clay, half slate | -0.95 / +0.35 |
| 1511 | 6 x 8.4 + porch 3 x 2.4 + chancel 3 x 1.9 | rubble | 4.0; 2.9; 3.0 | gables 50 / 46 deg slate | -1.05 / -0.90 |
| 2011 | 5.6 x 8.6 + aisle 2.2 x 5 | rubble | 3.8; 2.7 | gable 54 deg clay, lean-to | -1.95 / +0.15 |
| 2511 | 6 x 9 | rubble | 4.0 | gable 50 deg slate | -0.33 / -0.15 |
| 1512 | 14 x 9 | rubble, plaster | 2 x 3.8 | hip 28 deg copper, turret | -1.35 / -1.20 |
| 2012 | 13 x 10 + stair 3.4 x 4 | rubble, plaster | 2 x 3.8 | hips 32 / 44 deg slate | -0.15 / +3.55 |
| 2512 | 12 x 9 | rubble, plaster | 2 x 3.8 | hip 30 deg clay | -0.15 |
| 1513 | 11 x 13 + 2.6 x 3.6 | brick; boards | 2 x 3.6; 2.7 | gable 31 deg slate, lean-to copper | -1.10 / -1.00 |
| 2013 | 9 x 12 | rubble, brick | 2 x 3.6 | gable 36 deg clay | -0.15 / +3.45 |
| 2513 | 10 x 13 | brick | 2 x 3.6 | gable 33 deg slate | -0.15 |
| 1514 / 2014 / 2514 | 5.4 x 7 / 4.8 x 7.2 / 5 x 7 | boards | 2.6 / 2.6 / 2.5 | hip 46 deg / gable 48 deg / gable 50 deg, shingle | -1.35 / -2.35 to -0.55 / -0.95 |
| 1515 | 8 x 5.6 + 2.8 x 3.6 | boards | 2.7; 2.5 | gable 30 deg slate, lean-to copper | -3.00 / -0.75 |
| 2015 | 7 x 5.6 | boards | 2.7 | gable 30 deg shingle | -3.30 / -0.45 |
| 2515 | 6.6 x 5 + 2.2 x 3.4 | boards | 2.7; 2.45 | gable 28 deg copper, lean-to shingle | -2.70 |
| 1516 | 13 x 6.2 | rubble, plaster, plaster | 3 x 2.9 | hip 32 deg clay | -0.95 |
| 2016 | 3 x (5.4 x 6.4) | rubble, plaster, plaster | 3, 3 and 2 x 2.9 | gable 30 deg clay | -1.15 / -1.00, rises 0.95 along the front |
| 2516 | 12.4 x 6 | rubble, plaster, plaster | 3 x 2.9 | gable 30 deg clay | -0.15 |
| 1519 / 2019 / 2519 | 3.7 x 3.7 / 3.6 x 3.6 / 3.5 x 3.5 | rubble / rubble, frame / rubble, brick | 3 x 3.0 / 3 x 3.1 / 3 x 3.0 | hip copper / gable clay / lean-to slate | -0.90 / -0.15 to +3.72 / -0.15 |
| 1520 / 2020 / 2520 | 12 x 12 / 10 x 14 / 12 x 14 | open, posts on stone feet | eaves 3.6 | 34 deg slate / 32 deg slate / 32 deg clay, all with a lantern | -0.90 / -1.60 to -0.15 / -0.15 |

## Enterable or closed
| Enterable | Walk-through, no rooms | Closed or facade only |
|---|---|---|
| rows 07 to 11, 13 to 16 and 19 of all three versions | 1517, 1518, 1520, 2017, 2018, 2020, 2518, 2520; 2517 through its door into the walk behind | wall panels, foundations, round corners; street corners 1506, 2006, 2506 (open back); council halls 1512, 2012, 2512 (only the arcade is open) |

Open doors are modelled open and fixed; they are not separate meshes. Rooms are bare: floors, stairs, partitions and roof timbers, no furniture and no lights. Attics are closed.

## Light and weather
Same rule as in Batch_005: the low sun comes from the front right (-Y and +X in Blender). Louvred shutters, hoods and porches are on those sides, moss and damp on the others.
**Do not turn a building by 180 degrees.** Wetness, moss and grime are vertex colours (R, G, B).

## Materials
All materials exist in earlier batches (mostly Batch_005, 008 and 019); reuse the instances if you already have them. New timber, new lime, new plaster and new brick in the repaired pieces are the clean instances of the same materials.
Painted timber (`M_BM_PaintedTimber_*`): ORM blue is a paint mask, Metallic 0. Tinted plaster and dark copper: tint everywhere. Glass (`M_BM_Glass*`): opaque, dark, glossy.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1501_LimestoneWallQuay | primary | 4 x 2.98 x 4.3 | 4 x 0 x 3 | 28,446 | 12 | start of the run (x = 0), outer face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 and down to z = -1.30 |
| ORRA-1502_PlasterWallQuay | primary | 4 x 4.04 x 4.33 | 4 x 0 x 3 | 13,668 | 16 | start of the run (x = 0), plaster face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 and down to z = -1.30 |
| ORRA-1503_TimberFrameQuay | primary | 4 x 2.8 x 4.3 | 4 x 0 x 3 | 10,232 | 12 | start of the run (x = 0), face of the posts y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.20 and down to z = -1.30 |
| ORRA-1504_BrickFoundationQuay | primary | 4 x 0.54 x 2.61 | 4 x 0 x 0 | 20,296 | 4 | start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); quay at z = -2.20, wall reaches z = -2.60 and y = 0.34 |
| ORRA-1505_CurvedCornerQuay | primary | 2.72 x 2.72 x 4.3 | 2 x 2 x 3 | 23,214 | 10 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 2 facing +X, starting at y = 2 |
| ORRA-1506_ChamferedCornerQuay | primary | 5.53 x 5.53 x 7.31 | 4 x 4 x 6 | 28,170 | 21 | (0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = -0.90 / -0.90 / -0.90 (street / cut corner / side street); the side-street face is x = 4 facing +X and ends at y = 4 |
| ORRA-1507_RowhouseQuay | primary | 4.62 x 10.92 x 5.31 | 4.5 x 0 x 3 | 28,730 | 31 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1508_FishermansHouseQuay | primary | 10.89 x 10.07 x 10.87 | one-off | 115,036 | 60 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1509_MerchantHouseQuay | primary | 11.31 x 14.06 x 16.28 | one-off | 214,354 | 58 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1510_HillsideCottageQuay | primary | 11.26 x 7.9 x 7.77 | one-off | 93,694 | 91 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1511_ChapelQuay | primary | 7.63 x 14.25 x 11.27 | one-off | 119,089 | 53 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1512_CouncilHallQuay | primary | 15.69 x 12.98 x 15.9 | one-off | 179,115 | 61 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1513_WarehouseQuay | primary | 14.73 x 18.61 x 12.21 | one-off | 185,144 | 71 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1514_GranaryQuay | primary | 7.07 x 9.43 x 7.82 | one-off | 43,918 | 34 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1515_PierDwellingQuay | primary | 12.9 x 8.97 x 8.6 | one-off | 63,014 | 48 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1516_ApartmentsQuay | primary | 14.49 x 9.59 x 12.41 | one-off | 224,186 | 106 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1517_ArcadeBayQuay | primary | 4 x 4.32 x 5.26 | 4 x 0 x 0 | 19,212 | 17 | start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = -0.90 |
| ORRA-1518_WaterGateQuay | primary | 4.55 x 2.21 x 5.19 | 4 x 1.2 x 0 | 30,574 | 18 | left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5 |
| ORRA-1519_StairTowerQuay | primary | 4.48 x 5.93 x 12.31 | 3.7 x 3.7 x 3 | 45,926 | 48 | front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level |
| ORRA-1520_MarketHallQuay | primary | 14.54 x 14.59 x 10.05 | one-off | 101,442 | 68 | front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = -0.90 at the front and -0.90 at the back |
| ORRA-2001_LimestoneWallHill | primary | 6.25 x 2.45 x 4.95 | 4 x 0 x 3 | 30,474 | 14 | start of the run (x = 0), outer face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 and down to z = -1.95 |
| ORRA-2002_PlasterWallHill | primary | 4 x 3.41 x 5.65 | 4 x 0 x 3 | 14,260 | 10 | start of the run (x = 0), plaster face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 and down to z = -2.65 |
| ORRA-2003_TimberFrameHill | primary | 4 x 3.06 x 3.55 | 4 x 0 x 3 | 8,176 | 8 | start of the run (x = 0), face of the posts y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.20 and down to z = -0.55 |
| ORRA-2004_BrickFoundationHill | primary | 6.21 x 2.39 x 2.9 | 4 x 0 x 0 | 27,155 | 9 | start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); footing reaches z = -2.90 at the deep end, body runs back to y = 0.34 |
| ORRA-2005_CurvedCornerHill | primary | 2.4 x 4.39 x 4.95 | 2 x 2 x 3 | 26,214 | 12 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 2 facing +X, starting at y = 2 |
| ORRA-2006_ChamferedCornerHill | primary | 4.71 x 6.61 x 7.96 | 4 x 4 x 6 | 27,360 | 19 | (0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = -0.20 / -0.51 / -1.55 (street / cut corner / side street); the side-street face is x = 4 facing +X and ends at y = 4 |
| ORRA-2007_RowhouseHill | primary | 4.01 x 11.54 x 5.46 | 4 x 0 x 3 | 23,592 | 26 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2008_FishermansHouseHill | primary | 13.5 x 7.79 x 10.32 | one-off | 77,082 | 34 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2009_MerchantHouseHill | primary | 16.1 x 11.11 x 14.4 | one-off | 172,128 | 43 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2010_HillsideCottageCross | primary | 12.43 x 10.66 x 9.48 | one-off | 118,092 | 81 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2011_ChapelHill | primary | 11.28 x 13.48 x 12.91 | one-off | 133,869 | 68 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2012_CouncilHallHill | primary | 23.7 x 11.49 x 15.03 | one-off | 171,275 | 57 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2013_WarehouseHill | primary | 17.5 x 14.5 x 11.32 | one-off | 159,276 | 38 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2014_GranaryHill | primary | 6.2 x 11.45 x 7.99 | one-off | 41,192 | 31 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2015_PierDwellingHill | primary | 12.17 x 8.92 x 9.05 | one-off | 64,220 | 38 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2016_ApartmentsHill_Lower | primary | 5.73 x 7.69 x 12.97 | 5.4 x 0 x 0.95 | 87,428 | 52 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2016_ApartmentsHill_Middle | companion | 5.47 x 7.69 x 12.97 | 5.4 x 0 x 0.95 | 64,414 | 38 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2016_ApartmentsHill_Upper | companion | 6.06 x 7.69 x 10.07 | 5.4 x 0 x 0.95 | 66,756 | 32 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2017_ArcadeBayHill | primary | 4 x 3.11 x 4.51 | 4 x 0 x 0.64 | 18,994 | 18 | start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = -0.15 |
| ORRA-2018_StairArchHill | primary | 7.7 x 2.78 x 5.78 | 4 x 1.5 x 0 | 30,352 | 23 | left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5 |
| ORRA-2019_StairTowerHill | primary | 7.28 x 4.83 x 12.17 | 3.6 x 3.6 x 3.1 | 43,818 | 50 | front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level |
| ORRA-2020_MarketHallHill | primary | 14.9 x 17.17 x 9.92 | one-off | 93,938 | 58 | front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = -1.60 at the front and -0.15 at the back |
| ORRA-2501_LimestoneWallRepaired | primary | 4 x 1.28 x 3.55 | 4 x 0 x 3 | 25,076 | 4 | start of the run (x = 0), outer face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 and down to z = -0.55 |
| ORRA-2502_PlasterWallRepaired | primary | 4 x 0.46 x 3.55 | 4 x 0 x 3 | 10,454 | 2 | start of the run (x = 0), plaster face y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.30 and down to z = -0.55 |
| ORRA-2503_TimberFrameRepaired | primary | 4 x 1.17 x 3.55 | 4 x 0 x 3 | 10,450 | 4 | start of the run (x = 0), face of the posts y = 0 facing -Y, z = 0 = floor level; body runs back to y = 0.20 and down to z = -0.55 |
| ORRA-2504_BrickFoundationRepaired | primary | 4 x 0.77 x 1.29 | 4 x 0 x 0 | 19,038 | 2 | start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); wall reaches z = -1.3 and y = 0.34 |
| ORRA-2505_CurvedCornerRepaired | primary | 2.06 x 2.06 x 3.25 | 2 x 2 x 3 | 24,570 | 9 | where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = 2 facing +X, starting at y = 2 |
| ORRA-2506_ChamferedCornerRepaired | primary | 6.32 x 4.27 x 6.51 | 4 x 4 x 6 | 26,248 | 12 | (0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = -0.15; the side-street face is x = 4 facing +X and ends at y = 4 |
| ORRA-2507_RowhouseRepaired | primary | 4.01 x 8.16 x 4.56 | 4 x 0 x 3 | 23,892 | 18 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2508_FishermansHouseRepaired | primary | 11.65 x 6.76 x 9.94 | one-off | 79,194 | 34 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2509_MerchantHouseRepaired | primary | 11.47 x 10.6 x 13.85 | one-off | 185,006 | 36 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2510_HillsideCottageRepaired | primary | 9.39 x 7.11 x 7.64 | one-off | 78,478 | 26 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2511_ChapelRepaired | primary | 9.01 x 9.48 x 11.01 | one-off | 96,125 | 24 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2512_CouncilHallRepaired | primary | 15.27 x 10.49 x 14.38 | one-off | 221,619 | 46 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2513_WarehouseRepaired | primary | 11.72 x 14.46 x 11.2 | one-off | 154,552 | 35 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2514_GranaryRepaired | primary | 7.55 x 9.24 x 6.91 | one-off | 49,852 | 27 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2515_PierDwellingRepaired | primary | 9.86 x 11.3 x 8.11 | one-off | 40,394 | 45 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2516_ApartmentsRepaired | primary | 15.57 x 8.15 x 11.41 | one-off | 191,600 | 65 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-2517_ArcadeBayRepaired | primary | 4 x 3.1 x 4.51 | 4 x 0 x 0 | 39,342 | 40 | start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = -0.15 |
| ORRA-2518_ArchwayRepaired | primary | 4.18 x 1.19 x 5.02 | 4 x 1 x 0 | 47,796 | 13 | left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5 |
| ORRA-2519_StairTowerRepaired | primary | 4.23 x 4.35 x 11.23 | 3.5 x 3.5 x 3 | 46,432 | 38 | front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level |
| ORRA-2520_MarketHallRepaired | primary | 14.21 x 14.83 x 9 | one-off | 149,306 | 49 | front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = -0.15 at the front and -0.15 at the back |

### Notes per asset

* **ORRA-1501_LimestoneWallQuay**: Raised entry panel for the quay: the floor lies 0.90 m above the paving, on a dressed base with a slate damp course. Five steps lead up to a covered landing that is boarded on the weather side; the door stands open and can be walked through. Roof of the porch stays under z = 3.0, so an upper floor fits on top.
* **ORRA-1502_PlasterWallQuay**: Raised entry panel in lime plaster, floor 0.90 m above the quay. Gabled porch with steps straight ahead, tarred boards and a copper drip strip keep spray off the plaster, two tarred fender posts protect the base. The door stands open and can be walked through. The porch ridge reaches z = 3.0.
* **ORRA-1503_TimberFrameQuay**: Timber-framed entry panel on a stone base 0.90 m high, sill beam laid on slate. Tarred lap boards up to 1.2 m, timber porch with a pent roof, boarded towards the wind, steps to the right. The door stands open and can be walked through.
* **ORRA-1504_BrickFoundationQuay**: Tall quay foundation with a boat cellar: the floor above lies 2.2 m over the paving. Dressed stone and a slate course up to the splash line, brick above. The cellar doors are shut behind three flood boards that slide in iron channels; they do not open. Under 0001 to 0003.
* **ORRA-1505_CurvedCornerQuay**: Quarter-round corner for a raised quay floor: outer radius 2 m as 0005, on a battered base that goes 0.90 m down to the paving. Slate damp course, tarred rubbing posts at the turn, two mooring rings and a copper rain hood over the window (the window does not open). Joins 0001, 1501 and 1502 at both ends; the outgoing wall is turned +90 degrees (Blender) and placed at (2, 2).
* **ORRA-1506_ChamferedCornerQuay**: Two-storey quay corner on a 4 x 4 m footprint with the floor 0.90 m above the paving. The corner door stands open behind a gabled porch with steps straight down to the quay. Green louvred shutters upstairs. NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof.
* **ORRA-1507_RowhouseQuay**: Enterable. Ground floor only: one storey of a terrace, 4.5 x 8 m, floor 0.90 m above the quay on a dressed base with a slate damp course. Steps and a boarded porch at the street door, iron channels and flood boards beside it. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 4.5 m. Do not stack a second copy. No roof of its own.
* **ORRA-1508_FishermansHouseQuay**: Enterable. Raised 1.05 m above the quay with a stone dock along the front, a gallery upstairs that shelters the entry and a net store with its own double doors in the lean-to. Attic closed. About 115k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1509_MerchantHouseQuay**: Enterable. Floor 1.20 m above the quay; gabled porch in front of the double doors, loading dock and hoist on the east side, lookout turret on the hip roof (not reachable). Stair through all three levels, attic closed. About 214k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1510_HillsideCottageQuay**: Enterable. Low cottage on a footing that steps out at its foot, floor 1.25 m above the shore path. Boarded porch, scullery in a lean-to. Attic closed.
* **ORRA-1511_ChapelQuay**: Enterable. Nave with open trusses behind a porch entered from the side, so spray never meets the inner doors; the floor lies 1.05 m above the quay. No furniture. The half-sun emblem is an original motif and stands for no real faith. About 119k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1512_CouncilHallQuay**: Closed shell, NOT enterable. 14 m front on a dock 1.35 m high with stairs and rails. Only the arcade can be walked through. Windows have dark backing right behind the glass. About 179k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1513_WarehouseQuay**: Enterable. Loading dock 1.10 m high along the whole front under a long canopy, so goods move level from door to cart; timber fenders and mooring rings below. Two halls doors in front, one at the back, tally office in the lean-to. Hoist is fixed. About 185k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1514_GranaryQuay**: Enterable. One room on staddle stones, floor 1.35 m above the quay, boarded porch with a timber stair. Hipped shingle roof.
* **ORRA-1515_PierDwellingQuay**: Enterable. Stands with its front on piles in the water and its back at a quay wall: ground z = -3.0 in front, -0.75 behind. Entered from the quay through a sheltered porch, deck on the water side. Water line painted at the usual harbour height.
* **ORRA-1516_ApartmentsQuay**: Enterable. 13 m front, three floors, two boarded porches 0.95 m above the quay, galleries on the yard side (+Y). Attic closed. About 224k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-1517_ArcadeBayQuay**: Raised covered walk for the quay: the passage floor lies 0.90 m above the paving on a coursed base, with a flight of five steps in the middle of every bay and green louvres in the head of the arch against spray and low sun. Clear height under the louvres 1.96 m at the frame, 2.0 m in the opening. Repeats every 4 m; same depth and height as 0017.
* **ORRA-1518_WaterGateQuay**: Water gate between quay and lane. A stone sill 0.36 m high with one step on each side keeps out a spring tide, and iron channels in the passage take flood boards (none fitted). Slate roof, two mooring rings on each face. Clear opening 2.3 m wide, 1.94 m to the springing above the sill, 3.1 m at the crown.
* **ORRA-1519_StairTowerQuay**: Enterable. Entrance floor 0.90 m above the quay behind a boarded porch. Winding stair through three levels; the west side has openings at z = 3.0 and z = 6.0 that need matching openings in the building beside it.
* **ORRA-1520_MarketHallQuay**: Market hall on the quay: floor 0.90 m above the paving on a coursed platform with a slate damp course, front steps 3.6 m wide under their own porch roof, side steps for porters. The weather side (-X) is closed with boards and fixed louvres against spray; the other sides stay open behind rails. Mooring rings, louvred lantern, slate roof. No stalls included. About 101k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2001_LimestoneWallHill**: End panel for a falling street: the paving drops from z = -0.15 at the start to -1.50 at the end of the run. Landing at floor level with a rail, offset footing courses that follow the ground, barred cellar light. A garden wall 2.2 m long runs on uphill in the same line and holds the higher ground; its free end is a connection point. The door stands open and can be walked through.
* **ORRA-2002_PlasterWallHill**: Plaster panel above a sunken yard: the street lies at z = -0.15 at the start, the yard before the cellar at z = -2.20. A retaining wall 2.4 m long stands square to the face, holds the street and serves as parapet (0.95 m above it); its free end is a connection point. The cellar doors stand open and lead under the floor.
* **ORRA-2003_TimberFrameHill**: Timber-framed panel where the ground climbs along the wall: level with the street at the door, then on a stone base that steps up to z = 0.72 and 1.17, with the sill beams stepping along. The bank behind the 1.9 m long retaining wall lies at z = 0.30 to 0.95. The door stands open and can be walked through.
* **ORRA-2004_BrickFoundationHill**: Brick foundation whose footing steps down with the hill in three lengths: ground at z = -0.55 at the start, -2.25 at the end. Cellar door at the deep end (stands open), dressed footing courses, a wing wall at 45 degrees that holds the bank beside the entrance. Under 0001 to 0003.
* **ORRA-2005_CurvedCornerHill**: Quarter-round corner where the street falls as it turns: paving at z = -0.25 on the incoming side, -1.40 on the outgoing side. Battered base with footing courses that step down round the curve, barred cellar light. A garden wall 2 m long runs on from the outgoing end and holds the ground behind the house; its free end is a connection point. Joins 0001 or 2001 on the incoming side.
* **ORRA-2006_ChamferedCornerHill**: Two-storey street corner on a hillside, 4 x 4 m footprint: street at z = -0.20, corner at -0.51, side street falling from -0.95 to -1.55. The corner door stands open above a stoop with three risers; footing courses step down along the side street, and a garden wall 1.9 m long runs on from the end of that face. NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof.
* **ORRA-2007_RowhouseHill**: Enterable. Ground floor only: 4 x 8 m on a rising plot, street 1.05 m below the floor, yard level with it. Steps with a stepped base in front; the garden wall behind the yard holds the hill and has a connection point. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 4 m. Do not stack a second copy. No roof of its own.
* **ORRA-2008_FishermansHouseHill**: Enterable. Built against the slope: the boat and net store opens to the lower street, the living floor opens at the back to the upper ground at z = 2.75. Retaining walls on both sides hold the bank; their ends are connection points. Hoist and gallery in front. Attic closed.
* **ORRA-2009_MerchantHouseHill**: Enterable. Shop at the lower street, warehouse doors on the first floor at the back at z = 2.95. A street stair climbs along the east side between retaining walls; their ends are connection points. Stair inside through all three levels, attic closed. About 172k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2010_HillsideCottageCross**: Enterable. Stands across the slope: the ground falls by 1.35 m along the 11.4 m front. The room at the low end has a lower ceiling line and a base of stepped footing courses; the terrace wall in front has a connection point. Attic closed. About 118k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2011_ChapelHill**: Enterable. Nave with open trusses and a side aisle; the ground rises from z = -1.95 at the front to 0.15 at the back. A terrace with a long flight leads to the doors. No furniture. The half-sun emblem is an original motif and stands for no real faith. About 134k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2012_CouncilHallHill**: Closed shell, NOT enterable. 13 m front with a stair wing. Lower street at z = -0.15, upper square behind at z = 3.55 with its own doors on the first floor (closed). Only the arcade can be walked through. Windows have dark backing right behind the glass. Two retaining walls with connection points. About 171k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2013_WarehouseHill**: Enterable. Two arched cart doors at the lower street, a loading door on the first floor at the back, level with the upper lane at z = 3.45. Iron columns, inner stair, buttresses and two retaining walls with connection points. Hoists are fixed. About 159k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2014_GranaryHill**: Enterable. One room on staddle stones of different heights: ground z = -2.35 in front, -0.55 at the back, where a short gangway on a stone abutment leads to the door. Hoist in the front gable.
* **ORRA-2015_PierDwellingHill**: Enterable. Front half on piles above a steep shore, back half on a stone base: ground z = -3.3 in front, -0.45 behind. Entered from the side through a boarded porch; deck on the water side. One retaining wall with a connection point.
* **ORRA-2016_ApartmentsHill_Lower**: Enterable. Lower end piece of a stepped apartment wing, three floors and a gable to the low side. All three pieces stand side by side on a street that rises 0.95 m per house: place the middle piece at x + 5.4 m, z + 0.95 m and the upper piece at x + 10.8 m, z + 1.90 m from the lower one; middle pieces can be repeated. Shared side walls are blind party walls. Attic closed.
* **ORRA-2016_ApartmentsHill_Middle**: Enterable. Middle piece of the stepped apartment wing, three floors, party walls on both sides. All three pieces stand side by side on a street that rises 0.95 m per house: place the middle piece at x + 5.4 m, z + 0.95 m and the upper piece at x + 10.8 m, z + 1.90 m from the lower one; middle pieces can be repeated. Shared side walls are blind party walls. Attic closed.
* **ORRA-2016_ApartmentsHill_Upper**: Enterable. Upper end piece of the stepped apartment wing, two floors. All three pieces stand side by side on a street that rises 0.95 m per house: place the middle piece at x + 5.4 m, z + 0.95 m and the upper piece at x + 10.8 m, z + 1.90 m from the lower one; middle pieces can be repeated. Shared side walls are blind party walls. Attic closed.
* **ORRA-2017_ArcadeBayHill**: Covered walk on a hillside: four steps of 0.16 m lift the passage by 0.64 m within the bay, so the next bay is placed at x + 4 m, z + 0.64 m. The back wall holds the hill, with two clay drains and a channel at its foot; bench on the level part, handrail along the steps. Street grade climbs with the bay from z = -0.15 to +0.49.
* **ORRA-2018_StairArchHill**: Stair arch between two lanes on a slope: six steps of 0.16 m climb through the gateway from z = 0 to the upper lane at z = 0.96. Retaining walls 1.8 m long on both sides hold the upper ground and stand 0.8 to 1.0 m above it as a parapet; both free ends are connection points. Clear width 2.4 m, headroom at least 2.1 m at the springing.
* **ORRA-2019_StairTowerHill**: Enterable. Links two street levels: entrance arch at the lower street, second doorway at z = 3.875 to the upper ground (z = 3.72) at the back, winding stair that climbs clockwise through three levels. The west side has openings at z = 3.1 and z = 6.2 that need matching openings in the building beside it. Retaining wall with a connection point.
* **ORRA-2020_MarketHallHill**: Market hall built into a slope: the front stands 1.6 m above the lower street on a coursed platform with a stair 3 m wide, the back is level with the upper street. Rails close the high edges, retaining walls 2.3 m long run on at both front corners and hold the bank beside the hall. Open sides, louvred lantern, slate roof.
* **ORRA-2501_LimestoneWallRepaired**: Panel after several repairs: the window is walled up in brick, the wall head over the door was rebuilt in new brick on a new lintel, fresh squared stones fill the wall under it and the settlement crack is filled with lime and stapled. Two cross plates mark the tie rods of the floor above. The door stands open and can be walked through.
* **ORRA-2502_PlasterWallRepaired**: Plaster panel after several repairs: an old doorway was walled up with rubble around a small window, plaster has fallen in two places down to the brick and the stone, fresh lime patches, filled cracks, two cross plates of tie rods and new stones in the base. No way through.
* **ORRA-2503_TimberFrameRepaired**: Timber-framed panel with replaced members: new door post, new end of the sill beam scarfed on with iron straps, a splint bolted to the split post, one panel closed with bricks and one with boards. The door stands open and can be walked through.
* **ORRA-2504_BrickFoundationRepaired**: Brick foundation with a stone patch, a patch of new bricks toothed into the old bond, a new drain with a clay spout, a stapled crack, two cross plates and a buttress against the bulge at the far end. Under 0001 to 0003 and 2501 to 2503.
* **ORRA-2505_CurvedCornerRepaired**: Quarter-round corner with repairs: one of the two windows is walled up in brick, a patch of new bricks and new dressed stones replace broken ashlar, a stapled crack between the windows and two iron bands hold the curve. Same size and joints as 0005; joins 0001 and 2501. The outgoing wall is turned +90 degrees (Blender) and placed at (2, 2).
* **ORRA-2506_ChamferedCornerRepaired**: Two-storey street corner after a long life: the shop window is walled up in brick under its old beam, the upper storey was rebuilt as a timber frame, one window is boarded, an iron band with cross plates ties the wall head and a raking shore holds the side street face. The corner door stands open. NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof.
* **ORRA-2507_RowhouseRepaired**: Enterable. Ground floor only: 4 x 8 m. The old shop front was closed and turned into a window under the old beam; brick shows where plaster fell. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 4 m. Do not stack a second copy. No roof of its own.
* **ORRA-2508_FishermansHouseRepaired**: Enterable. Fresh boards among the old ones, copper sheets over broken slates, a brick wash-house added at the side, raking shores against the west gable. Attic closed.
* **ORRA-2509_MerchantHouseRepaired**: Enterable. Several windows and a cart arch are walled up, one shop window is left; tie plates, fallen plaster and a shore on the side street. Stair through all three levels, attic closed. About 185k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2510_HillsideCottageRepaired**: Enterable. Old stone half with clay tiles and a rebuilt brick half with slates, tied together by toothed stones; buttresses at the old corner. Ground z = -0.95 in front, 0.35 behind. Attic closed.
* **ORRA-2511_ChapelRepaired**: Enterable. Gable patched in brick, shores along the west wall, tie plates and copper sheets on the roof. Open trusses, no furniture. The half-sun emblem is an original motif and stands for no real faith.
* **ORRA-2512_CouncilHallRepaired**: Closed shell, NOT enterable. 12 m front. Two arcade bays are walled up with small barred lights, one upper window is closed, cracks are stapled, the east wall is shored. The three open bays of the arcade can be walked through. Windows have dark backing right behind the glass. About 222k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2513_WarehouseRepaired**: Enterable. Brick hall with new jamb stones, walled-up openings, a rebuilt strip of brick, many tie plates and two buttresses. Double doors in front and behind, stair, columns. Hoist is fixed. About 155k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2514_GranaryRepaired**: Enterable. Two broken staddle stones are replaced by brick piers, new boards on three sides, iron straps, one shore. Floor 0.95 m above ground. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.
* **ORRA-2515_PierDwellingRepaired**: Enterable. Three new piles among the old ones, patched boards, a store added at the side. Floor 2.7 m above the sea bed, deck and timber flight in front.
* **ORRA-2516_ApartmentsRepaired**: Enterable. 12.4 m front, three floors after many repairs: bare brick and fresh lime, windows walled up or boarded, new tiles in two areas, a shore on the east side. Galleries and doors on the yard side (+Y). Attic closed. About 192k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.
* **ORRA-2517_ArcadeBayRepaired**: Arcade bay that was closed later: the arch is filled with brick around a door and a small window, so the passage behind serves as a store. Stapled cracks, fresh plaster and two tie-rod plates on the face; inside, a new timber frame shores the sagging joists. Same length, depth and height as 0017; the door stands open.
* **ORRA-2518_ArchwayRepaired**: Gateway after a collapse of its left pier: rebuilt in brick between the old base and springing stones, three arch stones and two coping lengths cut anew, stapled joints, an iron tie rod with a turnbuckle across the opening at z = 2.16. Clear opening 2.4 m wide, 2.1 m under the rod.
* **ORRA-2519_StairTowerRepaired**: Enterable. The top storey was rebuilt in brick under a new slate roof; cracks, new stones and iron bands below. Winding stair through three levels; the west side has openings at z = 3.0 and z = 6.0 that need matching openings in the building beside it.
* **ORRA-2520_MarketHallRepaired**: Market hall in use after many repairs: three new posts, splints and iron collars on a split one, two shores under the tie beams, a raking shore on the side street, one bay closed with a low brick wall and three areas of new roof tiles. Paving and grid as 0020. About 149k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_BrickFace_Replaced | 1.0 | 1024 px | 1.32 x 0.98 x 0.82, everywhere |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile_Replaced | 1.0 | 1024 px | 1.28 x 0.98 x 0.82, everywhere |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_Fresh | 4.0 | 2048 px | 1.06 x 1.05 x 1.02, everywhere |
| M_BM_LimePlaster_Ochre | 4.0 | 2048 px | 0.9 x 0.72 x 0.5, everywhere |
| M_BM_LimePlaster_Rose | 4.0 | 2048 px | 0.86 x 0.64 x 0.56, everywhere |
| M_BM_LimePlaster_SeaGrey | 4.0 | 2048 px | 0.68 x 0.77 x 0.79, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Replaced | 2.0 | 2048 px | 1.2 x 1.14 x 1.04, everywhere |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.07 x 0.135 x 0.092, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RoofSlate_Replaced | 1.0 | 1024 px | 1.45 x 1.42 x 1.38, everywhere |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Tarred | 2.0 | 2048 px | 0.26 x 0.24 x 0.23, everywhere |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 52 passed clean, 10 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1501_LimestoneWallQuay: seam_x: 49 of 656 capped seam vertices are more than 1 mm from the opposite edge (worst 334.3 mm): ends are closed, so a visible step, not a hole
* ORRA-1502_PlasterWallQuay: seam_x: 43 of 116 capped seam vertices are more than 1 mm from the opposite edge (worst 227.0 mm): ends are closed, so a visible step, not a hole
* ORRA-1503_TimberFrameQuay: seam_x: 18 of 114 capped seam vertices are more than 1 mm from the opposite edge (worst 227.1 mm): ends are closed, so a visible step, not a hole
* ORRA-1504_BrickFoundationQuay: seam_x: 15 of 329 capped seam vertices are more than 1 mm from the opposite edge (worst 184.9 mm): ends are closed, so a visible step, not a hole
* ORRA-1507_RowhouseQuay: duplicate_faces: 8 triangles duplicate another one in the same place
* ORRA-2002_PlasterWallHill: seam_x: 125 of 201 capped seam vertices are more than 1 mm from the opposite edge (worst 2447.1 mm): ends are closed, so a visible step, not a hole
* ORRA-2003_TimberFrameHill: seam_x: 30 of 106 capped seam vertices are more than 1 mm from the opposite edge (worst 101.3 mm): ends are closed, so a visible step, not a hole
* ORRA-2501_LimestoneWallRepaired: seam_x: 136 of 687 capped seam vertices are more than 1 mm from the opposite edge (worst 333.8 mm): ends are closed, so a visible step, not a hole
* ORRA-2502_PlasterWallRepaired: uv_area: 224 of 10454 triangles (2.14%) have no UV area
* ORRA-2502_PlasterWallRepaired: seam_x: 6 of 66 capped seam vertices are more than 1 mm from the opposite edge (worst 150.2 mm): ends are closed, so a visible step, not a hole
* ORRA-2503_TimberFrameRepaired: seam_x: 16 of 107 capped seam vertices are more than 1 mm from the opposite edge (worst 229.9 mm): ends are closed, so a visible step, not a hole

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows the sunny side, `<name>_rear.png` the other side (exposure raised), `<name>_detail.png` a close view. The white figure is 1.75 m tall, the cube 1 m. Hillside pieces stand on
the slope they are made for. `_assembly_quay.png`, `_assembly_hill.png` and `_assembly_repaired.png` place pieces only by their connection points. The `scene_*.png` pictures show groups with a simple ground; ground, water and
figures in them are not part of the batch.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. The buildings come from the 34 JSON files in `specs/`; `building_generator.py` and the `orra_arch_*.py` files are the building generator of
`tools/A_building_generator`, extended here by `site_parts.py` (porches, docks, damp courses, retaining walls, patches, shores). Wall panels, corners, bays, gateways and market halls come from `wall_sites.py` (quayside),
`wall_hill.py` (hillside) and `wall_repair.py` (repaired).

## What was measured
On the 35 buildings made from `specs/` (all measured on the finished mesh): no wall, post or stair stands in a door or passage, clear sizes of at least 0.95 x 2.10 m, wall skins at the stated thickness, a walking
surface at every floor height, roof over the whole footprint, stair risers of 0.150 to 0.195 m. The first run of this test found real faults, which are corrected: an inner wall in a front door (1516), gallery and hoist
brackets in front of doors (1508, 1516, 2008), upper galleries without an end rail (1516, 2516) and slates coming through the clay tiles at a roof joint (2510). Left on purpose: the flood boards in the arcade ends of 1512
and the walled-up arcade bays of 2512. Small remainders on six buildings: parts that lie in one plane over 0.05 to 0.11 m2, at porch feet and behind the stair of 2009.

A body of 0.36 m radius and 1.92 m height walks from the street through every open door and up every stair of the 32 pieces with floors, once against the collision hulls and once against the visible surface
(`validation/walk_report.json`, tool: `tools/Q_walk_check`). It reaches every floor of all 32. It is a grid test, not a replacement for a walk with the real character in Unreal.

On all 62 meshes: faces point outward (`validation/orientation_report.json`); names, sizes, collision hulls, UVs and normals were compared after re-importing the FBX files (`validation/validation_report.md`).
Wall ends meet their neighbours; where rubble or repaired stones end a wall, single stones are cut a little differently on both sides (listed as `seam_x` notes in the report).

## Known weak points
* **Triangle counts:** 17 of the 62 meshes are above 100,000 (`1508`, `1509`, `1511`, `1512`, `1513`, `1516`, `1520`, `2009` to `2013`, `2509`, `2512`, `2513`, `2516`, `2520`); the heaviest is `1516` with 224,054. Roof tiles, corner stones and patch bricks are single modelled pieces. Fine for Nanite, too heavy without it. There are no manual LODs.
* **Ground is not included.** Hillside pieces need terrain that follows the heights in the table; otherwise the stepped footings hang free or are buried. Their undersides are not made to be seen.
* **Retaining walls end** where the plot ends. Their free ends are finished, but they need the next wall or a bank of earth behind them.
* **Rubble** on the buildings is a texture on a slightly uneven sheet; 1501, 2001 and 2501 are built stone by stone. Side by side, close up, the difference shows.
* **Repairs are modelled in place.** Patches, cracks, tie plates and shores cannot be switched off. If you place the same repaired piece twice in one street, the same patch shows twice.
* **Family likeness:** windows, shutters, hoods, gutters and chimneys are the designs of Batch_005.
* **Council halls 1512, 2012 and 2512** can only be entered as far as the arcade; the windows show dark backing, not rooms.
* **Interiors** are bare and need light in Unreal: with the low sun alone they are very dark. Doors do not move.
* **Collision** is a simple hull per wall section. Shutters, hoods, signs and the balusters of railings are only roughly covered or not at all.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2016_ApartmentsHill` (Lower, Middle, Upper), `2019`, `2503` and `2519_StairTowerRepaired`: open wall and roof ends closed, the head of the slates is bedded, doubled faces removed. `2505_CurvedCornerRepaired`: open edge at the end jambs closed. `1505` and `2005` were built again with the same parts so that source and mesh agree (nothing visible changes). Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1509_MerchantHouseQuay`, `1512_CouncilHallQuay`, `1519_StairTowerQuay`, `2011_ChapelHill`, `2012_CouncilHallHill`, `2511_ChapelRepaired` and `2512_CouncilHallRepaired`: the spikes on the tops of hip roofs and roof lanterns now stand on a small metal boot that covers the ends of the four hip rolls; before, there were black gaps around the foot. In `2012` the corner stones that were only 6 to 7 cm high, at the level of the upper ground, are left out. Origin, size, connection points, collision and material names are unchanged.
* `1503_TimberFrameQuay` and `2003_TimberFrameHill`: the lining of doors and windows now lies 2 mm in front of the posts, and posts that overlap lie 1.5 mm apart; before, they shared a plane and could flicker. Origin, size, connection points, collision and material names are unchanged.
* `2512_CouncilHallRepaired`: in the open arches of the ground floor a strip of stone lay in the same plane as the paving and showed through it. The strip is gone. Origin, size, connection points, collision and material names are unchanged.
* `2515_PierDwellingRepaired`: the patch of boards on the back wall was there twice; now it is there once. Origin, size, connection points, collision and material names are unchanged.
* `2517_ArcadeBayRepaired`, `2518_ArchwayRepaired` and `2520_MarketHallRepaired`: the mortar and the plaster behind the brick now end 3 to 12 mm before the edges, so they no longer share a plane with the linings, the coping and the brick corners. Origin, size, connection points, collision and material names are unchanged.
* Forty-two houses and house fronts of this batch: the irons of the open shutters lie on the shutters (they stood up to 27 mm in front of them), the railings round the stair openings reach their corner posts (15 to 35 mm short), the door rings hang in a staple, the hooks of the arcades hang from a joist and the bells from a yoke. Parts that hung free in the air now touch what carries them: the hip ends of `1509`, `1512`, `2012` and `2512`, the louvred screen of `1508_FishermansHouseQuay`, the mooring rings of `1518_WaterGateQuay` (23 to 26 mm), iron bands, wall anchors, lead patches and boards of the repaired houses `2505`, `2506`, `2508`, `2511`, `2513` to `2515` and `2519` (9 to 26 mm). In `1512_CouncilHallQuay` the slate course over the plinth no longer runs across the two open ends of the arcade. The windows in the thin boarded walls sat 17 to 20 mm behind the inside of the wall with an open joint round the frame; a timber strip on the inside now touches wall and frame (`1513`, `1515`, `2008`, `2015`, `2508`, `2515`). The mooring ring of `1510_HillsideCottageQuay` is fixed to the footing (73 mm in front of it before). The raking shores of the repaired houses `2506`, `2508`, `2509`, `2511`, `2512`, `2514` and `2516` lie against the wall (24 to 30 mm of air before), the shore of `2520_MarketHallRepaired` against its post (58 mm beside it before; its collision hull moved with it by 26 cm). The bearers of the granaries `1514`, `2014` and `2514` reach the floor joists, and the stone bench of `2508` stands against the plinth. Origin, module size, connection points and material names are unchanged; apart from `2520` the collision is unchanged too. With the moved parts the outside size changes a little: `2502_PlasterWallRepaired` 12 mm less deep, `2520_MarketHallRepaired` 260 mm shorter.
