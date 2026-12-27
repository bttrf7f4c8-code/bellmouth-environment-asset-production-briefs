# Tool G - water and shore kit

One JSON file describes a stream, a river or a stretch of coast as a row of finished water pieces from the library. The tool

* sets the pieces end to end and swaps in the sloping water sheet where a high-water or low-water piece meets an ordinary one,
* makes a **fitted transition** wherever two pieces of different width, depth or ground follow each other (rill to stream, stream to river, marsh to sand, sand to bluff, stream to beach),
* makes the **land** round the water, and one **sea surface** for a coast,
* lays plants, driftwood and loose stones by simple rules (distance to the waterline, water depth, side, slope),
* writes water levels, widths, depths, wet-ground masks and collision notes as data.

Transitions, land and sea are new meshes made for one place; the pieces themselves are never changed. The new meshes use the very edge points and the normals of their neighbours, so there is no gap and no shading line between them.
It does not simulate water. The same file and seed give the same result.

**Not tested in Unreal.** Everything below was checked in Blender and with the files.

## Use
```
python tools/G_shore_kit/shore_kit.py tools/G_shore_kit/specs/spring_to_river.json --out out/spring_to_river      # half a minute to two minutes
python tools/placement/layout_check.py out/spring_to_river                                                      # collision hulls and walking
python tools/placement/layout_view.py out/spring_to_river --size 1280x720 --samples 28                          # pictures
```
Needs Blender's Python module `bpy` and the batch folders. Exit code 0 = all checks good, 1 = a check failed.

| Output | Content |
|---|---|
| `generated/SHR_*.fbx` | transitions, their water sheets, land, sea. Centimetres, same axes as the batches; pivot at the upstream end of a transition, at the origin of the site for land and sea |
| `placements.csv` | every piece with its place in Unreal centimetres and degrees; batch `generated` = the files above |
| `layout.json` | the same, with joints, checks, new meshes, cameras |
| `water.json` | per stream a row of points: level, width, depth, slope, a suggested speed; for the sea level and outline; a box per water sheet with the deepest place and "wading" or "swimming depth" |
| `masks/shore_masks.png` | R wet ground, G water, B distance to the water (0 to 8 m). `height.png` and `water_depth.png` are 16 bit |
| `masks/masks.json` | size, metres per pixel, origin and extent in metres and Unreal centimetres, scale of the 16-bit values |
| `ground.json` | height grid (1 m) for the landscape under the pieces, lowered where meshes lie on it |
| `debris.csv` | plants, driftwood and stones only, for a foliage or instance import |
| `plan.svg` | plan |

## Bringing it into a test level
1. Import `generated/*.fbx` like the batches (see `shared/UNREAL_IMPORT.md`): **do not create materials**, assign the `MI_BM_*` instances of the same names. The slots carry the names of the batch materials (`M_BM_GrassSoil`, `M_BM_RiverPebbles`, `M_BM_WetSand`, `M_BM_WaterSurface` ...). Vertex colours: replace.
2. Place the rows of `placements.csv` (`ue_x_cm`, `ue_y_cm`, `ue_z_cm`, `ue_yaw_deg`).
3. Collision: transitions carry `UCX_` hulls. For the land set *Use Complex Collision As Simple*. Water sheets and sea need none; build water volumes from `water.json`.
4. Landscape: sculpt or import `ground.json`, or cut a hole. It lies under the land mesh and meets it 0.9 m inside its rim.
5. The masks are for a landscape or world-aligned blend; import `shore_masks.png` as *Masks* without sRGB.

`water.json` is plain data. It does not need Unreal's Water plugin; the points can feed a Water River spline (level = Z, width, depth), which is untested.

## The three demonstration shores
| Spec | What follows what | Pieces | New meshes | Triangles |
|---|---|---|---|---|
| `spring_to_river` | spring house, rill 1.6 m wide with ford, stream 3 m with bends, river 10 m with ford stones, island and weir | 906 | 5 | 5.5 million |
| `stream_to_beach` | reed marsh, sand beach with the stream mouth, shingle, river bluff; the stream comes out of a side brook | 698 | 6 | 4.6 million |
| `spillway_reach` | stream, spillway, scoured bank, ford | 437 | 7 | 2.6 million |

