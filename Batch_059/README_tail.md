## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Glow:** `M_BM_LampGlow` (bulbs, fire in `1827` and `2827`) is emissive. No piece has a light of its own; lamps have the point `light`.
* **Water** in the tubs and buckets uses `M_BM_WaterFilm` or the project's own still-water material.
* **Cloth:** the sail panels `2332` and `2832` are thin closed sheets. They are opaque as delivered.
* Slots ending in `_Replaced`, `_Tarred`, `_Washed`, `_TeaStain`, `_Salted` and similar are tints of one texture set each; a material instance with another colour is enough.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small and hanging pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors and windows are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 31 files carry a notice (texture finer or coarser than the nominal tile on a small part (29), uv area (2), degenerate triangles (1), pivot outside the body, on purpose (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Wheels, rollers, drawers, doors, vises and lamp arms are posed and part of one mesh.
* **Tools and small things are part of the piece.** The same half-planed board in two workshops is noticed at once: use each V4 piece once per place.
* **The clearances are advice for placing the pieces**, taken from the size of the work and a body of 0.72 m width. They were not walked in Unreal.
* **Hollows and dents are only in the visible mesh.** Bench tops collide as flat boxes, so a thing dropped into a hollow of `2321` floats up to 14 mm above it.
* **Heavy pieces:** none; no mesh has more than 100,000 triangles.
* Woven patterns and the picture labels of `1838` were drawn for this project. They stand for no group or belief in the story. If the project has its own signs, tell us and they change.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2331_MuddyRoll_FourLashings` and `2831_MendedBundle_SpareStrips`: the outer layer is closed at both ends of the roll; before, one could look in behind it. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2826_WiredFaggots_OnCradle`, `2827_BandedKiln_PatchedVault` and `2327_BottleKiln_GlazeRuns`: the sawn ends of the logs show end grain and rings; before, they carried the bark texture. `2327` and `2827` have one more material slot at the end of the list for these ends. In `2827` the mortar of the four chimney walls no longer shares a visible plane at the corners. Origin, size, connection points and collision are unchanged.
