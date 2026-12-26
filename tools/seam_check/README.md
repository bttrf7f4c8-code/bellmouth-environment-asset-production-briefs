# Joint checker for terrain and water modules

`python tools/seam_check/seam_check.py Batch_0NN/joints.json [--limit .010]`

Reads the finished FBX files, takes the outline of the surface in both end planes and measures how far each outline is from the other. One line per joint, read only.
`joints.json` names the two sides: batch, asset number or the start of its name, the point of the end plane (x, y in metres, Blender axes) and the direction in degrees that points out of the module.

* "OK" means that every point of at least one outline lies within the limit (10 mm by default) of the other one.
* Points more than 12 cm from the partner are counted as "without partner": hidden skirts, closing sheets, or a deeper back.
* A "GAP" at the rear upper edge of a cave module is harmless; a GAP on the face or the floor is not.
