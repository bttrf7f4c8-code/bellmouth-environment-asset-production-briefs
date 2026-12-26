# Batch_026 - Lighting and street furniture: lane and square versions

Catalog rows **ORRA-0761 to ORRA-0780** (variant V2, compact lane or doorway arrangement) and **ORRA-1261 to ORRA-1280** (variant V3, large public square arrangement): 40 assets and
2 companion pieces. They are the small and the large sister of the street set `ORRA-0261` to `0280` (Batch_009).

None is a scaled copy. In the lane version nearly everything hangs on a wall or folds away, so the lane stays free; in the square version the pieces stand alone and are used from all sides.
The set follows the project owner's concept pictures: street lanterns with scroll brackets, green cast iron, the clay pot with a shrub beside the stairs, yellow-striped cloth, vines over
the street, copper roofs, and the tower with a clock and a bell between two curved green horns, which comes back here as a clock pillar.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing pieces:** on the ground, z = 0. Pieces for a wall have their back at y = 0 and look to -Y (Unreal: +Y).
* **Hanging on a wall** (no ground contact): the pivot is on the wall face. Fixing heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0763` porch lantern | 2.6 m |
| `0775` notice case | 1.5 m |
| `0776` corner boards | 2.6 m |
| `0777` washing line | 3.4 m or more, from wall to opposite wall, 3.2 m |
| `0779` drying rack | 1.9 m |
| `0780` wall clock | 2.9 m |
| `1266` wall light | 3.0 m |

* **Inner corner** (two walls, x = 0 and y = 0; room to +X and -Y): `0766`, `0769`. **Outer corner** of a house: `0776`.
* **Under a ceiling:** `0764`, `1264`, and `0767` under a window head.

## Pieces that go together
* **Clock pillar 1280:** put `HornClock_Bell` on the `bell_axle` point. It swings round local X.
* **Lantern line 1263:** masts 8.17 m apart, centre to centre; the line starts on `line 1` of the first mast (+X side) and ends on `line 3` of the second (-X side). House walls 8 m apart work too.
* **Seat steps 1269:** place the first piece, then each next one on `end`, turned by -30 degrees. Twelve pieces close the ring of 5 m inner radius, six make a half circle.

## Light
Flames are emissive (`M_BM_LampGlow`), and every lamp has one or more `light` points in the manifest (`snap.connections`) for a warm point light. Do not give every flame its own light:
for `1264`, `1267` and `1263` one to three lights are enough. Flames do not flicker by themselves.

## Sizes
| Row | Lane (V2) | Square (V3) |
|---|---|---|
| 61 Street lamp | shepherd's crook, 2.65 m | column with five lanterns, 5.5 m |
| 62 Low light | lit niche beside a doorstep | round stone seat with light below |
| 63 Hanging lantern | on pulleys at a wall arm | line of seven over 8 m, with mast |
| 64 Glass lamp | one fluted bell glass | iron ring with nine globes, 2 m |
| 65 Oil lamp | night lamp with finger loop | storm lamp on a tripod, 1.96 m |
| 66 Wall light | copper leaves in a room corner | shield with three oil bowls, 0.9 m |
| 67 Candles | jar on a wire hanger | copper tray with eleven glasses |
| 68 Bench | folds down from the wall | back to back, iron frames, 3.2 m |
| 69 Curved bench | quarter round in a corner | three tiers of a ring |
| 70 Covered bench | wall seat with a shake hood | vine arbour with a long bench |
| 71 Table | round stone top, two stools | 5 m table with four benches |
| 72 Cups | wall tap with cup hooks | pillar with four spouts, eight cups |
| 73 Planter | folded copper trough | eight-sided bed with tree and seats |
| 74 Pot | clay pot with shrub | man-high glazed jar with tree |
| 75 Notices | glazed wall case | round kiosk with copper dome |
| 76 Signs | two boards on a house corner | post with eight boards and a lantern |
| 77 Washing line | pulleys across the lane | three frames, four ropes, 9 m |
| 78 Shade | cloth over one door | market tent, 7.2 x 7.2 m |
| 79 Drying rack | five arms fan out from the wall | roofed stand with six trays |
| 80 Clock and bell | wall clock with a bell | pillar with four dials and horned bell, 7 m |

