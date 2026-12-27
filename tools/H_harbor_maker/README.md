# Tool H - harbour maker

One JSON file describes a harbour. The tool places finished pieces of the library: quay walls, slips, stairs, piers, gangways, floating landings,
cranes, a mole, warehouses and shops, boats, bollards, lamps and goods. It makes no new meshes. It checks the result and refuses a harbour that cannot be built, with a sentence that says why.
Same file and same seed give the same harbour, byte for byte.

**Not tested in Unreal.** Collision and walking are tested in Blender with the collision hulls of the FBX files.

## Use
```
python tools/H_harbor_maker/harbor_maker.py tools/H_harbor_maker/specs/cargo_quay.json out/cargo_quay                       # place and check (one second)
python tools/H_harbor_maker/harbor_maker.py tools/H_harbor_maker/specs/cargo_quay.json out/cargo_quay --check --pictures    # also hulls, walk and pictures
```
The first line needs only Python 3 and the `manifest.json` files of the batches. `--check` and `--pictures` need Blender's Python module `bpy` and the batch folders with their meshes. Exit code 0 = good, 1 = a check failed, 2 = the harbour cannot be built.

| Output | Content |
|---|---|
| `placements.csv` | one line per piece: asset, batch and the place in Unreal centimetres (`ue_x_cm` ... `ue_roll_deg`), the same in metres, group, triangles |
| `layout.json` | the same, with runs, corners, connections, levels, clear ways, water under every boat, the walking list and what was left out |
| `plan.svg` | plan with groups in colours; point at a piece to read its name |
| `layout_check.json` | hulls that stand in each other and the places reached on foot (`--check`) |
| `ground.json` | height grid of the stand-in shore beside the harbour, for the pictures and the walk test |
| `view_*.png` | the cameras of the spec (`--pictures`); water, ground and sky are stand-ins for the picture |

| File | Purpose |
|---|---|
| `harbor_maker.py` | the tool |
| `specs/` | the three test harbours |
| `examples/` | their output with pictures |
| `connection_diagram.svg` | how the pieces meet, in plan and section, with all connection points used; drawn by `connection_diagram.py` from the manifests |
| `test_harbor_maker.py` | `python -m unittest tools/H_harbor_maker/test_harbor_maker.py`: the three harbours, repeatability, corners, heights and 36 harbours that have to be refused |

It uses `tools/placement` (places, joints, plan, hull and walk test, pictures).

## The three test harbours
| Spec | What it is | Runs of quay | Special parts | Ways between the levels |
|---|---|---|---|---|
| `fishing_inlet` | small inlet that nearly dries at low water | U shape, 32 m wide, open to the sea; one side is a dry-stone bank | stone slip with winch and boat cradles, net racks, row of sheds, fishermen's houses, timber pier, two light jetties | slip, stone steps with half-tide landing |
| `cargo_quay` | working quay in the lee of a mole | one straight run of 88 m | slewing crane, cart road, transit shed, three warehouses on the quay, mole with beacon, dolphins | boat stair, wheeled bridge to a cargo float; two ladders (climbing only) |
| `ferry_town` | ferry landing in front of the town | stepped and bent, 30 + 40 + 28 m | ferry hall, market hall, shops, seats, two rows of pontoons, T-shaped timber pier | two gangways, broad water stair, worn steps with half-tide landing |

| Result | `fishing_inlet` | `cargo_quay` | `ferry_town` |
|---|---|---|---|
| pieces placed / different | 194 / 55 | 266 / 43 | 315 / 52 |
| triangles (LOD0) | 4.7 million | 6.7 million | 6.9 million |
| joints at connection points, widest gap | 48, 8 mm | 40, 8 mm | 72, 8 mm |
| collision hulls / pairs that stand in each other | 851 / 0 | 1121 / 0 | 1341 / 0 |
| pairs that overlap on purpose (foundations in paving, wall corners, rings in walls, posts in kerbs) | 26 | 53 | 46 |
| places reached on foot | 20 of 20 | 14 of 14 | 22 of 22 |
| narrowest clear way along a quay | 1.93 m | 6.33 m | 2.58 m |
| boats at low water | 1 of 5 float, at least 0.65 m under the keel; these take the ground: skiff at the pier, rowing boat 1, rowing boat 2, skiff at the steps | 4 of 4 float, at least 0.51 m under the keel | 7 of 7 float, at least 0.45 m under the keel |

## Positions
A quay is a chain of straight **runs**. Follow the runs and the land lies on your left, the water on your right.
Every place is given as `on` (name of the run), `at` (metres along it) and, where needed, `back` (metres inland from the water face; minus is over the water).
`left` and `right` of a pier, gangway or mole are meant as you walk out from the land.

| Snap grid | Step |
|---|---|
| quay walls 0082, 1582, 2082, 2582 | 4 m along the run, so a run is a multiple of 4 m long |
| deep wall 1082 | 6 m |
| broad water stair 1087 | takes 6 m of the run: length = 4 n + 6 |
| slips | start at a joint of two walls and take the place of one 4 m wall |
| pier decks 0081, 2081 / 1081 | 4 x 4 m / 6 x 6 m |
| finger jetty 0581 | 3 m |
| everything on the edge (stairs, piers, gangways, cranes) | 0.5 m |
| rows of houses | 0.25 m; sheds 0094 side by side at 4 m |
| paving strips | 1 m, 4 m wide, counted from 1 m behind the water face |

