## Materials to set up by hand
* **Tinted instance:** `M_BM_IronPaintGreen_MainPipe` uses the textures of `M_BM_IronPaintGreen` with the colour multiplied by 0.96 / 1.27 / 1.48 (linear). Make it a Material Instance with one colour parameter, the same as in Batch_023.
* **Glass and flame:** lamp panes (`M_BM_LampGlass`) have no texture and need a translucent material; Nanite does not render translucent sections. `M_BM_LampGlow` is emissive. Every lamp has a `light` point for a warm point light.
* **Water** is not part of the meshes. The points `water` in the manifest give the level.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
on their connection points; ground, water and banks are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 49 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walking test** with a body of 0.36 m radius and 1.92 m height, on the collision hulls and on the visible mesh: 24 walkable pieces pass. Tested were the steps `0606`, `0614`, `0619`, `0620`,
  `1106`, `1119` and `1120` from the lower to the upper level, the boardwalks `0615` and `1115`, the cart entry `1109` and every piece of the bridges `0616`, `0617`, `0618`, `1116`, `1117` and `1118`.
  The test counts single steps as floors only with `--least .05`. It has no slope limit and does not replace a walk in Unreal.
* **Found by this test and changed:** the hand rail of the plank walk `0615` stood too close; it is now 0.52 m beside the middle line, so a player capsule passes.

## Known weak points
* Nothing here has been seen in Unreal.
* **Bridges are looks, not calculations.** Sizes were chosen by eye and by comparison with real bridges of the kind.
* **Nothing moves.** The hanging bridges do not swing, grates and the round iron door do not open.
* **The big stone bridge pieces are heavy** (see the triangle table): use Nanite. As ordinary static meshes they need reduced LODs.
* **Joints between different pieces** are straight vertical joints. Between the parts of the stone bridge a fine line can be seen in the parapet when the light is low.
* **Stepped streets and stairs** have a ramp as collision, so feet do not follow the single steps unless foot IK is on.
* Thin parts (hangers, hand wires, chains, rack bars) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1116_StoneBridge_RiverSpan9m`, `1116_StoneBridge_FloodArch_RoundDoor` and `1112_Culvert_TwinArch`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. In both bridge pieces mortar faces that shared a plane with stones are gone. Origin, size, connection points, collision and material names are unchanged.
* `1116_StoneBridge_RiverSpan9m`, `1116_StoneBridge_RiverPier` and `1116_StoneBridge_FloodArch_RoundDoor`: the mortar behind the stones of both parapets now reaches the end of the piece; before, it stopped 3 to 5 cm short and one could see through the joint between two pieces. Origin, size, connection points, collision and material names are unchanged.
* `1116_StoneBridge_RiverPier`: on one of the two round noses the stones of the ledge were turned the wrong way and stood out like teeth; they now form an even ring, and mortar lies close behind the stones of the cone, so no light comes through. The outer size changes by 1 mm.
* `1114_TerraceWall_BlindArch`: the stones on the underside of the small arch lie on the curve as well, the open joint of 8 cm where the arch starts is closed by a full course, and the string course no longer shares a plane with the wall. Origin, size, connection points, collision and material names are unchanged.
* `1119_HairpinLanding_CartTurn`: the planted middle had two earth surfaces in the same plane, which showed as a black patch; one now lies 4 mm lower. Origin, size, connection points, collision and material names are unchanged.
* `1116_StoneBridge_RiverSpan9m`, `1116_StoneBridge_FloodArch_RoundDoor`, `1112_Culvert_TwinArch`, `1114_TerraceWall_BlindArch` and `1118_CoveredCartBridge_StoneGate`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. In `1118` the stones on the underside of the arch now lie on the curve as in the other bridges. Origin, size, connection points, collision and material names are unchanged.
* `0620_LaneStair_SeatNiche` and `1120_StairLanding_LampPillars`: the side blocks of the niche, the cheek walls and the pillars now have mortar inside, so no light comes through the joints. Origin, size, connection points, collision and material names are unchanged.
* `0620_LaneStair_SeatNiche`: mortar closes the slits under the stone slab of the niche and under the upper steps. `1114_TerraceWall_BlindArch`: the mortar now reaches the coping, so no line of light shows under it. Origin, size, connection points, collision and material names are unchanged.
