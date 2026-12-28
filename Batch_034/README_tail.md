## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures, `python kit_test.py` the kit tests (needs `bpy`, Batch_018 and `tools/` beside this folder).

## Tests
* **Re-import:** every FBX file was loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Faces:** every surface was checked for parts that are turned inside out.
* **Kit test** (`python kit_test.py`, numbers in `validation/kit_report.json`): six small buildings and yards put together from this batch and Batch_018.
  * *Joints:* timber and plaster walls and gables end on the grid line within 1 mm, walls and foundations of stone within 8 mm (hewn edges). Roofs and eaves reach 5 cm past the line on both sides, so neighbours overlap like laid tiles; posts of fences, gates, galleries and sheds stand on the line and are shared.
  * *Moving parts:* doors, leaves, hatch, sash, sliding door and crane trolley were moved through the ranges in the table above without hitting their frames. The garden gate leaf touches its stop by 1 mm when shut.
  * *Surfaces in the same plane (flicker):* one spot of 4 cm² where two `FullWall_Frame_4m` meet in an inner corner. Nothing else.
  * *Light:* 12 000 lines were shot from inside each of three closed rooms. 284 to 369 went out through windows and lattices, none through a joint.
  * *Walking* (body 0.36 m radius, 1.92 m high, step 0.45 m; once on the visible mesh, once on the UCX hulls): all twelve floors are reached, among them the cart ramp, the barrow ramp, the outside stair up to gallery and upper storey, the covered lookout, hall and cart shed. On the iron balcony of `0734` there is room for one person to stand, at the bench of `0738` for 0.6 m² of standing room.

## Known weak points
* **Nothing has been seen in Unreal.**
* **No roof over the bay-window corner `1230`:** this folder has gables only. Close the corner with a floor above, as in `_assembly_inn.png`, or use the roof `RoofCorner_Cut4m` of Batch_075, which also holds hips and valleys.
* **`0733` is a ship's stair of 56 degrees.** The 0.36 m body of my walking test does not get up it, and a standard Unreal character probably will not either. Treat it like a ladder (climbing code or a ladder volume). For normal walking use `StairModule_2m` or `1233`.
* **`0740` has rungs only.** Without climbing code its deck is reached from a floor beside it.
* **`1238`:** the crane rail hangs from the trusses; hook and chain are one stiff mesh, they do not hang or turn by themselves.
* Glass sits in separate meshes for `1227` and `1230`; sashes, the rooflight of `1231` and the lantern `1232` carry their panes in the same mesh, so switch Nanite off for those if the glass should be see-through.
* Two equal panels side by side show the same boards and stones. Mix panel types on long walls.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* 22 pieces built again: `0724` lattice, `0726` lamp niche, `0728` doorway, `0729` gable tip and upper gable, `0731` eave and roof panel, `0732`, `0733` steep stair, `0734`, `0737`, `1227` wall, `1228` leaf, `1229`, `1231` eave and skylight panel, `1232`, `1233` wide base, `1237`, `1238` trolley, `1239`, `1240`. Sawn ends are closed, faces in one plane are separated, two `1239` in a row and `1229` on its neighbours no longer share faces.
* `0737_SettlementGate_Lych_2m`: the four struts of the roof frame stopped 5 cm short of the rafters and now run into them. `1233_StairModule_WideBase`: source and mesh agree again.
* The outline of the two `0729` gables moves by about 1 mm; all other sizes, and origin, connection points, collision and material names of all pieces, are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1228_DoorwayWall_Sliding_4m`: on the board under the rail, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
