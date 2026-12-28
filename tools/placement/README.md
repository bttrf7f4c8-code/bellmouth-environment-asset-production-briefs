# Shared placement library

What the layout tools have in common (D settlement, F scatter, H harbour, I interiors). It finds finished pieces in the batches, joins them by their connection points, checks the result and writes it down. It never opens an Unreal project.

| File | What it does | Needs |
|---|---|---|
| `orra_place.py` | `Pieces` reads the manifests; `Layout` places, joins, checks and writes | plain Python 3 |
| `layout_check.py <folder>` | tests the real `UCX_` collision hulls against each other and walks the layout with a player body (radius 0.36 m, step 0.35 m) | `pip install bpy` |
| `layout_seams.py <folder>` | looks at the joints with the visible meshes: faces of two neighbouring pieces that lie in one plane and look the same way (they flicker in Unreal) | `pip install bpy` |
| `layout_view.py <folder>` | pictures of a layout with the finished meshes and textures, under the fixed sun | `pip install bpy` |
| `test_orra_place.py` | tests | plain Python 3 |

`orra_ground.py` holds uneven ground for all these tools: slope, profile, height grid, hills, noise and stream beds in one format, with normals and the shade of the fixed sun. A layout that has uneven ground names its `ground.json` in `view.ground_file`; the pictures and the walking test read it from there.

## What a layout folder holds

* `placements.csv`: one row per piece. `ue_x_cm … ue_roll_deg` are Unreal values (centimetres, Y and yaw with the opposite sign). `x_m … roll_deg` are the metres of the manifests.
* `layout.json`: the same rows, plus joints with their gap in millimetres, checks, seed, triangles, and what a tool adds.
* `plan.svg`: plan from above.
* `layout_check.json`, `view_*.png`: made by the two bpy scripts.

## Using it

```python
import orra_place as O
P = O.Pieces(); L = O.Layout(P, "example")
a = L.put("0225_FullWall_2m", (0, 0, 0))            # number and short name, or the full name
b = L.join("0225_FullWall_2m", "side_start", a, "side_end")   # placed so that both connections meet
L.check("joints closed", all(g["gap_mm"] < 1 for g in L.gaps()))
L.write("out", {}, {})
```

`allow(a, b)` says that two pieces may touch or stand in each other, such as a post in its deck. `overlaps()` compares bounding boxes only; `layout_check.py` is the exact test. It leaves joined and allowed pairs out of the verdict, but prints how many of them really overlap and writes them to `layout_check.json` (`overlap_on_purpose`, with depth). `--strict` lists them. Read that list before you trust a clean result: a rule such as "every piece may touch every other piece" makes the verdict worthless.

`python pair_meshes.py <layout folder> [--all]` takes the pairs that `layout_check.py` reported and tests the visible meshes themselves: "INSIDE" with the depth, or "apart" when only the coarse collision bodies touch. **Do not allow all pieces at once** (`L.allow(*L.items)`): then the check can no longer find anything. That happened in Batch_079, Batch_080 and once more in Batch_085. `layout_check.py` therefore now fails a layout that allows (nearly) all pairs and says NOT TESTED. Use `L.allow_named([(pattern, pattern, reason), ...])` instead: it allows the joined pairs and the pairs named with a reason, nothing else (see `MEANT` in the `scenes.py` of Batch_085 to Batch_087).

`python ground_check.py <layout folders> [--above .35] [--below 1.6] [--list 20]` compares plants, trees and stones with the ground grid of the layout (`ground.json`) and lists those that hang free or are buried. The overlap checks do not notice such pieces. Pieces that stand on another piece are left out; climbers, boughs and reeds in water are listed although they are right, so look at each line.


## Placing a layout in Unreal

Import the batches first and keep the asset names. Then read `placements.csv` with a script of your own or a Data Table: spawn `asset` at (`ue_x_cm`, `ue_y_cm`, `ue_z_cm`) with rotation (pitch `ue_pitch_deg`, yaw `ue_yaw_deg`, roll `ue_roll_deg`) and scale `scale`. All positions are relative to the origin of the layout. Try it in an empty test level, not in Bellmouth.

**Not tested in Unreal.** The convention comes from the FBX export of the batches; the cube test of Batch_001 confirmed scale, not rotation. Check one piece with a yaw other than 0 before placing a whole layout.

`view.paint` in a layout adds flat pictures with clear parts (sign faces of tool K): `image`, `at`, `yaw`, `size`.

`view.sky` puts a panorama behind the layout (`image`, `sun` = azimuth and elevation in degrees, `strength`, `energy`, and `fill` = light of the sky on matt surfaces, apart from how bright the sky itself looks) and turns the sun lamp to the same place. `view.swell` and `view.water_colour` change the stand-in water. `view.tint` multiplies the colour of one material on one piece (`asset`, `material`, `rgb`); do the same in Unreal with a material instance. `shine` (0 to 1) is the share of the gloss that stays (Specular in Unreal): a very dark paint in a low sun shows little but its gloss. With `clear` (0 to 1) that share of the light goes straight through the material: glass that shows what is behind it. On a water material `tint` colours the deep water; `scatter` (colour) and `amount` (0 to 1) add light that comes back out of it.

The pictures are Blender renders. Their windows let the sun through and their lamps are plain point lights, so they show the arrangement, not the lighting of the game.
