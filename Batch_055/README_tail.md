## Materials to set up by hand
* `M_BM_HallGlass` has no texture and needs a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* Slots with the endings `_New`, `_Silver`, `_Tarred` and the like are tints of one shared material: same textures, another base colour. The manifest gives the colour of each tint.
* The drift of `ORRA-2235` uses a pale shell gravel. Use the beach material of the map instead where the fence stands on a beach.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes with pieces of Batch_018 and
Batch_034; ground, water and lamp light are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures (needs `Batch_018/source` beside this folder).

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 74 files, no failure; 11 files carry a notice (pivot outside the body, on purpose (6), texture finer or coarser than the nominal tile on a small part (4), seam x (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 74 of 74 (`validation/orientation_report.json`).
* **Walking:** 20 of the 21 pieces that a player walks on or through have no floor that cannot be reached. The exception is `2234`: its net hangs across the middle of the balcony. The net has no collision, so 1.9 m² of floor stay free for the character, but on screen the character walks through the net. This is a geometric check with a stand-in for the character (0.36 m radius, 1.92 m tall), not a walk in Unreal.
* **Joints:** 134 connection planes were measured. 93 meet within 10 mm (largest gap 8.5 mm). At 41 the piece reaches over the plane by more than 10 mm, by the amount listed in `validation/joints.txt`: rough stone at foundation edges (25 to 54 mm), eave boards (about 50 mm), balcony beams that go into the wall (150 mm), roof edges, fence posts, rock faces, gate posts and parts beside the way onto a lookout (up to 620 mm). Leave room for them or let them sink into the neighbour. The point `floor` of `2239` is no joint, it marks the height of the shed floor (0.115 m).

## Known weak points
* Nothing here has been seen in Unreal.
* **Hulls are simple.** The boat store `2239` is one solid block, the vault of `1722` and the hoop of `1737` are built from a few boxes. Use the mesh itself as collision where the player gets close.
* **The slope is 1 : 4 or flat.** There are no pieces for other slopes; bury the feet, the stone bases reach 0.6 to 1.8 m down.
* **No hip and no valley in this batch**, as in Batch_018: roofs end in gables. The panels for hips, valleys and cut corners are in Batch_075.
* **Rule for `1728_DoorwayWall_HillSteps_2m`:** the platform of its steps is the landing and takes up the full 2 m in front of the wall. Do not put a balcony, gallery or lean-to at the same wall foot and floor level (`0234`, `0734`, `1234`, `1734`, `1739`, `2234`, `2734`), and do not use it on the floor of `2230`: both would run into the steps. The list of all measured pairs is in `tools/J_construction_kit`.
* **Climbing** needs the game's own code: rope ladder of `2240`, ladder of the lookouts.
* **Two equal panels side by side show the same stones and boards.** Mix panel types; a repaired panel should stand alone.
* **Heavy pieces:** no mesh has more than 100,000 triangles.
* **Thin things** (net of `2234` and `2238`, ropes, wattle) may shimmer in the distance.
* **Loads are rules of thumb.** Proportions were checked for plausibility, nothing was calculated.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* 11 pieces built again: `1726` pier core, `1727`, `1736`, `1737`, `2225`, `2228`, `2229`, `2230`, `2240`, `2731`, `2736`. Open ends closed, faces in one plane separated. Two `1737` in a row now fit, also `1737` with `0740` and with `2240`; the deck of `2240` reaches the grid line. The left edge of `2225` moves by less than 1 mm towards the grid line. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1722_FoundationTile_HillVault_4m`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. Origin, size, connection points, collision and material names are unchanged.
* `1722_FoundationTile_HillVault_4m`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. The stones of the arch now stand 4 mm behind the plane of the walls that are placed on the tile, so nothing flickers there. Origin, size, connection points, collision and material names are unchanged.
