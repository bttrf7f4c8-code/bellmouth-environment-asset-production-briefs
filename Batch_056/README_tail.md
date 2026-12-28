## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`, `M_BM_AmberGlass` and similar, 23 meshes) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Mirror** (`M_BM_MirrorSilvered` on `1767`): metallic with low roughness. It shows only what the renderer offers (reflection capture or Lumen).
* **Glow:** `M_BM_LampGlow` (flames, holes of the tin pane) and `M_BM_OpalGlass` are emissive. Drive both with one parameter, so that lamps can be switched.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.
* **Paper** on the notice boards has pen strokes only. Replace the texture for real notices.
* Slots ending in `_Replaced` are the same textures in a lighter tint; they are the new boards, stones and tiles. To age a repair, give the slot the plain material.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes;
paving, plain walls, posts, ground and sea are stand-ins and not part of the delivery. Two of them have a dimmed sun, to show the lamps.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 62 files, no failure; 16 files carry a notice (texture finer or coarser than the nominal tile on a small part (14), uv area (2), degenerate triangles (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 62 of 62 (`validation/orientation_report.json`).
* **Walking:** the three shelters (`1770`, `2270`, `2770`) and the three canopies (`1778`, `2278`, `2778`) were tested and all six can be entered and crossed. This is a geometric check with a stand-in for the character (0.36 m radius, 1.92 m tall), not a walk in Unreal.

## Decisions for the project
* **Clock faces** have twelve strokes and no figures, and all clocks show the same fixed time. The planet always shows the same side to its sun, so how people there divide the day is a story decision.
* **Signs** show pictures (water, leaf, house, fish, bell, bread) and no words. No place names were invented and no piece carries an emblem.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Bells are separate meshes; clock hands, doors, pump handle, winch, wheel and cloth do not move.
* **Contents are part of the mesh:** cups, washing, yarn, kelp, herbs and plants cannot be taken away one by one.
* **Cloth, ropes and glass panes in frames:** cloth and ropes have no collision. Keep the guy ropes of `2778` out of the walking line.
* **Heavy pieces:** `1779_YarnRack_DyedHanks` has 91,316 triangles, `1770_GlassStop_BothSides` 56,032 and `2270_WaitingHut_StoneSlate` 52,420. They count on Nanite; plants and cloth do not need it at a distance.
* Thin parts (chains, wires, ropes, lantern bars) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2280_StormBell_LouvreTurret`: the roof now has four sides like the tower below it; before, it had six and stood askew, and one saw into it from below.
* `2267_SillHouse_OutdoorCandle`, `2762_OldBollard_NewHead`, `2763_PatchedLantern_TinPane` and `2776_SplintedPost_MixedArms`: foot, plate, hood and cap now have four sides like the square part they sit on; before, they had six. `2280` becomes 1.20 m wide instead of 1.64 m, `2267` 17 x 17 cm instead of 23 x 20 cm, `2762` 42 x 44 cm instead of 49 x 49 cm, `2763` 19 x 19 cm instead of 26 x 26 cm. Origin, height, connection points, collision and material names are unchanged.
