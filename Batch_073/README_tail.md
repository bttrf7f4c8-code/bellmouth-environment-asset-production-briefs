## Materials to set up by hand
* Glass: `M_BM_HarborGlass` (sample bottles) is **translucent**; `M_BM_LampGlow` is a plain **emissive** colour without textures (lamps of the towers). Both are listed under `materials` in the manifest.
* `M_BM_FallingWater` (outfall) comes as a still, opaque surface. In Unreal it has to move: pan the maps along V, that is down the jet. Make it translucent if you like, but then sort it against the pipe.
* `M_BM_HarborWeed` on the sea base and on the drowned pipe is **two-sided** (named in the manifest under `two_sided`).
* All materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with the finished ones of Batch_004, 023, 033 and 069. Sea, river, ground and hills are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** the three test places (hall, bridge, spring) were put together on their connection points: 34 joints, widest gap 0.00 mm. The main of the platform meets the main of the spring house without an offset.
* **Overlaps:** every pair of collision bodies was compared. No two pieces stand in each other; four pairs at the pump hall overlap on purpose (outfall pipes in the wall of the base).
* **Joints seen close:** no faces of two neighbouring pieces lie in the same plane. Inside a piece the check found 75 cm² of doubled faces behind the bolted plates of the two towers; they are hidden.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches every target: into the hall, to the stack and to the edge of the quay; over the bridge from bank to bank; along the platform and down the steps to the water. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 23 of 23 pieces face outward. Nothing can be seen from outside through a missing face, apart from the open ends of the big water main, which are meant to be joined.
* **Files:** every FBX was imported again into an empty Blender scene: 23 files, no failure. Seven files carry a notice, always the same one: their origin lies outside the body on purpose, so that a base, cable or stay goes on the origin of the piece it belongs to. Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **The gallery of the spring house is narrow.** Beside its valve only 0.66 m stay free, so a character of the player's size cannot pass from the platform into the arcade. That was so in Batch_033 already; the platform itself is 1.6 m wide.
* **The curve of the cables belongs to the 48 m span.** Other lengths need other cable pieces.
* **Everything is static.** The bridge does not swing, the outfall does not flow, no smoke and no spray are included.
* **Thin parts** (hangers, handrail wires, lightning rod) may shimmer in the distance. Check them with temporal anti-aliasing.
* **The sea base has no back.** Seen from below or from behind it is open.
* **Sizes are rules of thumb.** Cables, girders and trestles were chosen for plausible proportions, not calculated.
* **My reading of the pictures:** far tower, anchors, trestles, the end of the base and the landing are not shown there; they are my own additions.
* **Open question:** the stack belongs to a boiler, so the pump hall burns something. Whether Orra has fuel of this kind is not known to me; without the stack the hall works as well.
