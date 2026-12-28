## Moving parts

Everything else is static. Angles are Blender angles; the part was turned in steps of 5 degrees and compared with the fixed mesh.

| Part | Movement | Free range |
|---|---|---|
| `1715 PoleGate_Pole` on `pole_axis` | about Y, free end upwards | 0 (closed) to -50 degrees |
| `1716 SeedHouse_Octagon_DoorLeaf` on `door_hinge` | about Z, outwards | 0 to -110 degrees |
| `2216 SeedHouse_HalfBoarded_DoorLeaf` on `door_hinge` | about Z, outwards | 0 to -120 degrees |
| `2215 SillGate_Leaf` on `hinge` | about Z, both ways | 0 to 90 degrees either way |
| `2715 BattenGate_Leaf` on `hinge` | about Z, outwards | 0 to -100 degrees; the little wheel runs on the ground |

The drum of 1717, the sluice boards of 1711, the taps, the plough, the barrow and the wheels of 1718 do not move; they are part of their meshes or loose static pieces.

## Materials to set up by hand

* **Tinted instances.** These use the textures of another material with the colour multiplied (linear). Make each a Material Instance with one colour parameter:

| Instance | Textures of | Multiply by | Used for |
|---|---|---|---|
| `M_BM_LimestoneWeathered_OtherQuarry` | `M_BM_LimestoneWeathered` | 0.98 / 0.80 / 0.60 | stone of repairs |
| `M_BM_OvenBrick_Weathered` | `M_BM_OvenBrick` | 0.74 / 1.16 / 1.42 | old brick |
| `M_BM_PineRaw_Seasoned` | `M_BM_PineRaw` | 0.76 / 0.84 / 1.00 | new boards |
| `M_BM_LimestoneWeathered_Tuber` | `M_BM_LimestoneWeathered` | 0.92 / 0.62 / 0.38 | potatoes |
| `M_BM_SailCanvas_Oiled` | `M_BM_SailCanvas` | 0.84 / 0.77 / 0.60 | waxed light cloth |
| `M_BM_StrawPacked_GreenHusk` | `M_BM_StrawPacked` | 0.72 / 0.86 / 0.50 | maize husks |
| `M_BM_WillowRod_Living` | `M_BM_WillowRod` | 0.62 / 0.74 / 0.46 | green willow |
| `M_BM_SailCanvas_DyedRust` | `M_BM_SailCanvas` | 0.72 / 0.36 / 0.24 | cloth strips |

* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The second UV set `Wind` carries the wind data as in the earlier batches: see `UNREAL_IMPORT.md`.
* **Water** has its own slot `M_BM_WaterFilm`, partly as separate `..._Water` meshes, partly inside troughs, tubs and tanks. **Glass** has the slot `M_BM_PaneGlass`: use a translucent material and switch Nanite off for this slot.
* **Wet places** are painted in the red channel of the vertex colour (green moss, blue grime, alpha random). Without the wetness function of `UNREAL_IMPORT.md` the V5 pieces look drier than meant.

## Pictures

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes; the ground and the loose
grass on it are stand-ins and not part of the delivery. They were rendered one build before the last one; since then only hidden faces and joints of 1716, 2711, 2716, 2218 and the door latch of 2216 changed by a few millimetres.

## Rebuild

`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests

All in Blender, on the finished FBX files unless said otherwise. `tools/` is the folder beside the batches.

* **Re-import:** 80 files read back and compared with the manifest, 0 errors (`validation/validation_report.md`). The warnings that remain are listed below.
* **Orientation:** 80 of 80 meshes face outwards.
* **Faces in the same plane:** none larger than 3 cm2 (five places, straw, iron clamps and stones against each other).
* **Joints:** `joints.json` lists 25 joints between the pieces and to ORRA-0203, 0204 and 0211 of Batch_009; all outlines meet within 10 mm. Fences, 1711, 2211 and 2209 have no common outline (single posts, stones, collars) and were only
  looked at.
* **Walking test** with a body of 0.36 m radius and 1.92 m height, on the collision hulls and on the visible mesh: it reaches the floor of 1716, 2216 and 2218, passes 2215 and 2715 and climbs the stile 1713 (`walk_floors.json`). The doors and
  leaves are separate meshes and were not in the way. The test has no slope limit and does not replace a walk in Unreal.
* **Moving parts:** turned in steps of 5 degrees against the fixed mesh, see "Moving parts".
* **Loose parts:** `python Batch_060/loose_parts.py` lists every part that touches nothing. What is left are leaves, straw, clods, pebbles, stones with an open joint, and tools, tubs and baskets that stand on the ground on purpose.
* **Thresholds** of 1716 and 2216: level with the floor. The open joint the tool reports lies 2 to 9 cm below the threshold, in the ground.
* **Collision hulls:** 144, none with an inward corner. **Wood grain:** one board with the grain at 45 degrees, on purpose: the triangular cheek beside the dormer of 2216, whose boards stand upright.

Warnings that remain on purpose:

* Thin cords and thin bark have 2 to 5 times the normal texel density.
* Open edges of soil sheets (1703, 2203, 2206, 2703) show their back at the outer border. The next piece or the landscape covers them.
* The pivot of the water meshes, of the two door leaves, of `2215 SillGate_Leaf` and of `2713 ..._End` lies outside their own bounds: it is the pivot or hinge of the main piece.
* About 1 % of the leaf triangles (tips) have no area in the texture.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, Nanite, wind, wetness, plants and frame cost are untested there.
* **Many leaf cards.** Field strips, lavender, beans and hay are made of single cards and straws. 1703, 1704, 1708 and 2205 are meant for the foreground; use the simpler V1 fields of Batch_009 for the distance.
* **Heavy pieces:** 2719 (86,000 triangles), 2216 (83,000), 2218 (79,000), 2220 (78,000), 2716 (69,000), 2702 (61,000). Use Nanite; as ordinary static meshes they need reduced LODs.
* **Many materials:** 2218, 2216, 2212, 2716 and 2712 have 11 to 13 slots. Do not scatter them.
* **Field pieces, crop rows and young grain have no collision.** Use the landscape below them.
* **V6 pieces are recognisable.** Each repair is a single event (brick corner, boxed length, peeled patch): at most one of a kind in a view, between plain pieces.
* Plant pieces always carry the same plants. Turn or mix them. The rows of a field strip must not be mirrored in Y next to each other without looking at the ends.
* Props, splints, hinges and roofs were sized by eye. They are looks, not calculations.
* The A-shaped store (2718) can only be entered stooping; the door of the wheeled hut (1718) is half shut. Neither is meant to be walked into.
* Thin parts (nets, strings, wires, chains) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2715_BattenGate_Posts`: the copper cap now has four sides like the post; before, it had six. Origin, size, connection points, collision and material names are unchanged.
