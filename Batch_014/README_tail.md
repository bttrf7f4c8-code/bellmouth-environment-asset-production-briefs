## Known weak points

* Nothing here has been seen in Unreal: scale, collision and materials are untested there.
* `ORRA-0390` has 40,300 triangles because the wicker is woven rods, not a picture, and `ORRA-0388` has 33,000. Fine with Nanite, heavy without it.
* The glass of the jar 0397 is translucent (`M_BM_LampGlass`). Nanite does not draw translucent parts; use the fallback mesh for that slot.
* The spiral shell in 0397 and the stones in 0398 are simple shapes. They hold up at arm's length, not in a full-screen inspection view.
* The debris 0384 has collision only on the corner that still stands. Boards on the ground are walked over.
* Thin cords use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended: a 5 mm cord has thinner strands than a mooring line.
* The figure and the cube in the previews are for scale only; they are not part of any file.
