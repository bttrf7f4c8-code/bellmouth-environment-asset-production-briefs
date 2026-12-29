## Tests of the finished FBX files

`python fit_test.py` sets every frame into a wall opening of the named size and moves every part through its range against the finished files; it needs `bpy` and `tools/` beside this folder. Report:
`validation/fit_report.json`. `python loose_parts.py` lists parts that touch nothing (run it from the folder above).

* **Openings:** no frame touches its wall except on purpose: the stop ring of the iron windows 0550 and 1050 laps up to 9 mm over the arch stones, the twisted bars of 0559 and the wheel guards of 1042 are let
  into the wall.
* **Moving parts:** all ranges in the table above are free. The only contact is the rod of `IronShutter_Right`, which stands in the sill while it is shut.
* **Light:** straight rays through every filled opening. What is left are single points of light at the corners of mouldings. Gaps left on purpose: 15 mm under the leaves of 1042; around the frame of 0556,
  where the window behind closes the opening; the open pieces 0546, 0559 and 1046.
* **Faces turned the wrong way:** none, by the orientation test.
* **Loose parts:** what the script still names is meant to be so. Floor guides (0545, 1045), end stops (1045), shutter pins on the house wall (0548, 1048) and the sill stone in the floor of 1046 have no
  contact with the rest of their mesh because wall or floor holds them. Everything else is a joint of up to 7 mm. 0557 and 1057 are left out of this test: plants have too many separate leaves.

## Known weak points

* Nothing here has been seen in Unreal.
* Behind the windows there is no room and no curtain. With see-through glass you look into the bare house.
* The leaded windows 0552 and 1052 are the heaviest windows: every pane is its own piece of glass between lead bars.
* 1042 has no arch. For the arched opening of 2.50 x 2.95 m of the harbour warehouse a straight stone lintel is missing.
* 1045 is 3.16 m high with its wheels. Check string courses, awnings and eaves above it.
* 1046 pushes the door 9 cm further back than usual; the back of the door frame then stands 8 mm out of a wall of 0.30 m.
* 1047 and 1049 need plain wall above the opening (1.0 m and 0.30 m). They do not fit under a low string course.
* 1048: the casement only opens while the right shutter is open. 1055: the lower leaves open only after the upper ones, their drip strip laps over the joint.
* 0556: the fins need one common angle. The link bar has to be moved with them, see its note.
* 1056 has two states, no rolling movement. 0554 needs two linked turns; the second leaf hangs on the first.
* The shaft under 0544 and 1044 ends at 0.62 and 0.67 m. The cellar below is not modelled.
* The plants of 0557 and the ten pots of 1057 are part of the mesh and always the same. Turn or mix them on long fronts.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0545_TelescopeDoor_Track`: on the board behind the track, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the head board of `0545_TelescopeDoor_Track` (18 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0545_TelescopeDoor_Track` 7 mm less deep and 7 mm lower.
