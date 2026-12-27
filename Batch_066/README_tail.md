## Words, numbers and pictures
* **Every sign with words has a companion without them** (names ending in `_Blank`, `_NoEntry`, `_BoardBlank` or `_WithoutPlate`), so other words or another language can be used. Card holders and slates are empty on purpose.
* Words used: BELLMOUTH, WELCOME TO, HARBOR, COOPERATIVE, MARKET, RIVER CROSSING, RIVER FERRY, CLINIC, SCHOOL, LIBRARY, OPEN, CLOSED, MERIDIAN, TRAIL. They were all used on signs in earlier batches or are plain descriptions of the place.
* Letters, pictograms and the civic mark (ring, low sun, two waves) are our own drawings, the same as in Batches 013, 015, 016 and 043. The letters are raised geometry, not textures.
* **The emblem in the concept pictures (a circle over the horned bell tower) is not used here**, because we do not know what it stands for. Tell us if it should replace the civic mark.
* The coast on the map sheet and the relief table is made up and **does not show Bellmouth**. Replace the picture or the plate when the real map is final.

## Parts that belong together
* **Turning parts:** `ORRA-2492_SchoolPinwheel_Wheel` turns about Y, `ORRA-2499_MeridianMast_Cups` about Z, `ORRA-1997_ClosureRoller_Board` about X. The full piece shows them in place; for movement use the version without the part and add it. Positions are in the notes.
* **Cloth:** the flags and the banner are frozen in a wind or hang still. The flat versions (`..._FlatCloth`, `..._TornCloth`, `..._ClothOnly`) are for cloth simulation. Pin the vertices at x = 0.
* **Rows of a kind:** closure grids, verge hurdles, chains and hoops stand side by side; the connection points are in the manifest.

## Materials to set up by hand
* **Glass:** `M_BM_LampGlass` (`1984`, `1987`, `1994`) and `M_BM_PaneGlass` (`1990`, `1993`, `2988`) have no texture. For a see-through material switch Nanite off on these meshes or split the glass off (`UNREAL_IMPORT.md`, 4c).
* **Lamps:** the flames and bulbs in `1984`, `1987`, `1988`, `1989` and `1991` use `M_BM_LampGlow` (emissive). The FBX has no light; add a warm point light of low strength at the lamp.
* Slots ending in `_Replaced`, `_Silver`, `_Tarred`, `_White` and similar are tints of one texture set each. The exact colours are in the materials table above and, for all batches, in `MATERIAL_TINTS.csv` (`UNREAL_IMPORT.md`, 4d).

## Using them
* **Do not mix the three states at one place without a reason.** V4 fits arcades, passages and yards, V5 the quay, the headland and open fields, V6 the old quarter.
* **Before and after:** `2984`, `2989`, `2993` and `2999` show the break or the old number, so they can tell that something happened here.
* **Reading distance:** letters are 0.05 to 0.29 m high. As a rule of thumb, 0.1 m can be read from about 25 m; check it in the game view, not in the previews.

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; walls, paving and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 114 files, no failure; 23 files carry a notice (texture finer or coarser than the nominal tile on a small part (13), degenerate triangles (7), pivot outside the body, on purpose (3)). Results per piece are in `validation/`.
* **Direction of the faces:** all 114 meshes face outward (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves** except what is delivered as a separate part. Doors of `1988`, the chain of `2496` and the hanging boards are posed.
* **Triangles:** the heaviest are `1996_VergeHurdle_WovenArc` (33,040), `1981_WelcomeBench_ShakeRoof` (30,974) and `2497_ClosureGrid_Sandbags` (29,412). For a row of hurdles or grids use instances.
* **Collision is simple.** Letters, stays and grass have none; the stay ropes of `2499` and `2500` can be walked through, their foot stones cannot.
* **Grass at the feet is part of the mesh** and fits a moist verge. On paving or rock use a piece without it or hide the foot in your own ground.
* **The flags are frozen.** Two of the same in one view give it away; use the cloth version there.
