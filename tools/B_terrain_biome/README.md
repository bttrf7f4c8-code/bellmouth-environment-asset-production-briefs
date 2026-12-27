# Tool B: terrain and biome generator

Makes test sites: a land shape with weathering, rivers, coast, cliffs, terraces, roads and building ground, cut into landscape tiles whose borders are identical, with masks for ground layers, wetness, slope zones, plants and protected corridors, and with rocks, trees, bridges, cliffs, crops, towns and harbours already placed.

    python tools/B_terrain_biome/terrain_maker.py tools/B_terrain_biome/specs/river_settlement.json --out my_site
    python tools/B_terrain_biome/terrain_maker.py --check my_site            # reads the files only and tests them again
    python tools/B_terrain_biome/terrain_view.py my_site                     # pictures (needs bpy)
    python tools/B_terrain_biome/test_terrain_maker.py

Python 3 with numpy, about a minute for 504 x 504 m. The same spec and seed give the same files, byte for byte.

**These are test environments, not Bellmouth.** The tool writes files into a folder of its own. It never opens an Unreal project and refuses an output folder inside `Content` or one that holds `.umap`, `.uasset` or `.uproject` files. Import into an empty test level only.

**What has not been tried:** nothing here has been imported into Unreal by me. The file rules below follow Unreal's documentation. The first import should be one tile, with the control points of `terrain.json` checked by hand.

## The five sites

| Spec | Shows | Highest / lowest point, placed pieces |
|---|---|---|
| `twilight_harbor` | Bay with sea, sand and shingle; the ferry town of tool H set into the shore; hill road, shore road, back street and headland path; two woods | 29.4 m / -15.1 m, 3,577 pieces |
| `river_settlement` | River with meadows; the river quarter of tool D on its bank; covered bridge, five roads, ploughed field, three woods | 21.8 m / -0.7 m, 5,734 pieces |
| `wet_woodland` | Dense wet wood with a brook and a side stream; a stone slab bridge where the wood road crosses; ridge path | 22.8 m / -3.0 m, 11,685 pieces |
| `farm_terraces` | The hill hamlet of tool D between two flights of dry-stone terraces with crops; mill stream, three lanes, step path and high road | 29.7 m / -2.3 m, 7,627 pieces |
| `upland_cliffs` | Two rows of cliffs made of finished pieces with caves, scree and boulders; path at the foot, a climb between the rows, a high pass | 37.3 m / -6.0 m, 5,649 pieces |

![harbour](examples/twilight_harbor/view_overview.png)
![river town](examples/river_settlement/view_overview.png)
![terraces](examples/farm_terraces/view_overview.png)
![cliffs](examples/upland_cliffs/view_overview.png)
![woodland](examples/wet_woodland/view_ford.png)

The places are invented for testing, not proposals for canon.

## What it writes

| File | Content |
|---|---|
| `height/<name>_height.png` | all heights, 16 bit grey, no loss. Metres = (value - 32768) x scale / 12800; with the vertical scale of 50 one step is 3.9 mm |
| `height/<name>_x#_y#.png` | the same as tiles of 505 x 505 samples. Neighbours share one row or column of samples; x counts east, y counts south (Unreal +Y) |
| `masks/<name>_layer_*.png` | weights of up to nine ground layers, 8 bit; together 255 everywhere |
| `masks/…wetness, runoff, sunlight, water_depth` | 8 bit; `terrain.json` says what the numbers mean |
| `masks/…slope_zone, biome` | numbers per zone, not brightness: do not filter or compress them |
| `masks/…density_tree, density_shrub` | where the engine's own scatter may plant, and how closely |
| `masks/…protected` | roads, building ground, cliffs: keep free |
| `terrain.json` | extent, origin, scale, tile positions, layers with materials, masks, requirements and the result of every check |
| `water.json` | level, width and depth along every river, and the sea level |
| `routes.json` | roads and paths as points with heights, width and greatest slope: the protected travel corridors |
| `placements.csv`, `layout.json` | all placed pieces, as in the other tools (`tools/placement/README.md`) |
| `plan.png` | map with shaded relief and contour lines |

## Bringing a site into an empty test level

