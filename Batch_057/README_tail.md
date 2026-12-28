## Materials to set up by hand
* **Glass** slots (M_BM_AmberGlass`, `M_BM_LampGlass`, `M_BM_PaneGlass) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Glow:** `M_BM_LampGlow` (flames, embers, the glowing fire door) is emissive. Drive it with a parameter, so that fires can go out. Smoke, steam and heat are not part of the delivery.
* **Water** in tubs, bowls and buckets is a flat stand-in; swap it for the project's water or leave it opaque.
* **Herbs and garlic leaves** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed).
* Slots ending in `_Replaced`, `_Fresh`, `_Charred`, `_Sooted`, `_Scrubbed`, `_Limewash` and similar are tints of one texture set each; a material instance with another colour is enough.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; very small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 30 files carry a notice (texture finer or coarser than the nominal tile on a small part (26), uv area (8), pivot outside the body, on purpose (4)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Doors, lids, drawers, taps, the hearth crane and the spice stand do not move and have no pivots of their own.
* **Open flames without protection:** the lit range, oven, hearth and tea warmer have no trigger volume or damage. The hulls only stop the player.
* **Drain grooves, holes of the pierced spoon and finger holes** are dark shapes on the surface, not cut in.
* **Hearths need a chimney or a hood** above the shelf; they end below the ceiling.
* **Heavy pieces:** no mesh has more than 100,000 triangles.
* Food was modelled from general knowledge, with ordinary fruit, fish and bread. If Bellmouth eats something else, tell us and the plates change.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1782_GardenOven_FireLit`, `1783_CraneHearth_PotOverFire`, `2282_CubeOven_PantileRoof`, `2782_BandedOven_RubbleDrum` and `2783_ProppedHearth_OddTiles`: the sawn ends of the logs show end grain and rings; before, they carried the bark texture. `2782` has one more material slot at the end of the list for these ends. In `1783` and `2783` the back plate of the fireplace now reaches into the jambs and the hearth stone, so no light comes through at the sides. Origin, size, connection points and collision are unchanged.
