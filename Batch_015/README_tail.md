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

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Parts that hung free in the air now touch what carries them: the bolts of `0402_FreightWagon` (12 and 45 mm), two clods in `0403_Wheelbarrow`, the brass strips of `0405_PassengerFerry`, the cross bar of `0409_OarSet` (35 mm), the brackets of `0417_TimetableBoard`, boards, steps, handles and lamp hooks of `0418_FreightCarriage` (the steps hung 88 mm below the sole) and rope, boards and pegs of `0420_TrailWaystation`. The free-standing mark on `0405_PassengerFerry`, `0407_CoveredRiverboat` and `0416_WaitingPavilion` has a thin bar behind it that carries sun and waves (they stood loose in the ring), and the columns of `0416_WaitingPavilion` reach their beam. The two lanterns of `0407_CoveredRiverboat` hang on a rod from the roof hoops; they hung in the air 7 cm below them. Two gaps one could look through are shut: between the boards of the barrow tray and in the corner piers of the waystation. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0416_WaitingPavilion` 19 mm shorter, `0418_FreightCarriage` 26 mm less deep.