## Heights
| Level | z | How a person gets there |
|---|---|---|
| Quay, piers, mole | 0 | |
| House floors | +0.15 to +1.20 | step or the stairs that belong to the house |
| Cargo float 1088 | -0.84 | bridge 1086, 1 in 14 |
| High water | -0.90 | |
| Pontoons 0088, 1588, 2088 | -1.20 | gangway 0086 (1 in 10) or 2086 (1 in 7) |
| Half-tide landing 1581 | -1.25 | steps 1587 |
| Landing of 0087, 2087 | -1.40 | eight steps |
| **Mean water**: floating pieces and boats are placed here | -1.60 | |
| Low water | -2.40 | |
| Foot of the stair 1087 | -2.45 | 14 steps |
| Lowest edge of a slip | -2.50 or deeper | ramp 1 in 8 (0089) or 1 in 6 (0589) |
| Sea bed | -4.00, or a shoal from the spec | |

Weed, algae and barnacles are painted for these levels. The tool therefore never moves a wall, stair, pile or post up or down (except the 8 mm of a lapped coping).
Pile feet stand at least 0.5 m deep in the bed; a stake that is too short for the place is refused.

## Connections
Wherever two pieces have matching points in the manifests, the tool joins them there and measures the gap. The widest in the three harbours is 8 mm (the lowered coping at a corner), all others are 0. What has no matching point is set at a measured place; these cases are listed at the end.
`connection_diagram.svg` lists every pair of points; `layout.json` lists the pairs of one harbour with number and widest gap.

There is no corner piece for the quay, so the tool closes corners with the straight walls:
| Corner | What the tool does |
|---|---|
| Outer corner of 46 to 90 degrees, slips | both walls run through each other and stop 70 mm short of each other's face (their stones lie 40 to 60 mm behind the edge of the coping); one coping lies 8 mm lower so that nothing flickers |
| Bend of up to 45 degrees | as above, but the faces meet exactly in the edge |
| Inner corner up to 90 degrees | the second wall starts 1 m behind the face of the first and closes the gap |
| Rock beside a wall | the two overlap by 1 m; at an outer corner the rock covers the bare end of the wall |

More than 90 degrees is refused.

## The spec
Only `name` and `runs` are required. Unknown words and values of the wrong kind are refused, so a typing error is found at once. A key that starts with `_` is a remark.

| Key | Meaning (default) |
|---|---|
| `name`, `note`, `seed` | title, free text, number for everything drawn by lot (1) |
| `runs` | `[{name, yaw, length, walls, walkway}]`. `yaw` in degrees counter-clockwise from above, 0 = along +X. `walls` = list of pieces, repeated (0082 mixed with worn 1582 and 2082); one kind per run: upright 0082/1582/2082, deep 1082, dry-stone bank 2582, rock 0621/0627. `walkway: false` switches the check of the clear way off |
| `start` | place of the first run `[x, y]` ([0, 0]) |
| `bed`, `shoals` | sea bed (-4) and shallow places `[{points, z}]`. In front of rock runs the bed rises to -3.2 by itself |
| `ground`, `land_depth`, `country` | stand-in ground behind the quay: `paving`, `earth` or `grass`, metres behind the last wall (30), green country beyond it (140; 0 = none). Only for the pictures and the walk test |
| `paving` | `[{on, strips, from, to}]`, strips from the water inland: 1602 quay flags, 1102 road with cart tracks, 0913 rails in setts, 0102 flags. Stops at slips, stairs and on the line that halves a corner |
| `slips` | `[{on, at, kind, inside, outside, modules}]`: `kind` `stone` (0089) or `hand` (two lanes of 0589); number of pieces inside (5) and outside (1) the quay face; `modules` = a list of your own from the top down |
| `stairs` | `[{on, at, piece, landing}]`: 0087, 2087, 1587 (with landing 1581), 1087, or the ladder 0587 |
| `piers` | `[{on, at, kind, modules, wide, head, rails, patched}]`: `kind` `timber` or `cargo`; `modules` = decks outwards, `wide` = decks side by side; `head` = decks added to each side at the end (T shape); `rails` from `left`, `right`, `sea`; `patched` = number of decks replaced by the patched 2081 |
| `jetties` | `[{on, at, modules}]`, light jetty 0581 |
| `gangways` | `[{on, at, piece, pontoons}]` or `{"from": {"pier": name, "module": n, "side": ...}}`. 0086 and 2086 take pontoons 0088, 1588, 2088; 1086 takes 1088; plank 0586 takes 0588 |
| `cranes` | `[{on, at, piece, swing, sweep}]`: slewing crane 1093 or fixed crane 0093; `swing` = where the jib stands, 0 = over the water; `sweep` = `"full"` or `[from, to]` |
| `frontage` | `[{on, from, back, row}]`: houses side by side with the front to the water, `"0013"`, `"0094*3"`, `"1094*4"` (transit shed with end walls and doors), `"gap 2"`. Floors are set to the height the house was made for |
| `breakwaters` | `[{on, at, segments, sea, beacon, head}]`: mole 1098 straight out from the quay, armour stones on the `left` or `right`, light `beacon` 1096 at the end, `head` = end closed with straight walls (true) |
| `boats` | `[{piece, beside, side, at, off, heading, dries}]`: beside a run, pier, jetty, gangway (then along its pontoons) or mole, or free with `at: [x, y]` and `yaw` |
| `rails` | `[{on, piece, from, to}]`, railing or chain posts on the quay edge (0097); it opens at stairs, piers and gangways |
| `moorings`, `lamps` | `[{on, piece, every, from, to}]`, a bollard (0085, `rings: true` adds rings in the wall) or lamp (0261, with `back`) every so many metres. One that stands in the way is left out and listed under `left_out` |
| `place` | `[{piece, on, at, back, turn, z, group, walk, stands_in}]`, any other piece of the library |
| `scatter` | `[{on, set or pieces, from, to, back: [a, b], count}]`, goods drawn by lot; they keep off ways, doors and other pieces |
| `walk_start`, `reach` | where the walk test starts, and extra places it has to reach |
| `cameras` | `[{name, on, eye, look, lens, figure, hide, exposure}]`, with places as `[at, back, z]` |

