## Materials to set up by hand
* `M_BM_WindowGlass`, `M_BM_HarborGlass` and `M_BM_HallGlass` have no textures and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* `M_BM_LampGlow` is emissive and has no texture. Drive it with a parameter so that lamps can be switched. The `light` connections say where the light belongs.
* `M_BM_FallingWater` (jets of `2241` and `2741`): opaque streaks. Pan the texture along V, or hide the section and use a water effect.
* `M_BM_WaterFilm` (water in basins, wells, troughs and drains) is a flat stand-in; swap it for the project's water.
* Slots ending in `_Replaced` are the same textures in a lighter tint; they are the new boards, stones and pipes of the repaired pieces. To age a repair, give the slot the plain material.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; plain walls, paving, ground, the sea and lamp light are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 74 files, no failure; 9 files carry a notice (texture finer or coarser than the nominal tile on a small part (8), pivot outside the body, on purpose (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 74 of 74 (`validation/orientation_report.json`).
* **Walking:** The five pieces one can enter or climb (`1741`, `1742`, `1745`, `1760`, `2746`) were walked with a stand-in: all floors named in `walk_floors.json` can be reached and no part of them is cut off. This is a geometric check with a stand-in for the character (0.36 m radius, 1.92 m tall), not a walk in Unreal.
* **Joints:** 25 joints were measured (`validation/joints.txt`). Town main pieces of the same bore, cased and mended ones included, meet `ORRA-0247` to `0249` within 7 mm at the flange. The stave pipe is thicker than the copper one and stands up to 14 mm proud at the flange. Gutters meet their own kind exactly; `2751` meets `ORRA-0251` within 11 mm. At the settling box `1751` the section changes on purpose (up to 53 mm).

## Known weak points
* Nothing here has been seen in Unreal.
* **Moving things are static.** Rotors, levers, flaps and the filling arm have usable pivots, but there is no animation. Hand wheels, doors, lids and hatches are part of their mesh and fixed.
* **No interiors** in the tank houses, wind houses and filter sheds; their doors do not open.
* **Heavy pieces:** no mesh is above 100,000 triangles; the heaviest are `1745_CisternHouse_TapPorch` with 62,264, `1741_AlcoveFountain_SlateHood` with 46,028 and `1743_WellHouse_HatchGable` with 42,622, about 1.07 million for all 74. They count on Nanite.
* **Thin things** (netting of `2258`, bars, guy ropes, lamp scrolls) may shimmer in the distance.
* **Loads and flow are rules of thumb.** Proportions were checked for plausibility, nothing was calculated.
* `OldTank_NewStaves` has a ladder without a ladder volume.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1759_CulvertMouth_CoveredChannel`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. The vault is now made of whole stones, seen from above as well, and the two open corners between vault and wall are closed. Origin, size, connection points, collision and material names are unchanged.
* `1742_PumpShelter_LeanTo`, `1743_WellHouse_HatchGable`, `1745_CisternHouse_TapPorch`, `1750_RainButt_SlattedBooth`, `1760_FilterShed_Verandah`, `2743_OldWell_SplicedPosts` and `2746_OldTank_NewStaves` (pails, casks and vats made of staves): the inside follows the taper of the outside and no longer comes out near the bottom, and the joints between the staves have proper side faces. Origin, size, connection points, collision and material names are unchanged.
* `1759_CulvertMouth_CoveredChannel`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
* `1744_JarRack_TiledHood`: the hood now has closed boarding and a fillet under the clay tiles, and the lowest tiles have undersides; before, one saw through the tiles from below. The lids of the two jars are closed at the rim. Origin, size, connection points, collision and material names are unchanged.
* `1759_CulvertMouth_CoveredChannel`: the back plate now goes down behind the bed and the water reaches the back and the sides; before, there was a line of light round the water. Mortar closes the slit under the coping and the joint between vault and headwall. Origin, size, connection points, collision and material names are unchanged.
