## Materials to set up by hand
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons), listed under `two_sided` in the manifest.
* `M_BM_HallGlass` (halls 1094, 1095) and `M_BM_HarborGlass` (lantern 1096) have no textures and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
  In the concept pictures the hall glass is reeded; a fine vertical normal map in that material gives the look.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; water, paving and the ground behind are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** the staircase 1087, the boarding bridge 1086 and the platform 1099 were checked with the walk checker of Tool Q against the finished files, once on the collision hulls and once on the visible mesh: 3 of 3 connect their levels. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 49 of 49 pieces facing outward.
* **Files:** every FBX was imported again into an empty Blender scene. This found double end faces on the deck planks of the transit shed 1094; they were corrected before delivery. Results per piece are in `validation/`.
* **Joints:** the timber groyne 0598 and the cargo deck 1081 meet in a visible straight joint, as cut timber does. They are not seamless and the manifest does not call them so.

## Known weak points
* Nothing here has been seen in Unreal.
* **All moving things are static:** cranes, winches, bridge, float, doors, carriage wheels. The jibs, doors and carriage are separate meshes with usable pivots; ropes and chains are not simulated.
* **Loads are rules of thumb.** Buoyancy, piles and crane were checked roughly for plausible proportions, not calculated.
* **Ladders** (0587, 0599, 1082, 1093, 1096) need a ladder volume or climbing logic. They are not walkable stairs.
* **Triangle counts above 90,000:** 1091 (three real-mesh nets), 1094, 1095 and 1098. They count on Nanite; the two halls carry glass, so they need the split described above.
* **1098:** stones stick out over the end of each piece by up to 0.9 m. The last piece of a run needs a head of rocks.
* **1097 and thin lattice bars** may shimmer in the distance. Check them with temporal anti-aliasing and set a far proxy if needed.
* No water, boats, fish or light sources are included.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1084_MooringRing_ChainPocket`: doubled faces in the pocket removed and its back closed. The back of the block now ends 20 cm nearer to the quay face (total depth 0.57 m instead of 0.77 m); this part lies inside the quay wall. Origin, front, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1092_CargoWinch_QuayCapstan`: on the ribs of the drum, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* `1085_TimberBollard_TwinBitts`: the iron caps are closed on the underside. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the bolt of `0590_BoatCradle_LaunchTrolley`, the poles of `0591_NetDryingRack_TwoPost`, the braces of `0593_CraneLatticeFrame_DavitJib`, the winch drums of `0593_CraneLatticeFrame_DavitJib` and `1093_CraneLatticeFrame_QuayJib` (both have an axle now), the ladder of `0599_ObservationPlatform_CrowsNest` (it leans on the edge of the platform now; its top stood 17 cm away from it, and its collision shape follows), the hand rail posts of `0586_Gangway_BoardingPlank` (each stands on an iron foot plate; 29 mm beside the plank before), the ridge board of `0594_StorageShed_TackleStore`, a chock of `1081_WharfDeck_CargoTrack6m`, the pads, braces and springs of `1090_BoatCradle_RailCarriage`, the ridge and rails of `1091_NetDryingRack_DryingHall` (49 mm; its hoists hang on beams with real pulleys now), the gutter board of `1094_StorageShed_TransitBay` (62 mm), roof iron and board of `1095_FerryShelter_IronHall` (15 and 36 mm), gutters, pipe and shelf of `1100_FishCleaningStation_CoveredRow` (22 to 46 mm) and the board of `0600_FishCleaningStation_FoldingBoard`. The weed ribbons on walls, piles and steps grow out of the surface now; their roots hung about 12 mm in front of it (`0581_WharfDeck_PoleBent`, `0582`, `0583`, `0584`, `0587`, `0588`, `0589_SlipwayRamp_HandLaunchTidal`, `0596`, `0598`, `1081_WharfDeck_CargoBent`, `1082`, `1083`, `1084`, `1087`, `1088`, `1089_SlipwayRamp_RailInclineTidal`, `1098`). The boards of `0588_FloatingPontoon_SkiffRaft` lie on two battens (they hung 17 mm above the logs), the hand hoops of `0587_ServiceStair_QuayLadder` stand on their foot plates (11 mm), and the stone over the ladder recess of `1082_QuayWall_DeepBattered6m` is as thick as its neighbours, so one can no longer look through the wall below it. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0581_WharfDeck_PoleBent` 53 mm shorter, `0582_QuayWall_LowLanding` 23 mm less deep, `0583_MooringPost_BoatStake` 38 mm less deep, `0587_ServiceStair_QuayLadder` 6 mm less deep, `0588_FloatingPontoon_SkiffRaft` 3 mm lower, `1089_SlipwayRamp_RailInclineTidal` 3 mm deeper, `1091_NetDryingRack_DryingHall` 55 mm lower, `0594_StorageShed_TackleStore` 11 mm lower, `1095_FerryShelter_IronHall` 17 mm lower, `1100_FishCleaningStation_CoveredRow` 52 mm less deep, `1098_BreakwaterSegment_Mole8m` 29 mm deeper.
