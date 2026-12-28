## Known weak points

* Nothing here has been seen in Unreal: scale, collision and materials are untested there.
* Cloth is still: curtains, hangings and the repair sail do not move. They are thin closed shells, so they show from both sides without a two-sided material.
* Doors and drawers are fixed. 0322 and 0338 have some modelled open; 0306 and 0307 are closed and empty of detail inside.
* The kiln 0327, the loom 0334 and the wheel 0328 are standing models. No part turns on its own.
* `ORRA-0329` has 36,500 triangles because every pot is modelled. `ORRA-0320` has 38,300 because the wicker is woven rods, not a picture. Fine with Nanite, heavy without it.
* Thin cords use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended: a 5 mm cord has thinner strands than a mooring line.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0306_Wardrobe`, `0307_DrawerChest` and `0338_SmallPartsCabinet`: a thin loose tongue inside the boards closes the open joints of 4 mm, so no light comes through. `0307` and `0312_Bookshelf`: sides and back now reach the underside of the top; `0307` also has a bottom board. Origin, size, connection points, collision and material names are unchanged.
* `0310_DiningChair`: in the two bent rails of the back, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
