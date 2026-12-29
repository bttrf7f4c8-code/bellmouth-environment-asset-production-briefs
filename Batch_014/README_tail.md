## Known weak points

* Nothing here has been seen in Unreal: scale, collision and materials are untested there.
* `ORRA-0390` has 40,300 triangles because the wicker is woven rods, not a picture, and `ORRA-0388` has 33,000. Fine with Nanite, heavy without it.
* The glass of the jar 0397 is translucent (`M_BM_LampGlass`). Nanite does not draw translucent parts; use the fallback mesh for that slot.
* The spiral shell in 0397 and the stones in 0398 are simple shapes. They hold up at arm's length, not in a full-screen inspection view.
* The debris 0384 has collision only on the corner that still stands. Boards on the ground are walked over.
* Thin cords use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended: a 5 mm cord has thinner strands than a mooring line.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0395_LeatherSatchel`: the flap is now sewn to the back, goes over the top and hangs down in front with a stitched edge; before, it lay on the bag as a loose sheet with the papers standing through it. The papers now stand in a flat pocket on the back. Origin, size, connection points, collision and material names are unchanged.
* `0387_OpenBarrel`: on the two staves with a handle hole, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the label of `0381_SmallCrate` (16 mm) and the scrap in `0400_SalvageBin`, which comes to rest on what lies below it (9 to 20 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0381_SmallCrate` 9 mm shorter, `0400_SalvageBin` 14 mm lower.
