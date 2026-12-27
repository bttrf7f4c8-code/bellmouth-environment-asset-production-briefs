## Materials to set up by hand
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons), listed under `two_sided` in the manifest.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the new pieces with the finished ones of Batch_001, 004, 011 and 021, connection point on connection point. Water and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository, because it uses `tools/placement` and the neighbouring batches. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values and can be used as an example for building a quay.

## Tests
* **Joints:** the pieces were set together with the finished ones of Batch_001, 004, 011 and 021 on their connection points. Quay: 45 pieces, 27 joints, widest gap 0.00 mm. Mole: 9 pieces, 0.00 mm. Streets: 30 pieces. Collision bodies overlap only where pieces are meant to reach into each other: the joint pier covers the ends of two quay walls (0.66 m), bollards are rooted 0.30 m deep in the quay, the end post of the railing stands in the last rail (0.13 m), and the round end of the crown wall on the mole is built against the foot of the beacon tower (0.60 m). (Corrected on 2026-12-27: the first version of this text said that nothing overlaps. That test had left the joined pieces out.) The floats lie 60 mm apart on purpose; the link plate covers that gap.
* **Walking:** the mole head and the cross float have no unreachable floor (body 0.36 m radius, 1.92 m tall). This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 23 of 23 pieces facing outward. A second test looks from outside for places where one sees into a hollow mesh: 0 pieces above 0.3 % of the view.
* **Files:** every FBX was imported again into an empty Blender scene: 23 files, no failure, no warning. Results per piece are in `validation/`.
* **What the checks found and what was corrected before delivery:** two surfaces lay in the same plane on the end faces of the corners and showed black; the mole head had gaps between its paving stones and loose blocks beside it; weed was hidden behind the stones. In the finished piece `1098` of Batch_021 a slit was found under the crown wall and closed; that correction is already in Batch_021.
* **Left as it is:** on the joint pier and the cross float two weed ribbons of 2 to 4 cm2 share a plane.

## Known weak points
* Nothing here has been seen in Unreal.
* **Triangle counts above 100,000:** `1098_BreakwaterSegment_MoleHead` 250,438 and `0098_BreakwaterSegment_RoundHead` 134,352. They count on Nanite. Without Nanite they need LODs.
* **Repeats:** a run of several equal corners shows the same stones and the same weed. Put walls or the short length between them and turn round bollards.
* **Joints with other families** (`1082`, `2582`) are only covered by the joint pier, not made to match stone by stone.
* **All moving things are static:** floats, link plates, chains and ropes are not simulated. The floats do not follow the tide by themselves.
* **Sizes are rules of thumb.** Wall thickness, blocks and bollards were chosen for plausible proportions, not calculated.
* **Thin parts** (weed, ropes of the railing) may shimmer in the distance. Check them with temporal anti-aliasing.
* No water, sea bed or ground behind the walls is included.
