## Moving parts

| Part | Movement | Range (tested) |
|---|---|---|
| `ORRA-1612_Outfall_TideFlap_Flap`, pivot on the point `flap hinge` of the headwall | about X, foot outwards | 0 (closed) to 75 degrees |

`ORRA-1612_Outfall_TideFlap_Chain` sits on the same point. It is straight and has the right length only for the flap 14 degrees open, as in the pictures: hide it while the flap stands at another angle.
Nothing else moves. The winch, the hinged plate of 2609, the hanging bridges and all grates are static.

## Materials to set up by hand

* **Tinted instances.** Five materials use the textures of another one with the colour multiplied (linear). Make each a Material Instance with one colour parameter:

| Instance | Textures of | Multiply by |
|---|---|---|
| `M_BM_LimestoneWeathered_OtherQuarry` | `M_BM_LimestoneWeathered` | 0.98 / 0.80 / 0.60 |
| `M_BM_LimestoneWeathered_GreyBed` | `M_BM_LimestoneWeathered` | 0.62 / 0.66 / 0.70 |
| `M_BM_OvenBrick_Weathered` | `M_BM_OvenBrick` | 0.74 / 1.16 / 1.42 |
| `M_BM_PineRaw_Seasoned` | `M_BM_PineRaw` | 0.76 / 0.84 / 1.00 |
| `M_BM_SettCalm_Renewed` | `M_BM_SettCalm` | 1.42 / 1.30 / 1.10 |

* **Wet places** are painted in the red channel of the vertex colour (green moss, blue grime, alpha random). Without the wetness function of `UNREAL_IMPORT.md` the V4 pieces look dry.
* **Water** is not part of any mesh. The notes in the manifest say where it runs in 1606, 1614, 2110 and 2112.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The second UV set `Wind` carries the wind data as in the earlier batches: see `UNREAL_IMPORT.md`.

## Pictures

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes on their
connection points; ground, water and banks in them are stand-ins and not part of the delivery.

## Rebuild

`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests

All in Blender, on the finished FBX files unless said otherwise. `tools/` is the folder beside the batches.

* **Re-import:** 83 files read back and compared with the manifest, 0 errors (`validation/validation_report.md`). The warnings that remain are listed below.
* **Orientation and faces:** every mesh faces outwards; no two faces of 2 cm2 or more lie in the same plane.
* **Joints:** `joints.json` lists 62 joints between the pieces and to Batches 001, 006 and 027 whose outlines must meet; all are within 10 mm. Joints of single boards, kerb stones and stairs have no common outline. There the
  height of the walked surface was compared on both sides (see "Lips made on purpose").
* **Walking test** with a body of 0.36 m radius and 1.92 m height, on the collision hulls and on the visible mesh: 49 walkable pieces, no floor out of reach (`walk_floors.json`). It has no slope limit and
  does not replace a walk in Unreal.
* **Loose parts:** `python Batch_048/loose_parts.py` lists every part that touches nothing. What is left are leaves; pebbles, setts, flags, one board and one cramp that lie on the ground on purpose; and parts with an open joint of up to 16 mm around them, most of them stones.
* **Collision hulls:** 0 with an inward corner. **Wood grain:** 0 boards with the grain across.

Warnings that remain on purpose:

* Bark on thin stems and logs is finer than on a full log (2.5 to 3.7 times the normal texel density).
* End caps of 1614, 1615, 1618, 2615 and 2618 are not the same on both ends; they are hidden when the next piece stands there.
* The pivot of `ORRA-2115_TrestleRamp_Bent` lies on the joint line, 0.2 m outside its own mesh.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, Nanite, wetness, plants and frame cost are untested there.
* **Bridges, walls and props are looks, not calculations.** Sizes were chosen by eye and by comparison with real ones of the kind.
* **Heavy pieces:** 2116 (95,000 triangles), 2616 (94,000), 2120 (93,000), 2619 (87,000), 1619 (86,000), 1616 (85,000), 2119 (81,000). Use Nanite; as ordinary static meshes they need reduced LODs.
* **Many materials:** 2612, 2619 and 2620 have up to 10 slots because the repairs use several kinds of wood, stone and iron. Do not scatter them.
* **V6 pieces are recognisable.** 2601, 2602, 2603 and 2604 have one striking repair each: at most one of a kind per street, between plain tiles.
* **Stairs and stepped paths** have ramps as collision, so feet do not follow the single steps unless foot IK is on.
* **Nothing swings.** 1617, 2117 and 2617 are static, also their ropes and chains.
* Thin parts (chains, net cords, grating bars, rail wires) may shimmer in the distance.
* Terrain pieces (1605, 1619, 2104, 2105, 2114, 2119, 2619) have open backs that belong into the ground. Sink them in or the rear shows.
* Pieces with plants always carry the same plants. Turn or mix them.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1616_TideCauseway_ThreeMouths`, `2116_RampantBridge_Steps`, `2612_Culvert_ProppedArch` and `2616_Footbridge_IronMiddle`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. The bottom of `2116`, which lies in the ground, ends 8 mm higher. Origin, connection points, collision and material names are unchanged.
* `1616_TideCauseway_ThreeMouths`, `2116_RampantBridge_Steps`, `2612_Culvert_ProppedArch` and `2616_Footbridge_IronMiddle`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. In `1616` the wall above the piers now has a core; before, one could see through a joint from one side of the causeway to the other. Origin, size, connection points, collision and material names are unchanged.
* `2620_StairLanding_TimberFlight`: mortar closes the open joint of 2 cm under the coping stones. Origin, size, connection points, collision and material names are unchanged.
* `2612_Culvert_ProppedArch`: mortar lies behind the joints of the side walls in the passage; before, light came through them. Origin, size, connection points, collision and material names are unchanged.
* `1616_TideCauseway_ThreeMouths`: the iron cap of the tide post now has four sides like the post. The piece is 31 mm less deep; origin, connection points, collision and material names are unchanged.
