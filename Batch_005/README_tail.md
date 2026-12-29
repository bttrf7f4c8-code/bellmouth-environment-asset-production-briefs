## Pictures
`previews/<name>.png` shows the sunny front, `<name>_rear.png` the back, usually the shaded side (exposure raised). The white figure is 1.75 m tall, the cube 1 m.
`_assembly_walls.png` and `_assembly_street.png` place pieces only by their connection points and show that the ends meet.

## Rebuild
`python generator.py --previews` rebuilds everything in this folder. The shells come from the JSON files in `specs/`; `building_generator.py` and the
`orra_arch_*.py` files are copies of `tools/A_building_generator`, whose README lists every key. Change a spec and the seed to get another house.

## What was measured
On the finished meshes of the shells: no triangle and no collision hull reaches into a door or passage, clear sizes of at least 0.95 x 2.10 m, inner and
outer wall skin at the stated thickness, a walking surface at every floor height, roof over the whole footprint, stairs with 0.155-0.195 m rise.
All faces point outward (`validation/orientation_report.json`), also single faces checked from both sides with `tools/A_building_generator/facecheck.py`; no two
parts overlap in the same plane by more than 0.05 m2 per building, so nothing large should flicker.

A body of 0.36 m radius and 1.92 m height walks from the street through every open door and up every stair of the ten enterable pieces, once against the collision
hulls and once against the visible surface. It reaches every floor (`validation/walk_report.json`, tool: `tools/Q_walk_check`). The first version of this batch failed
that test in seven houses; the stairs were rebuilt. It is a grid test, not a replacement for a walk with the real character in Unreal.

`tools/view_check.py` looks for surfaces seen from behind. It reports 0012, 0013, 0014 and 0016 because some of its rays start inside closed attics or walls. From places a
player can reach, at most 0.005 % of the rays meet the back of a surface.

## Known weak points
* **Triangle counts:** 0009, 0012, 0013, 0016 and 0020 are above 100,000. Roof tiles, corner stones and jamb stones are single modelled pieces. Fine for Nanite,
  too heavy without it. There are no manual LODs.
* **Repetition:** the plaster panel 0002 shows its patches again every 4 m. The rubble of the shells is a texture on a slightly uneven sheet, not single stones as in
  0001: right next to 0001 the difference is visible. Use 0001 where players come close.
* **Family likeness:** 0008 to 0013 share the same window, shutter, hood and gutter designs. That is meant to look like one town, but a street of only these will look uniform.
* **0004** needs to be sunk into the ground; its footing is not made to be seen.
* **0006** is a facade: open at the back, no floor slab, no roof.
* **0007** is a ground floor only. This batch has no upper storey with windows for it, and the roof bays come with Batch_008 (not yet tried together).
* **0012** cannot be entered; the windows show dark backing, not rooms.
* **0014:** the steps stop 0.38 m short of the door on purpose. The test body crosses the gap; a character with less than 0.20 m radius would fall in.
* **0019** needs a building on its west side; its upper doors open into the air without one.
* **Interiors** are bare and need light in Unreal: with the low sun alone they are very dark. Doors do not move.
* **Winding stair** in 0019: 1.05 m wide with triangular corner steps. Collision follows the steps; walking feel is untested.
* **Collision** is a simple hull per wall section. Shutters, hoods, signs and railings' balusters are only roughly covered or not at all.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0005_CurvedCorner`: the open edge between the wall skin and the end jambs is closed, and faces that lay in one plane there are gone. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0012_CouncilHall`: in the open arches of the ground floor a strip of stone lay in the same plane as the paving and showed through it. The strip is gone. Origin, size, connection points, collision and material names are unchanged.
* `0009_MerchantHouse`, `0012_CouncilHall` (both on the roof lantern) and `0019_StairTower`: the spike on the top of the roof now stands on a small metal boot that covers the ends of the four hip rolls; before, there were black gaps around its foot. Origin, size, connection points, collision and material names are unchanged.
* The thirteen houses `0006` to `0017` and `0019`: the irons of the open shutters lie on the shutters (they stood up to 26 mm in front of them), the railings round the stair openings reach their corner posts (15 to 35 mm short), the door rings hang in a staple, the hook of `0017_ArcadeBay` hangs from the ceiling joist, the bell of `0012_CouncilHall` from a yoke in its turret, and its hip rolls end on the roof. The windows in the thin boarded walls sat 17 to 20 mm behind the inside of the wall with an open joint round the frame; a timber strip on the inside now touches wall and frame (`0015_PierDwelling`). The bearers of `0014_RaisedGranary` reach the floor joists (8 to 11 mm below them before). Origin, module size, connection points, collision and material names are unchanged.
