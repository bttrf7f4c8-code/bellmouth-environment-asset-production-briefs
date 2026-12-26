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
