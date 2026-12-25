## Checks of this set

* `validation/street_test.py` lays a 19 m street with the measured lengths, pitches and the 5.2101 degree break, crossing, grate, pavements and both ends: 20 pieces, 19 joints, no hole, deepest joint 2.6 cm (normal mortar joint). Report: `validation/street_report.json`. Pictures: `previews/_assembly_*.png`.
* Only three spots of that test street are measured (99.3 cm flat piece, 105.46 cm piece at -19.7151 followed by -18.2747, foot break). The rest is invented to connect them.

## Assumed, please compare

* **Level of the road edge.** The feedback gives the kerb top (6.5 cm above the crown), not how far the paving falls towards the gutter. Built: road edge 3.0 cm and gutter bottom 5.0 cm below the crown. If the real paving differs, `RiseEdge` stands too high or too low by that amount. Change `EDGE` and `GUT` at the top of `street_parts.py` and build again.
* **Quay inlet.** Side and height of the inlet are not in the feedback. The channel meets the edge 2.5 cm below the paving.

## Known weak points

* Pieces with square ends (all ready-made 1 m pieces) open or close at the top of the kerb by up to 5.7 mm at a change of 5 degrees. Fitted pieces close completely.
* The fitter bevels changes of pitch, not turns in plan. A bend in plan is reported and left open.
* A fitted street has many different meshes (57 for the test street with two pavements). Ready-made pieces with a scale of 0.97 to 1.03 along X are cheaper and the difference in stone size does not show.
* `QuayDrain_LayOn` is 8 mm high. Its slot is only 7 mm deep and works by its dark bottom.
* The light versions leave out buried stone faces. If a wall is cut open in the level, the inside is empty.
* A ramp of 1:12 needs 108 cm, so crossings need the 1.20 m pavement. There is none for 90 and 60 cm.
