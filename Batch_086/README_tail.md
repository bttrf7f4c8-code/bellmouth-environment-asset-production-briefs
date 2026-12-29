## Materials to set up by hand
* `M_BM_WaterClear` and the other water surfaces are a stand-in; use the water material of the game.
* Leaves and canvas are two-sided and need no opacity mask; the leaves are cut out as real shapes.
* New tints, that is the plain material times a colour: `M_BM_CastIron_RustBrown`, `M_BM_LimestoneWeathered_FieldStone`, `M_BM_SailCanvas_MarketCream`, `M_BM_TimberWeathered_BenchGrey`, `_PoleBrown` and `_WetDark`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_farm_*.png` are Blender renders with stand-in water, haze and ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 29 files, 20 without a remark, 9 with a notice, no failure. The notices: six channel pieces have their origin up to 0.54 m outside the body on purpose (bed, water and inner bank are placed at the origin of the channel); the rope on the two market tents has 2.8 times finer texture than usual; the shading directions of `0166_PearTree_LongLimb` (see below).
* **Direction of the faces:** 29 of 29 as meant.
* **Faces in the same plane:** two files. On `1008_RiverHouse_TwoRoofs` two places below the ground (114 cm2 in all, 0.55 m and more under floor level). On `1009_RiverHouse_ShutteredLoft` corner stones share a plane with the wall in three places (228 cm2 in all, the largest near the ground on the right side). Both carry the same stone; close up they could flicker.
* **Looking in from outside:** 22 of 29 closed. The three chard pieces (11.2 to 16.9 % of the view rays) are single, two-sided leaves. The field wall (1.8 %) and the three banks (0.5 to 0.8 %) are open where the next length joins.
* **Wrong corners in flat faces:** two of 194 faces have a slight inward corner, 8 mm deep, on walls of `1007_RiverHouse_ClayGable` and `1008_RiverHouse_TwoRoofs`.
* **Grain across the wood:** one of 8 long boards, a strip of roof boards on `1009_RiverHouse_ShutteredLoft`, seen from below only.
* **The layout:** tested on the collision bodies and then on the visible meshes, with each intended kind of overlap named (the list `MEANT` in `scenes.py`): no other two pieces stand in each other. 31 pairs overlap as meant. The largest are houses of the river town whose roof edges reach up to 0.45 m into the neighbour (their walls touch by 4 cm at most); the rest are bridge stones, sluice posts behind the banks, bays of the glasshouse and climbers that grow into each other. Pieces without a collision body (most plants) are not part of this test. The two measured joints meet with 0.00 mm between them. `tools/placement/ground_check.py` compared 319 plants and stones with the ground: none hangs free or is buried. The layout was not walked through.

## Known weak points

* **The picture is still not the concept picture.** Section 6 says where it differs.
* The channel needs the terrain cut out under it. The layout uses a trench 2.44 m wide and 1.45 m deep along the middle line. The banks have only a narrow strip of grass behind them.
* Bends come in one radius only (6.85 m, 38.2 degrees).
* The river houses are for a distance of 20 m and more. Their stone is a texture; next to the player use the houses of Batch_085.
* `0166_PearTree_LongLimb` has 158,000 triangles and no lighter levels. On 1.09 % of its triangle corners the shading direction points away from the face (leaves that are shaded softly on purpose).
* The chard rows repeat every 4 m. Turn every second row and mix in single plants.
* Nobody has measured what the layout costs in the game. With about 18 million triangles it is heavy.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python scenes.py` places, checks and renders the layout; it needs the whole repository.

## Corrections

**29 December 2026.** `1009_RiverHouse_PaleTall`, `1009_RiverHouse_ShutteredLoft`, `1378_MarketTent_LeanToCream`, `1378_MarketTent_PitchedCream`: small parts ended a few millimetres to centimetres short of what carries them. They touch now. Meshes and previews of these pieces are new; pivots, module sizes and materials are unchanged.
