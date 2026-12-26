## Materials to set up by hand
* **Glass** (`0896`, `0897`, `0898`, `1386`, `1397`) uses the clear pane material: Translucent or Masked, whichever the project uses for windows. Nanite does not take translucent slots: let these meshes use the fallback, or split the glass off.
* **Wet patches** (`1387`, `1397`): the red channel of the vertex colour holds the wetness.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the finished meshes in use;
paving, walls, tables and shelves in them are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Changed texture
`T_BM_PineRaw_*` (raw pine) is new in this batch: the old saw marks were perfectly regular and looked like corduroy in close-ups. Name, size and colours are the same. The same files now stand in Batches 014, 015, 024, 025, 026, 028 and 038; use this version in Unreal.

## Decisions for the project
* **Cargo mark:** the ring over two waves is our own mark from Batch_014 and stands for nobody. The two other signs mean keep upright and keep dry.
* **Labels, tags, letters and dockets are blank** or show plain wavy lines, never readable text.
* **The gauge** on `1396` has marks but no numbers.

## Known weak points
* Nothing here has been seen in Unreal.
* **Loads are fixed.** Crates, casks, jars, tools and salvaged parts belong to the mesh and cannot be taken out one by one. Use the single pieces of Batch_014 where the player should pick something up.
* **Nothing moves:** lids, flaps, valves, wheels and hooks are modelled in one pose.
* **Cloth, ropes and chains are stiff.**
* **Hollow pieces** (`0887`, `1383`, `1387`) have hollow collision made of several hulls; most others are solid boxes.
* **Heavy pieces:** the hamper `1390`, the machine crate `1382` and the net load `1381` have many small parts. Use Nanite, or a reduced LOD for distance.
