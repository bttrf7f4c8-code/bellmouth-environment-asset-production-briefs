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
