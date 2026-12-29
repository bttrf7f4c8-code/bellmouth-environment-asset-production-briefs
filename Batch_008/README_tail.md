## Tests of the finished FBX files

Both tests are part of the folder and can be repeated: `python fit_test.py` and `python snap_test.py` (they need `bpy`). Reports: `validation/fit_report.json` and `validation/snap_report.json`.

* **Doors and windows in Batch_005 wall openings:** see the table. No frame cuts into the wall face or the stone trim. 0046 and 0049 touch the wall on purpose.
* **Swing:** every moving part was turned or pushed through its range against frame, wall and trim without contact. The plank door also swings freely over the
  platforms and balconies 0035, 0036, 0037, 0039 and 0040.
* **Closed roofs:** 12,000 rays from inside a test house per roof kind; none reached the sky.
* **Walking:** a body 0.72 m wide and 1.92 m tall reaches the floor of 0037, 0039 and 0040 (`validation/walk_report.json`), and gets through an open door on both stairs with a body of 0.60 m.
* **Joints:** repeating roof modules have no holes and a median step of 0 to 2 mm. The 26 mm at the clay roof is the wave of the tiles. The gallery floor meets at an ordinary plank gap of 5 to 8 mm.
* **Loose parts:** `loose_parts.py` looks for parts that hang free in the air. It found real faults that were corrected (grille scrolls, soffit of the lantern, side panels of the display window). What it still names
  is meant to be so: shutter pintles that sit in the house wall, guide rollers on the ground, planks and slates with joints of 3 to 6 mm, the swan neck that ends inside its open hopper, hidden joints of 5 to 14 mm behind parapets and wall plates, and the boarded ceiling of the hip roof, which has no beams above it (65 mm to the next part, not visible). Two meshes with over 130 loose slates or leaves are skipped.
* **Faces turned the wrong way:** none by the orientation test. The stricter face check (`tools/A_building_generator/facecheck.py`) names two of 79 meshes, `ClayGableRoof_Bay4m` (0.12 m2)
  and `ClayGableRoof_GableEnd` (0.06 m2). These are the open tile ends at the bay line, which the next piece covers. With two bays and both ends joined, only slivers of 2 to 6 cm2 under tile laps remain.
* **Neighbours in the same plane** (they would flicker): checked for every roof, stair, door and window in place. What is left are strips of a few square centimetres.

| Frame | Opening (m) | Smallest gap left / right / head / sill (mm) | Smallest gap to stone trim (mm) | Rays that pass through |
|---|---|---|---|---|
| PlankDoor_Frame | 1.12 x 2.24 | 20 / 20 / 20 / floor | 6 | 248 of 52,080 |
| WarehouseDoor_Frame | 2.0 x 2.5 | 21 / 20 / 20 / floor | 5 | 17 of 103,896 |
| TownDoor_ArchedFrame | 1.2 x 2.4 | 20 / 20 / 32 / floor | 7 | 14 of 56,616 |
| StoneDoorFrame_Recessed | 2.0 x 2.5 | built into the wall, no gap by design | - | 527 of 103,896 |
| KitchenWindow | 0.8 x 0.8 | 20 / 21 / 17 / 15 | 3 | 0 of 13,300 |
| DisplayWindow_Canted | 2.4 x 2.15 | overlaps the wall face by design | - | 3 of 107,600 |
| ClerestoryWindow | 0.6 x 2.2 | 20 / 20 / 17 / 15 | 3 | 85 of 27,500 |
| ArchedLeadedWindow | 1.1 x 1.7 | 22 / 21 / 27 / 16 | 4 | 0 of 36,052 |
| CasementWindow_Frame | 1.0 x 1.3 | 21 / 21 / 17 / 16 | 4 | 0 of 27,058 |
| LouverBlind_Frame | 1.0 x 1.3 | 21 / 22 / 17 / 16 | 3 | 6719 of 27,058 |
| TransomWindow_Frame | 1.12 x 0.45 | 22 / 22 / 17 / 16 | 16 | 22 of 10,416 |

The rays that pass go through plank joints and the 3 mm play of sashes, and through the open blades of the louver blind. The gaps around the frames are closed behind by a mortar strip.

## Known weak points

* Nothing here has been seen in Unreal.
* 0046: the jambs are plain. The splay is right, but there is little to see close up.
* 0041: the thumb latch looks rough from less than half a metre.
* 0036: the scroll panel in the railing is small for the width of the balcony.
* 0043 and 0052 need round-headed openings. The arch of the Batch_005 trim is built from straight stones and comes up to 27 mm into the curve; the frames leave room for that.
* 0047 is a surround only. Hang the leaf and frame of 0041 in it.
* 0044 reaches 0.7 m below the street. Cut a hole of 1.04 x 1.30 m into the ground, or keep the leaves shut.
* 0057 has a small fixed planting. Swap in plants of Batch_007 if they should move in the wind.
* The leaves have simple box collision. A leaf that moves in the game needs its own movable actor.
* Long rows of the same roof bay repeat the same tiles. Break them up with 0032, 0033 and 0034.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0023_ShallowHipRoof_End`: the feet of the metal hip rolls are closed. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0026_CurvedSlateRoof_GableEnd`: the end of the ridge roll is closed; before, one looked into an open half pipe. Origin, size, connection points, collision and material names are unchanged.
* `0039_TimberStair_QuarterTurn`: the pointed caps of the newel posts now have four sides like the posts; before, they had five. Origin, size, connection points, collision and material names are unchanged.
* `0030_Downspout_SwanNeck`: the two side irons now sit in the rain head; before, they lay in one plane with its sides. The piece is 47 mm narrower across the pipe; origin, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the rail board of `0045_SlidingDoor_Track` reaches its bracket (11 mm) and the sill board of `0049_DisplayWindow_Canted` lies on its brackets (30 mm). The ends of the shelf in `0049` no longer stick through the slanting panes (3 cm). Origin, module size, connection points, collision and material names are unchanged.
