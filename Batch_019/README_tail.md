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
