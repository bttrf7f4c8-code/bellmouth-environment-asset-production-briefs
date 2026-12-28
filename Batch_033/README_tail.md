## Pictures
`previews/<name>.png` shows each piece with its water, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The plain ground round a piece is a stand-in.
The `_assembly_*.png` pictures place the finished meshes together with grass of Batch_007; hills, paving, back walls and far water are stand-ins.

## Water in Unreal
The two water materials are described in `WATER_IN_UNREAL.md`. Short version: Single Layer Water for `M_BM_WaterSurface`, translucent for `M_BM_WaterfallSheet`, `M_BM_FoamEdge` and `M_BM_PuddleFilm`; pan the maps along U; use G for foam,
R for colour and opacity. Splash and mist are not meshes: add Niagara at the feet of `0658`, `1152`, `1153`, `1158` and `1160`.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** every FBX file was loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Faces:** every surface was checked for parts that are turned inside out.
* **Seams:** on every piece that repeats, both ends were compared point by point.
* **Walking:** a player-sized body (0.36 m radius, 1.92 m tall, 0.45 m step) was sent over 11 pieces, once against the collision hulls and once against the visible surface: 0645, 0650, 0654, 1143, 1145, 1149, 1150, 1153, 1154, 1157 and 1159. It reached every step, deck and path. Pieces that lie below ground level start from a point on the piece itself, listed in `walk_floors.json`. This is a geometry test here, not a run in Unreal.

## Known weak points
* **Nothing has been seen in Unreal.** The look of the water in the pictures is a Blender material.
* **Heavy pieces:** `0645`, `1145`, `1153`, `1159` and `1160` have more than 100,000 triangles. They are meant for Nanite; without it they need LODs.
* **Joining calm and moving water.** The edge of `1146_HarbourWater_Swell32m` follows the swell and lies up to about 10 cm above or below the calm water of a beach or basin. Let the swell sheet begin under the breaker row or against a quay and run the calm water up to there; side by side, the open edge of the sheet shows as a dark line at a low angle.
* **The surface does not move by itself.** Rings round stones, the swell of `1146` and the breaker of `1148` are frozen shapes; the material and the actor have to move.
* **`1146`** has a 0.25 m grid, the tiles of Batch_003 0.125 m. The heights at the edge agree at the shared points; between them a hairline of about a millimetre may show in very low light.
* **Collision of beds is simplified:** a few flat steps instead of every stone. Reeds, grass, small stones and water have none.
* **`1145`** is an open structure for a hall. Walls and roof come from the building kits.
* **`1153`, `1158`** are open at the back or at the sides and go into a slope.
* **Gates of `1159`** are part of the mesh and do not move.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1145_CisternHall_Arcades` and `1153_SpringHouse_ThreeArches`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. The mortar core no longer sticks out between the arches, and in `1153` the gap between wall and vault behind the columns is closed. Origin, size, connection points, collision and material names are unchanged.
* `1143_FloodDrain_SeatSteps`: one hidden wall stone crossed the end of the tile by a hair, so that the two ends did not match there; both ends now match. Origin, size, connection points, collision and material names are unchanged.
* `1145_CisternHall_Arcades` and `1153_SpringHouse_ThreeArches`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
* `1145_CisternHall_Arcades`: the core of the wall now reaches the stones above it and closes the gap over the arches; before, a line of light 1 cm high ran under them. Origin, size, connection points, collision and material names are unchanged.
