## Known weak points

* Nothing here has been seen in Unreal: scale, displacement, decals and materials are untested there.
* **Large walls show the repeat.** The plaster (0462), the painted boards (0463), the copper (0464) and the cliff (0476) have marks that the eye finds again after two tiles. Break them up with the vertex colours of the kit, the decals or a second scale.
* **The sample panels repeat, on purpose.** Rows 0461 to 0476 use a handful of plain boards, and boards of the same size are the same mesh with another material. They are test boards, not sixteen modelled objects. The manifest marks them `material_sample`, the decal cards `decal_card`.
* The previews of the surfaces are flat panels with a normal map. The depth you see there is shading, not displacement.
* The cobbles (0472) and the path (0473) are for surfaces seen from a distance. Where people walk, use the modelled street pieces of Batch_001, 006 and 011: they have real height and the lower contrast that was asked for.
* The boot prints (0479) are always the same four. Two copies within one view are noticed.
* The map sheet (0488) is an invented coast. It is **not** a map of Bellmouth. Replace the picture when the final layout exists.
* The flag on the pole (0500) is stiff. For movement take `ORRA-0500_CivicFlag_Pole` and `ORRA-0500_CivicFlag_Cloth`. The cloth is one flat sheet and has not been tried in a cloth simulation.
* The beads of the counting frame (0492) and all chains and boards are fixed.
* The lamps of 0481, 0488 and 0490 are meshes with a glowing core. The light itself has to be added in Unreal.
* The figure and the cube in the previews are for scale only; they are not part of any file.
