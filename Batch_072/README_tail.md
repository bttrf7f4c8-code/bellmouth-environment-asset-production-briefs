## Materials to set up by hand
* Glass: `M_BM_HallGlass` (conservatory, bicycle lamps, clock) and `M_BM_HarborGlass` (lanterns) are **translucent**; `M_BM_LampGlow` is a plain **emissive** colour without textures. All are listed under `materials` in the manifest.
* `M_BM_HarborWeed` on the piles is **two-sided** (named in the manifest under `two_sided`).
* New here: `M_BM_SeaSalt`, `M_BM_BrinePan`, `M_BM_LeatherTan`. All others are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with finished ones of Batch_005, 019, 024, 026 and 044. Water, grass and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** the six test places (street, end of the line, salt works, headland, garden, footbridge) were put together on their connection points: 44 joints, widest gap 0.00 mm. The contact wire ends in the clips of span wire and mast without an offset.
* **Overlaps:** every pair of collision bodies was compared, without exceptions. Those that overlap are meant to: a bicycle stands with its wheel in the stand (0.23 m), the roof timbers of neighbouring salt shed bays share 0.08 m. Nothing else touches.
* **Joints seen close:** no faces of two neighbouring pieces lie in the same plane.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches every target: along the street and past the masts, round the salt pans and into the shed, up the steps and through the door of the conservatory, over the footbridge from landing to landing and into the lookout bay. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 37 of 37 pieces face outward. A second test looks from outside for places where one sees into a hollow mesh: only the open rims of the clay tiles at the cut ends of `SaltShed_Bay4m` (0.31 % of the surface, covered by the next bay or the end wall).
* **Files:** every FBX was imported again into an empty Blender scene: 37 files, no failure. 11 files carry a notice: origin outside the body on purpose at eight pieces (wires hang above their origin), rope with a finer texture than its nominal tile on two, and 1 % of steep corner normals on the bracket clock. Results per piece are in `validation/`.
* **What the checks and pictures found and what was corrected before delivery:** cut ends of floors, posts and glass edges were open, because the cutting routine skipped bodies with sharp corners; light showed through under the gable of the salt shed; the two insulators at the end of the line did not touch each other; turquoise water ran out of a channel full of pink brine; the fan lights had no hub; the paint on the clock dial ran in circles.

## Known weak points
* Nothing here has been seen in Unreal.
* **Thin parts** (wires, spokes, cables, glazing bars) may shimmer in the distance. Check them with temporal anti-aliasing.
* **Everything is static.** Wheels, bell, clock hands, sluice boards and doors do not move, the brine does not flow.
* **The conservatory needs a house.** Without a wall behind it the back is open.
* **The end faces of single bays are only closed, not finished.** At the end of a row always set the end wall.
* **Sizes are rules of thumb.** Masts, bents and glass roof were chosen for plausible proportions, not calculated.
* **My reading of the pictures:** they show most of these things from one side and partly hidden. Backs, undersides, the switch pillar, the channel gates and the inside of the salt shed are my own additions.
* **The strip under the eaves of the salt shed is open** on purpose, so that air passes over the salt.
* **Open question:** the dials of the bracket clock and the horned clock tower have twelve strokes. Whether Orra divides its day into twelve is not known to me.
