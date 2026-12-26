## Materials to set up by hand
* **Lamp bulbs** (`0857`, `0860`, `1349`, `1351`, `1357`, `1359`, `1360`) use `M_BM_LampGlow`: emissive colour, about 6 to 10. Real light comes from a spot or point light on the light points in the manifest.
* **Glass** (`0859`, `1343`, `1351`, `1354`) uses the clear pane material: Translucent or Masked, whichever the project uses for windows.
* **Water** in the wave trough `1343` uses the standing-water material of Batch_010.
* **Chalk drawings** come from `M_BM_SchoolSlate`, notices from `M_BM_NoticePaper`. Both are drawn pictures without readable words.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show ten furnished places with the finished
meshes; walls, floors, beams, paving and plain tables are stand-ins and not part of the delivery. The chairs in the reading room are `ORRA-0342` of Batch_013.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the furnished places (the reading room also needs `Batch_013.blend`, otherwise it is drawn without chairs).

## Tests
* **Re-import:** all 41 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.

## Decisions for the project
* **The study globes `0849` and `1349`** carry a free drawing, not a map of the game world. If the project has a map of the planet, replace the texture `T_BM_StudyGlobe_BC`.
* **The floor globe with its lamp** shows a world that always turns the same side to its sun: a day side, a night side and a ring of twilight. It follows the brief (a tidally locked planet) and adds nothing else. The day
  side of the texture must face the lamp (-X).
* **Signs:** the leaf in a ring (clinic) and the low sun over two waves (community hall) are the neutral signs introduced in Batch_013. They stand for no group of the story.
* **Bottles and jars** carry blank labels; nothing says what is in them.

## Known weak points
* Nothing here has been seen in Unreal.
* **Nothing moves.** Sliding boards, bells, tip-up seats, the hand wheel, doors and curtains are modelled in one pose.
* **Books, coats, slates and jars are part of each mesh** and cannot be picked up one by one.
* **Cloth is stiff.** Curtains, coats and towels are baked shapes.
* **Curtain place `1353`:** only the rail has collision, so a character walks through the cloth.
* **Heavy pieces:** the coat stand `1347`, the notice wall `1359`, the counter `1351` and the book island `1345` have many small parts. Use Nanite, or a reduced LOD for distance.