1. New level, Landscape mode, *Import from File*. One tile: choose `<name>_x0_y0.png`. All tiles: the same dialog in a World Partition level accepts a tile name with `_x0_y0`. Section size 63 x 63 quads with 2 x 2 sections per component gives 4 x 4 components for 505 samples.
2. Scale 50, 50, 50 (0.5 m per sample). Location: `ue_centre_cm` of the tile in `terrain.json`. The dialog centres the landscape on that point, the finished actor then shows its corner (`ue_corner_cm`).
3. Give the landscape a material with one weight-blended layer per entry in `layers` (`material`, `tile_m`), then import the `layer_*` masks into them.
4. Place the rows of `placements.csv`. For the plants of `density_*` use the foliage tool with these masks; the thousands of trees in the CSV are the same idea as fixed positions, choose one of the two.
5. Water: build the bodies from `water.json`. The bed is already cut.
6. Compare three points of `routes.json` with the heights in the level before anything else is built on it. Unreal's Y is minus my y; the files hold both.

## The spec

```
"site":   {"tiles": [2, 2], "quads_per_tile": 504, "sample_m": 0.5, "z_scale": 50}
"land":   [{"plane": {"z": 13, "slope": [0, 0.012]}}, {"noise": {"h": 16, "size": 210}}, {"valley": {"line": …, "depth": 9.5, "width": 150, "floor": 76}}]
"weather": {"strength": 0.35}
"rivers": [{"name": "River", "line": …, "width": 10, "depth": 1.3, "from": 2.6, "to": 1.0}, {"name": "Side stream", …, "into": "River"}]
"include": [{"layout": "tools/D_settlement_planner/examples/river_quarter/layout.json", "at": [-60, -4, 3.0], "areas": […]}]
"cliffs": [{"line": …, "pieces": ["0121_SandstoneCliff", …], "z": 11, "height": 6, "foot": […]}]
"terraces": [{"polygon": …, "z": 1.2, "rise": 0.95, "steps": 12, "crops": […], "openings": […]}]
"roads":  [{"name": "Hill road", "line": …, "width": 4, "grade": 0.12}, {"name": "Headland path", "from": …, "to": …, "via": …, "grade": 0.16}]
"requirements": {"extent_m": [504, 504], "height_m": [-3, 60], "walkable_share": 0.97, "largest_step_m": 0.75, "layers_per_component": 8}
```

* `land`: `plane`, `noise` (also `ridged`), `hill`, `ridge`, `valley`, `coast` (a shore line with a height profile across it).
* `weather`: rain runs over the land and cuts gullies; steep ground slides to its angle of rest. This is a sculpting method, not a geological simulation.
* `rivers`: the level only falls; the bed is cut, the banks get the slope `bank`, land behind stays above the water. `into` lets a side stream end at the level of the other one.
* `include`: a finished settlement (tool D) or harbour (tool H) with the ground it was planned on.
* `roads`: with `line` where you want them, or with `from` and `to`: then the tool looks for a way with little climbing and no water. Heights are changed as little as the greatest slope `grade` allows. A third number in a point fixes the height there, for bridge ends.
* `terraces`: beds along the contour lines, held by the low walls of row 113, crops in rows between them.
* `bridged`: from road end to road end where a bridge stands; the bridge itself is a row in `pieces` with the group `bridge`. The checks fail if a part of the crossing has no bridge under it.
* Roads are also tested for lying **in** the land: no more than 40 m of a road may run on a bank that is over 1.5 m higher than the ground on both sides. Fixed heights (`[x, y, z]` in `line`) are the usual reason when this fails; leave the height out and the road follows the slope.
* `patches`: small areas with the full ground cover of tool F, as a sample of the density.
* `steps_allowed`: polygons where the ground may jump, each with its reason (cliff pieces, terrace walls, quay walls hide the step).

## Checks

The program tests the written files, not its own memory: extent, height range, tiles against the whole picture and against each other, layer sums, layers per landscape component, jumps between neighbouring samples, slope along and across every road, roads free of water, bridges from road end to road end, roads connected, rivers falling and inside their banks. Before writing it also tests how much ground can be walked, building ground, cliff joints and whether cliff pieces stand on the ground.

## Limits

* Heights only: no caves or overhangs in the landscape itself. Those are cliff pieces of batches 002, 032 and 050.
* 0.5 m per sample: edges of quays and terraces are steps of one or two samples, hidden inside the wall pieces.
* The pictures mix the ground layers simply by weight, repeat 2 m textures and leave out the engine's ground cover outside the patches, so open ground looks barer than it should in the level. The grass layer is tinted greener in the pictures only.
* Beyond the edge of a site the pictures show a stand-in slope that is not in the files.
