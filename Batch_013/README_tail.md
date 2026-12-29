## Known weak points

* Nothing here has been seen in Unreal: scale, collision and materials are untested there.
* Everything is still. The bell, the scale, the curtains, the doors and the lids do not move. Cloth is baked: thin closed shells that show from both sides without a two-sided material.
* **Heavy pieces without Nanite:** `ORRA-0367` has 56,500 triangles, `ORRA-0379` 52,100, `ORRA-0352` 44,300 and `ORRA-0362` 40,100. The fish, fruit, pots and woven rods are all modelled. For a
  crowded market without Nanite, reduce them first.
* The lamps of 0357 and 0360 have a glowing burner but no light source.
* The open glass door of the cabinet 0354 has no collision, and neither have the hanging herbs 0370.
* The stand inside the closed stall 0379 is a plain frame, because nobody can see it. Do not cut the cover open.
* Thin cords use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended: a 5 mm cord has thinner strands than a mooring line.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0354_ClinicWallCabinet`: the joints in the back are closed. `0374_BreadCrate`: on the corner posts, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* `0379_ClosedStallCover` and `0368_SackStack`: the necks of the tied sacks are closed. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the iron brackets of `0341_SchoolDesk` (30 mm), the handle of `0346_SchoolBell`, paper and rolls of `0351_ClinicCounter`, the corner irons of `0352_ExaminationCot`, shades and rail of `0360_LibraryReadingDesk`, one fruit and the loose leaves in `0364_FruitBasket`, the bowls of `0366_PotteryStand`, the shelf of `0369_OilJars` and the cord of `0379_ClosedStallCover` (9 to 30 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0360_LibraryReadingDesk` 31 mm lower.
