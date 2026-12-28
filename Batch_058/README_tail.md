## Materials to set up by hand
* **Mirror** slots (`M_BM_MirrorSilvered`, on ORRA-1807 and ORRA-2307): a plain grey metal here; use a reflective material or a planar capture if the project has one.
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Glow:** `M_BM_LampGlow` (lamp and candle flames) is emissive. Only `2308` burns; it has no light source of its own.
* **Thin cloth** (`1813`, `1814`, `2315`): a Two Sided Foliage or Subsurface material lets the window light through. As delivered the cloth is opaque.
* **Leaves and flowers** use the shared atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed).
* Slots ending in `_Sage`, `_Slate`, `_Ochre`, `_Clay`, `_Washed`, `_Replaced` and similar are tints of one texture set each; a material instance with another colour is enough.
* **Whole pictures:** the rugs `2316` and `2816`, the woven picture `1818` and the painted screens and pictures use a texture once over the whole piece. Do not tile them.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; very small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors, windows and built-in benches are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 69 files, no failure; 27 files carry a notice (texture finer or coarser than the nominal tile on a small part (19), uv area (8), pivot outside the body, on purpose (4), normals (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 69 of 69 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Cloth does not move.** Curtains, blankets and clothes are fixed shapes without wind or cloth simulation. Curtains and wall pictures have no collision; `2815` hangs closed and has a hull.
* **Clothes, books and small things on the V5 pieces are part of the mesh.** Used twice in one street, the same coat hangs in both houses: use each V5 piece once per place.
* **Heavy pieces:** no mesh has more than 90,000 triangles; the heaviest are ORRA-2820 (82,900), ORRA-2320 (80,512) and ORRA-2302 (74,292). Woven baskets, knitted cloth and fringes make them heavy; they count on Nanite.
* The rug patterns, pictures and carvings were drawn for this project: waves, leaves, boats and hills. They stand for no group or belief in the story. If the project has its own signs, tell us and they change.
