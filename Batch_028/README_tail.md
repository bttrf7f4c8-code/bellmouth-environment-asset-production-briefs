## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`, stove door, jars, pantry doors) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these
  meshes or split the glass off.
* **Water** (`0800`, `1300`) is its own slot without texture. Use the water material of the project.
* **Plants** (`0796`, `0798`) use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data; indoors set the wind strength to zero.
* **Bread crumb** (`M_BM_BreadCrumb`) is new in this batch. A little subsurface scattering helps.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes;
walls, floors and ceilings are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 41 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **Food on display** (bread, cheese, preserves, dough, soup, garlic) is neutral. If the people of Orra eat something particular, tell us; the jars, basins and boards stay the same.
* **Tile pattern:** the petals on `0783` and `1283` are plain ornament and mean nothing.
* **Labels** on the spice drawers are blank paper.

## Known weak points
* Nothing here has been seen in Unreal.
* **Doors, drawers, taps and hand wheels do not move.** They are part of one mesh.
* **Contents are part of the mesh:** jars, loaves, pans and cloths cannot be taken away one by one. For loose props use `0790` to `0796`, `1286` to `1288` and `1291` to `1296`.
* **Hall table:** seven people on each long side is close; six sit comfortably.
* **Oven mouths:** the open mouth of `1282` is 0.9 m deep and closed behind; the dome inside is not modelled.
* **The pantry wall has about 107,000 triangles**, most of them in fruit, loaves and jars. Use Nanite for the opaque part, or a reduced LOD.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0783_TiledArch_FireBasket` and `1282_TownOven_TwoMouths`: the sawn ends of the logs show end grain and rings; before, they carried the bark texture. In `1282` the mortar of the four chimney walls no longer shares a plane at the corners. Origin, size, connection points, collision and material names are unchanged.
* `0784_GreenCupboard_KneadingSlide` and `1297_PantryWall_ThreeBays`: a thin loose tongue inside the boards closes the open joints of 4 mm, so no light comes through. Origin, collision and material names are unchanged.
* `0784_GreenCupboard_KneadingSlide`: the boards of the kneading slide lie close together; before, they had gaps of 4 mm. `1298_SpiceWall_DrawersAndJars`: the back now reaches the lowest shelf, so no light comes through under the drawers. Origin, connection points, collision and material names are unchanged.
