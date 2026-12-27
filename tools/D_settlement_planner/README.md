# Tool D: settlement block planner

Reads geography and wishes, and lays out a quarter: building plots, courtyards, shops, service yards, public water, squares, parks and land that is kept free for players. All buildings and props are finished meshes of the catalog.

    python tools/D_settlement_planner/settlement_planner.py tools/D_settlement_planner/specs/river_quarter.json --out my_plan
    python tools/placement/layout_check.py my_plan        # hulls against hulls, and a walk to every front door (needs bpy)
    python tools/placement/layout_view.py my_plan         # pictures (needs bpy)
    python tools/D_settlement_planner/test_settlement_planner.py

`examples/` holds the two finished quarters `river_quarter` and `hill_hamlet` with all files, the result of the hull and walking check, and pictures.

The planner itself is plain Python 3 and takes a few seconds. The same spec and seed always give the same plan. It writes files only; it never opens an Unreal project or a map.

## What it writes

| File | Content |
|---|---|
| `placements.csv` | one line per mesh: name, path, position, turn, group, in Unreal units and axes (`tools/placement/README.md` describes the columns) |
| `plots.csv` | one line per plot: use, street, area, building, front door, floor and ground height, cut and fill, share of the yard that gets sun, way to water and to the entry, corners in Unreal centimetres |
| `plan.svg` | simple plan with uses, streets, water points, lamps and plot numbers |
| `ground.json` | heights and surface kinds on a 0.5 m grid, usable as a mask or as a reference for the landscape |
| `layout.json` | everything above plus the spec, the checks and the free 4 x 4 m building squares of the player land |

## The spec

| Key | Meaning |
|---|---|
| `boundary` | outline in metres; nothing is planned outside |
| `ground` | `z`, `slope` [per metre in x, in y], `profile` [[y, z], ...], a grid `heights` {x0, y0, step, rows}, or a `file` written by another tool (all forms: `tools/placement/orra_ground.py`) |
| `streets` | `line`, `width`, `kind`: `main` (shops, terraces), `lane`, `path` (no plots along it) |
| `water` | outlines with water level `z`; plots keep 1.5 m away |
| `areas` | outlines with `use`: `square`, `park`, `waterworks`, `player`, `existing` |
| `existing` | buildings that already stand there: `piece`, `at`, `yaw`, `civic`, `buffer`. They are kept and never built over. `placements.csv` lists them in the group `existing`: do not import those lines a second time |
| `districts` | outline and `mix` of uses, as shares of the street front: `home`, `terrace`, `shop`, `service`, `court`, `hill` |
| `rules` | `water_point_m` (longest walk to public water), `player_to_civic_m` |
| `seed`, `entry`, `cameras` | number for the random choices, where people enter, pictures |

## How it decides

* Plots are taken along both sides of every street, main streets first. The use that is furthest behind its wished share is tried first; if none of its buildings fits, the next use gets its turn. **The mix is therefore a wish, not a promise**: the check line of each district shows wish and result.
* Floors lie 0.15 m above the street in front of the door. Ground under a building is levelled to that height, at most 1.6 m of cut or fill. Hill houses are used only where the slope matches the ground they were made for; granaries stand on their own posts.
* The sun of Bellmouth never moves. The planner works out which places lie in the permanent shade of a building: beds and clotheslines go into the sun, compost and barrels into the shade, and lamps stand closer together where the houses keep the light out for good.
* A pump or fountain is added wherever a stretch of street would be too far from water, measured along the streets.
* Land for players gets corner posts (ORRA-0498) and nothing else.

## What is checked

Plots do not overlap and stay off water, squares, parks, player land and existing buildings; every front door has a street and public water within the limit; floors match the street; player land is empty and away from civic buildings; every wished use occurs; no two meshes stand in each other. `layout_check.py` then repeats the last point with the real collision hulls and walks a capsule from the entry to every front door.

## Limits

* Not tested in Unreal. Heights come from the spec, not from the Bellmouth landscape: measure the site first.
* The two example quarters are invented places, not proposals for canon.
* Banks between levelled plots and the slope are left as plain ground. `deepest_cut_m` and `highest_fill_m` in `plots.csv` show where a retaining wall is worth it.
* Streets are plain surfaces in `ground.json`. Use the measured road pieces of Batch_006 and Batch_011 for the real street.
* Terrace attics are closed and cannot be entered.
