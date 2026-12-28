## Materials to set up by hand
* **One sheet for all houses:** `M_BM_FarTown` is a single 2048 texture of 24 m width with rows of windows, walls and roofs. `M_BM_FarPaint` holds flat colours for iron, timber, sails and hulls. That keeps every piece to two to six material slots.
* **Lit windows:** `M_BM_LampGlow` is a plain **emissive** colour without textures, the same slot as in the earlier batches. Raise or lower it for the whole town at once.
* **Smoke:** `M_BM_FarSmoke` has its shape in the alpha channel of the colour texture. It must be **translucent and two-sided** (named in the manifest under `two_sided`); as a masked material it gets a hard edge. Use an unlit or non-directional lighting mode, otherwise the side turned away from the sun goes dark.
* `M_BM_FarLeaves` (trees) and `M_BM_FarSlope` (grass, scrub) are opaque and tile.
* The far town shows no snow, no banners, no writing and no emblem.

## Air
In the test pictures a stand-in haze lies between camera and town (about 37 % haze at 500 m). In Unreal your fog does that. Without fog the far pieces look too sharp and too saturated.

## Pictures
`previews/<name>.png` shows each piece from much nearer than it should ever be seen. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the intended distance, with pieces of Batch_002, 004, 069 and 074 in front. Sea, near ground, haze and sky are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository.

## Tests
* **Overlaps:** three test places were put together with near pieces of earlier batches in front: harbour (41 pieces), valley (16) and the kitchen window of Batch_074 (61). No pieces stand in each other by accident; nine pairs of near pieces overlap on purpose, such as window sashes in their frame. The far pieces have no collision, so they were compared by their bounding boxes and looked at in the pictures.
* **Direction of the faces:** 29 of 29 pieces face outward.
* **Places where one sees a face from behind:** 15 pieces have some. Most are planned: the back and the lower edge of hills and town blocks, the smoke cards (two-sided material), and the glass roof of the ship hall, whose inner and outer side lie exactly on each other. On ships and houses it is 0.5 to 1 % of the visible surface.
* **Faces in the same plane:** one piece, 265 cm² in all, where iron ribs of the ship hall in the same flat colour cross.
* **Files:** every FBX was imported again into an empty Blender scene: 29 files, no failure. 4 files carry a notice: some triangles without texture area on the two hill edges, and an unusual texture scale of the lit windows (2).
* **Size:** 90,978 triangles for all 29 pieces together; the largest single piece is listed in the table above.
* **What the checks found and what was corrected before delivery:** all thin iron and timber bars (crane lattice, bridge hangers, ribs, masts) were turned inside out. The preview renderer hides that, Unreal would have shown it. The smoke cards stood so far apart that one plume looked like two. The wooded hill was rebuilt because its tree crowns looked like pebbles. A second, smaller smoke card was only a scaled copy and was taken out.

## Known weak points
* **Made for distance.** Windows, doors and roof tiles are painted into the texture, not modelled. Nearer than the distance named with each piece they look flat. The notes in the manifest name the distance.
* **Thin parts can shimmer.** Crane lattice, rigging, bridge hangers and railings are 10 to 35 cm thick, but at 300 m that is less than one screen pixel. Whether your anti-aliasing copes with that has to be seen in Unreal.
* **The hills are open at the back** and have no underside. Do not place them where the player or a flying camera can look at them from behind.
* `FarTown_HillEdge_Left` and `_Right` share a mirrored layout; houses, trees and colours differ.
* **The wood of `FarHill_Wooded300m`** consists of single crowns with few faces. It is meant for 300 m and more.
* **The smoke stands still.** Two crossed cards show a picture; from straight above and exactly along the wind they give themselves away.
* **Lit windows are fixed** in number and place per piece. When a block is repeated, the same windows are lit again.
* No LODs were made by hand, and there is no collision.
* **Nothing has been opened in Unreal:** fog, colours in your light, Nanite on the lattice parts and frame cost are unverified.
