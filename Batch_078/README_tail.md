## Materials to set up by hand
* `M_BM_WaterSurface` is a **water shader**, as in Batch_033. The vertex colour carries depth (R), foam (G) and speed (B); the manifest names the three helper maps. Foam appears where the foam map is brighter than 1 - G; let it drift along +U. A light milky tint where G is above 0 makes it look like moving water instead of paint.
* `M_BM_FoliageAtlas` (grass tufts, ferns) is **opaque and two-sided**: the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* `M_BM_IronPaintGreen_MainPipe` is the shared green iron with the tint of the town main, see `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The two rapids are shown together with their water, under the name of the `_Water` piece. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_gorge_*.png` pictures show the pieces with the bridge of Batch_073, the river of Batch_033, elbows of Batch_023 and trees and shrubs of Batches 030, 031, 052 and 053. The hills behind are far hills of Batch_076 and single trees that stand on stand-in ground. That ground, the still water, the haze and the sky are **not** part of the delivery; the rows with the group `backdrop` in `placements.csv` belong to it and hang in the air without it.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 28 files, no failure, 10 with a notice: on nine hillside, landing and water pieces the origin lies up to 12.2 m outside the body, on purpose, because they share the foot line of the crag or the river axis; the scree fan has 14 triangles without area out of 171 713.
* **Direction of the faces:** 28 of 28 pieces face outward. The check found three pipe pieces with a few rings turned inside out; they were rebuilt.
* **Faces in the same plane:** none. 102 cm2 on the undersides of the two landing blocks were corrected.
* **Looking in from outside:** 26 of 28 closed. On the two rapids 0.9 % of the view rays meet the back of a pebble at the open ends of the bed; the other river pieces of Batch_033 have about the same value (0.7 to 1.2 %).
* **Joints:** the layout of the gorge has 42 joints, the widest gap is 0.00 mm at the connection points. The main leaves the elbow of the long bridge in the axis of the ledge and ends exactly at the hollow bank.
* **Relief at the joints:** the rock surfaces of two pieces that meet agree within 0.8 mm for 95 % of the points; the largest difference is 7.7 mm.
* **Overlaps:** no two pieces stand in each other by accident.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches 5 of 5 places: landing, middle of the bridge, far landing, path on the south bank and path in front of the spur. This is a geometry test with the collision bodies, not an Unreal test.

## Known weak points

* The pieces are heavy: walls about 250 000 triangles, hillsides 160 000 to 270 000. They are meant for Nanite. There are no light versions yet.
* The backs and the cut ends of walls and hillsides are flat, without relief. They belong against ground, another piece or a thicket.
* The back edges of the bends do not follow the neighbour exactly. That line lies behind the slope and cannot be seen from the path or the river.
* The rapids are open below at both ends, like all river pieces of Batch_033. The next river piece covers this; a free end needs a boulder or a weir.
* The foam is a still pattern. It needs a water material that moves it (see above).
* The two landing blocks, the spur and the fallen blocks are my additions. They are not in the concept picture; they are there so that the bridge, the path and the main can meet.
* The river needs the pieces of Batch_033 upstream and downstream, and the bridge is in Batch_073.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the stretch of the gorge and renders its pictures; it needs the whole repository.