Everything can have a `name`; names are used in messages and to refer to piers, gangways and jetties.

## What is checked
1. **Joints**: gap under 10 mm, connection points face each other.
2. **Clear way** of at least 1.8 m from end to end of every run of 16 m or more, measured on cuts every 0.25 m across the quay.
3. **Water under the keel** at low water: at least 0.30 m, or the boat has to be marked `"dries": true`. The report says which boats take the ground.
4. **Piles**: at least 0.5 m deep in the bed. **Walls and slips** reach the bed.
5. **Crane**: the jib of 1093 is turned in steps of 5 degrees and must meet nothing.
6. **Nothing stands in anything else**: rough boxes at once, collision hulls with `--check` (4 cm).
7. **On foot**: with `--check` a body of 0.72 x 1.92 m walks to every pier end, jetty end, pontoon, stair landing, slip, mole end, shed and shop door (0.8 m inside the door).

## Not covered
- Tides that move. Pontoons, gangways and boats stand at mean water. For a moving tide the gangway has to turn about its hinge; between low and high water its slope changes from 1 in 6 to 1 in 24.
- Ladders 0587 are placed, but climbing needs a ladder volume. They are listed under `climbing_only`.
- Shores. The ground is a flat stand-in with a plain slope beside the harbour; the landscape has to come up to the back of the walls, and the bed to the levels above.
- Curved quays, corners over 90 degrees and quays at different heights.
- The slip railway 1089 with carriage 1090 (5.8 m wide: neither one nor two walls of 4 m), sheer legs 1593, derrick 2093, boathouse 2594 as a built-in piece. Single ones can be set with `place`.
- Water inside open boats. The sea is one flat plane, so it also shows inside the skiffs, whose floor lies below the water line. In a game engine the boats need a mask that keeps the water out.
- Mooring lines between boats and bollards. The engine question of the ferries is open, so no funnel is placed.
- The clear way and the first overlap test use boxes, so they are a little too careful.

## Pieces that are hard to join
Found while joining them. None of these stops the tool, but each one costs a workaround or leaves something to hide.

| Piece | What is missing | What the tool does |
|---|---|---|
| Quay walls 0082 and versions | **no corner piece**, and the end faces show the bare core | laps the straight walls (see Connections); keeps the worn walls 1582 and 2082 away from outer corners because their deep joints would show the core |
| Mole 1098 | **no head or end piece**; its outer end shows the core | closes the end with three straight walls 0082, 4 m long and 0.12 m broader than the mole; the beacon stands on them (`"head": false` leaves them out) |
| 1082 deep wall, 2582 bank | their faces and copings do not fit the walls 0082 | one kind of wall per run; other kinds only round a corner |
| Slips 0089, 0589 | need a notch in the quay and reach a bed of -4 only when most of the ramp lies inland | builds the notch from straight walls, asks for more pieces or a shoal |
| 1587 steps and 1581 landing | the connection points lie 0.7 m apart sideways | sets the landing at a measured place |
| 1094 transit shed | the second end wall has no matching point | sets it at a measured place |
| Pontoons 0088, 1588, 2088 | join only in line, not sideways | rows only, no T or L |
| 2081 patched deck | no points for railings | no railing on patched decks |
| 1602, 0102, 1102 paving | square strips leave a bare wedge at bends | stops on the line that halves the corner; the stand-in ground shows there |
| 0621, 0627 rock | made for hills: no weed or tide line | sets them at -3 as a natural shore |
| Bollards | the iron mushroom bollard exists only as a part of the mole 1098 | uses the timber bollards 0085 and versions |
