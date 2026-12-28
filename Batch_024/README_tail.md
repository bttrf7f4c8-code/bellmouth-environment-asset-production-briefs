## Materials to set up by hand
* `M_BM_LampGlass`, `M_BM_PaneGlass` (lamps, windows, glass roofs): no textures, need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* The glow slot of the lamps is emissive and has no texture. Drive it with a parameter so that lamps can be switched.
* Cloth (awnings, canopies, sails, boat covers) has thickness and does not need Two Sided. It does not move.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; water, paving, the quay and the ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** the tram island 0912 and its ramp, the cart ramp of the cargo platform 1412 and the hut 1420 were checked with the walk checker of Tool Q against the finished files, once on the collision
  hulls and once on the visible mesh: 4 of 4 pass. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds every piece facing outward (`validation/orientation_report.json`).
* **Files:** every FBX was imported again into an empty Blender scene. Results per piece are in `validation/`.

## Decisions for the project
* **Do boats in Orra burn fuel?** The harbour pictures show smoking ships, so `1405` is built as a steam ferry with a funnel. No smoke is included. If the answer is no, use the launch `0905` instead.
* **How the tram is powered:** the street picture shows an overhead wire, so the tram has a collector pole. Wire and masts are not part of this batch.
* What pulls the large wagons is not in the brief, so there is no harness.
* The line map on `1417` is a decoration. It does not show the real layout of Bellmouth.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Wheels, rudders, booms, tongues and levers are part of their mesh, no rig, no sockets for seats.
* **Water shows inside open boats** (`0905` to `0908`, `1406`, `1408`) unless it is masked in Unreal.
* **Collision is coarse on vehicles:** cabins, deck houses and the tram saloon are closed blocks, although one can look inside.
* **Triangle counts** above 90,000: see the table below. They count on Nanite; the pieces with glass need the split described above.
* **Loads and stability** were checked for plausible proportions only, nothing was calculated.
* **1415:** the crossover is one 12 m piece and only fits straight, level street.
* Thin parts (rigging, chains, glazing bars) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0906_Dory_FlatBottom`, `0907_CanopyPunt_CrateLoad` and `1407_CargoBarge_HoopedCover`: the grain of the bottom boards now runs along each board; before, it ran across. Origin, size, connection points, collision and material names are unchanged.
* `1407_CargoBarge_HoopedCover`: the canvas no longer sags into the coaming, whose edge showed through it. Origin, size, connection points, collision and material names are unchanged.
