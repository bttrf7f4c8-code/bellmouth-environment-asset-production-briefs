## Known weak points

* Nothing here has been seen in Unreal: scale, collision, water and materials are untested there.
* Wheels, doors, blades of the switch and rudders are fixed. A cart that is pushed or a door that opens needs its own version; tell me which.
* The step from the floating pontoon ORRA-0088 to the ferry's boarding gap is 1.22 m above the water. That needs a gangway or steps, which this batch does not contain.
* The ferry is an outside model. Its cabin has a floor, two benches and an open doorway, and nothing behind the windows that would bear a close look. The window glass is translucent (`M_BM_PaneGlass`): no Nanite on that part.
* The collision of all four boats is a floor and two side walls in short pieces, so a figure can stand inside. The thwarts of the skiff and the rowboat, the oars and the loose gear have no collision.
* The ballast of the track ends in a straight edge on both sides. On uneven ground cover that edge with grass or soil.
* Thin ropes use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0413_RailStraight` (4 m and 2 m), `0414_RailCurve` and `0415_RailSwitch`: the sawn end of the rail is closed over its whole height; before, the web was open. In `0413` and `0414` the marks on the rail head lie 1 mm deeper, so they no longer share a plane with it. Origin, size, connection points, collision and material names are unchanged.
