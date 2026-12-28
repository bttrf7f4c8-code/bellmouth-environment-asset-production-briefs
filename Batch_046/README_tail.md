## Materials to set up by hand
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons), listed under `two_sided` in the manifest.
* The glass materials (`M_BM_HallGlass`) have no textures and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* The tide basins `1600` have no water mesh: add a plane at z = 0.42 in each basin.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points. Water, paving, ground, reeds and the green rowing boats are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** 18 of 18 pieces with walkable floors have no unreachable floor (body 0.36 m radius, 1.92 m tall). This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 61 of 61 pieces facing outward.
* **Files:** every FBX was imported again into an empty Blender scene: 61 files, no failure; 15 files carry a notice (texture finer or coarser than the nominal tile on a small part (11), pivot outside the body, on purpose (5)). Results per piece are in `validation/`.
* **What the checks found and what was corrected before delivery:** a wedge on the bollard 1585, the chocks under the water steps 2587 and the bell of the pavilion 2595 were inside out; the clay tiles of the shed 2094 had no boards
  under them, so their backs could be seen from inside. The patched wharf 2081 meets its neighbour in a visible straight joint, as cut planks do; the manifest does not call it seamless.

## Known weak points
* Nothing here has been seen in Unreal.
* **All moving things are static:** cranes, winches, gangways, floats, sluice boards, doors, the bell and the float of the tide gauge. Ropes and chains are not simulated.
* **Loads are rules of thumb.** Buoyancy, piles and cranes were checked roughly for plausible proportions, not calculated.
* **Climbs, not stairs:** the ladder of `1594`, the through stones of `2582` and the pegs of `2596` need climbing logic.
* **Triangle counts above 100,000:** `1598_BreakwaterSegment_Slumped` 167,144, `2594_StorageShed_Boathouse` 121,670, `1599_ObservationPlatform_RockLedge` 111,872, `2098_BreakwaterSegment_CribRepair` 110,342. They count on Nanite.
* **Thin parts** (reed screens of 2599, net meshes, chains) may shimmer in the distance. Check them with temporal anti-aliasing.
* **Low head room** is noted per piece in the manifest: 1.3 m under the hood of `1592` and 1.9 m under the yards of `2091`.
* The tide staff, cone, ball and stripes are shapes made for this world. They are not real navigation codes and carry no letters or figures.
* No water, boats, fish or light sources are included.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1588_FloatingPontoon_IronTanks`: the outer iron bands now sit on the tanks; before, they stood out over the tapering ends. `1590_BoatCradle_ScrubbingGrid`: the bolts now have a washer and a shank; before, some of them hung a little above the worn beam. Origin, size, connection points, collision and material names are unchanged.
