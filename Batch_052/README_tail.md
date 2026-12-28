## Pictures
`previews/<name>.png` shows each plant, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures place the finished meshes together; ground, water,
walls and paving are stand-ins, the grass and ferns between the trees are from Batch_007 and some filler trees from Batch_030.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 60 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls, pivots and the wind UV set were compared with the manifest (`validation/`): 60 files, no failure; 17 files carry a notice (normals (14), uv area (3))
* **Faces:** 60 of 60 meshes have no surface that is turned inside out. Leaves are single sheets on purpose and need the Two Sided Foliage shading model.
* **Ends of the hedge modules:** leaves pass both ends by up to 0.2 m on purpose; stems and rods do not have to meet.

## Known weak points
* **No plant has been seen in Unreal.** Thousands of loose leaves under Nanite are the largest cost risk: test `2162` once, then a row of ten `1665`, before filling a map.
* **Heavy trees:** `2162_ButtressOak_FloodLine` 148,995, `1662_HalfCrownOak_StubSide` 141,575, `1668_ShornDropTree` 120,055, `2168_SkimmingTree` 115,821, `1661_WaveOak_PathArch` 113,207, `1666_FruitTree_StoneRing` 104,850, `2161_BankOak_WaterArm` 103,991, `2662_StagheadOak_CableBrace` 102,181, `2174_LevelTrunk_OverWater` 100,958
* **Leaves are a little larger than in nature**, so fewer are needed. Next to the lowest branches this shows.
* **The barks have no height map.** Close-ups rely on the normal map.
* **Climbing:** the player can stand on the trunks and arms of `2161`, `2170`, `2174`, `2176`, `2661` and `2676` because of their collision hulls. Whether that is wanted is a decision for the map.
* **`2176`** is a walking line only 0.3 m wide on a round trunk. The hulls follow the trunk, not the foot boards; test it with the player capsule.
* **`2670`** can be entered; `2662` and `2669` have openings that only look deep.
* **Fruit** on `1666`, `1675`, `2166`, `2175` and `2666` is the neutral red and yellow fruit of Batch_007. If Orra has a named fruit, only the atlas cell changes.
* **Animals named in the notes** (goats at `2663`, birds, fish) are suggestions, no story facts.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `2177_RootWeir`: the open root ends above the bank are closed. Origin, size, connection points, collision and material names are unchanged.
* `2670_WillowShell`: the torn rims of the hollow trunk faced the wrong way, so in the engine the edge of the shell would have been invisible from outside. They face outwards now. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2176_TrunkBridge` and `2164_StiltPine_TideEdge`: the foot of the trunk is closed. Origin, size, connection points, collision and material names are unchanged.
* `2164_StiltPine_TideEdge`: the weed now hangs on the roots; before, part of it stood in the air between them. Origin, size, connection points, collision and material names are unchanged.
