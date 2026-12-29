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

## Further corrections

The pieces named here were built again; import them again if you already have them.

* The letters O, 0 and 8 no longer have a notch where the ring closes. This changes `0481`, `0482`, `0484`, `0487`, `0488`, `0489`, `0491`, `0492`, `0493`, `0496`, `0497` and `0500` where they carry such a letter or number. The outer size of some plates changes by up to 1.3 mm. Origin, connection points, collision and material names are unchanged.
* `0494_CraftsEmblem`: on the head of the mallet, the grain of the wood now runs along the board, before it ran across it.
* Parts that hung free in the air now touch what carries them: the copper cap of `0482_CooperativeSignboard`, the scroll of `0483_MarketDirectionSign`, the arm of `0486_MountainTrailMarker` (32 to 37 mm) and the scroll of `0493_LibrarySign` (20 mm), each also in the version without writing. The sun of the sign over `0492_SchoolEntranceSign` and the mark on top of `0500_CivicFlag_Pole` are joined to their ring. The arm that carries the lantern of `0488_TownMapBoard` is fixed to the roof battens (19 mm below them before). The lower stay of `0493_LibrarySign` no longer runs through the book, and the paint bands and the rope of `0486_MountainTrailMarker` follow the crooked pole (in the version without writing the wood stood out through them). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0482_CooperativeSignboard` 18 mm lower, `0482_CooperativeSignboard_Blank` 18 mm lower.
