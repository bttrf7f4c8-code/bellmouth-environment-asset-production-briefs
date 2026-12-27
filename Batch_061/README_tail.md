## Materials to set up by hand
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Mirror:** the door of `2354` uses `M_BM_MirrorSilvered`. As delivered it shows a painted reflection of a window; replace it with a reflective material if you have one.
* **Water** in `1847`, `1856` and `2856` uses `M_BM_WaterFilm` or the project's own still-water material.
* **Glow:** bulbs and the candle of `2857` use `M_BM_LampGlow`. No piece has a light of its own; lamps have a point named `light`.
* **Cloth:** the curtains `1853`, `2353` and `2853` are thin closed sheets without collision. They hang still; cloth simulation has to be added in Unreal.
* Slots ending in `_Replaced`, `_White`, `_Buff`, `_Sage`, `_Rose` and similar are tints of one texture set each; a material instance with another colour is enough.

## Pictures and signs
All charts, chalk drawings and notices were drawn for this project. They show strokes and simple pictures, no letters or figures of a real script. The globes carry the invented coastlines of `ORRA-0349`; they are **not** the map of
Orra. The small pictures on `1859` and `2347` (fish, leaf, house, wave, loaf, bell) and the leaf on `2357` stand for trades and places only, not for a belief or a group in the story. If the project has its own signs, tell us and they change.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small and hanging pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors, windows and the slate roof under the turret are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 60 files, no failure; 19 files carry a notice (texture finer or coarser than the nominal tile on a small part (19), uv area (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 60 of 60 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Bells, doors, drawers, the roll-top, the swinging seat, the curtain arm and the pedals are posed and part of one mesh.
* **Papers, books and coats are part of the piece.** The same half-marked page in two schools is noticed at once: use each V4 piece once per place.
* **The clearances are advice for placing the pieces**, taken from their size and a body of 0.72 m width. They were not walked in Unreal.
* **The front of `2351` is a polygon.** It is made of flat tiles, which shows when you look straight down on it.
* **The bell turret `2346` has only been set on a plain stand-in roof** with the slope 3:4, not on a roof of Batch_008 or 020. Take the ridge tiles away under it.
* **Heavy pieces:** none; no mesh has more than 100,000 triangles.
* **Faces in one plane:** `1851` has one place of 56 cm2 on the inside of the counter where two boards with the same paint lie in one plane. It may shimmer when you look at it from the staff side.