The gallery of the spring house (row 1153) is 0.82 m wide between the pipe and the railing: a player body with radius 0.36 m fits, but only just.

![spring](examples/spring_to_river/view_spring.png)
![mouth](examples/stream_to_beach/view_mouth.png)
![spillway](examples/spillway_reach/view_spillway.png)

## The spec
```
"runs": [
  {"id": "brook", "at": [0, 0, 0], "yaw": 0, "pieces": ["1153_SpringHouse_ThreeArches", "0641_Rill_TurfBanks",
      {"gap": {"length": 6, "fall": 0.08, "turn": 14}}, "0141_StreamBedStraight", ...]},
  {"id": "side", "from": "mouth1", "flow": "up", "pieces": [...]}]
```
* `pieces` go downstream (`"flow": "up"`: upstream, starting at a mouth). For a coast they go along the shore with the sea on the right.
* `gap`: `length` m, `turn` degrees to the left, `shift` m to the left, `fall` m of the water, `cut` `"left"`/`"right"` for a bank washed out from below, `stones` per m2, `bar` m of unevenness in the bed.
* `{"mouth": "<name>", "of": "<last piece of the stream>", "width": 6}` in a coast opens it for a stream; another run then starts `"from"` that name.
* `land`: `box` [x0, y0, x1, y1] m, `rise` m per m away from the water, `relief` (noise and hills as in tool F), `banks` lines [x, y, z] the ground must pass through, for a coast `sea_level`, `sea_depth`, `sea` outline.
* `debris`: rules of `debris.json` by name, or `{"rule": "logs", "per_100_m2": 2}`; `debris_density` for all; `keep_clear`: `{"name", "line", "width"}` stays free and must be walkable.
* `cameras`, `walk`: as in `tools/placement`; heights left out are read from the ground.

## Which ends fit
`ends.json` (made by `measure_ends.py` from the meshes) lists the shape of every end of the water pieces. Within a group the ends are equal to a few millimetres at most (most to 0.1 mm) and join without a gap:

| Group | Width | Pieces |
|---|---|---|
| rill | 1.6 m | 0641 0642 0654 0656 0658 0660, front of 0653 and 1153 |
| stream | 3.0 m | 0141 0142 0154 1641 1642 1654 2141 2142 2154 2641 2642 2654 |
| river | 10 m | 1141 1142 1154 1156 1158 1160 |
| sand beach | 4 m | 0149 1649 2149 2649 (water level differs: 1649 high, 2149 low) |
| reed marsh | 4 m | 0155 1655 2155 2655 |
| river wall | 4 m | 0156 1656 2156 2656 |
| bluff | 2.6 m | 1626 2126 2626; 0126 and 1126 only with themselves |
| shingle bank | 4 m | 1633 2133 2633; 0133 only with itself |

Everything else needs a `gap`. The tool says so: "pieces that touch have the same end section" fails and names the pair and the difference.

## Checks
Ends equal; water level at every joint; transitions and land use the edge points of their neighbours (counted); largest distance between open edges; sea meets the stream sheets; land beside the water stands above it; no hole in the ground; clear ways can be walked. `layout_check.py` adds overlapping hulls and walking.

## Limits
* The stand-in land carries two materials (grass soil, wet sand) and those of the piece beside it. The real landscape will need its own layers.
* 0126 bluffs overhang. The land above starts at the top edge, which is right, but the open side at the end of a row shows; end a row of bluffs in rock or outside the view.
* The masonry of the spillway 1152 has no soft edge: the land runs 6 cm under its copings.
* Tide is not covered: a coast has one level. The high- and low-water beaches 1649 and 2149 are for that and need their own run.
* Speeds are a guess from the slope.
* One land mesh per site (20,000 to 40,000 triangles). For large sites split the runs.

`test_shore_kit.py`: ten tests (fit, repeatability, wrong joints and water steps are reported, masks, water data, clear ways).
