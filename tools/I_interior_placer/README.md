# Tool I: interior kit and room furnishing placer

Give it a room (walls, doors, windows, how the house is turned to the fixed sun) and a kind of room. It arranges finished pieces of the catalog in it and tests the result. It writes a placement list for a test level; it does not touch an Unreal project.

```
python tools/I_interior_placer/interior_placer.py tools/I_interior_placer/specs/kitchen_harbour_house.json
python tools/placement/layout_check.py tools/I_interior_placer/examples/kitchen_harbour_house     # collision hulls and walking test (bpy)
python tools/placement/layout_view.py  tools/I_interior_placer/examples/kitchen_harbour_house     # pictures (bpy)
```

Kinds of room: `kitchen`, `home`, `shop`, `workshop`, `school`, `clinic`. One example of each is in `examples/` with `placements.csv`, `layout.json`, `plan.svg` and pictures.

## The rules

These are never broken. If a piece finds no place it is left out, and the report says why.

* Nothing stands in a doorway or in the first metre behind it, over the full width of the opening.
* Nothing higher than the sill stands within 0.30 m in front of a window.
* Every piece keeps its working space: in front of a stove, a sink, a cupboard door, both sides of a counter, behind a pushed-in chair.
* No two pieces stand in each other.

These are checked afterwards, and the run ends with "NOT passed" if one fails:

* The pieces the kind of room must have are there (a clinic without a cot is no clinic).
* From the first door one can walk to every other door and every working space, at least 0.80 m wide. The player body is 0.72 m. The width is measured on a 4 cm grid and rounds against the walker.
* Nothing that suffers from light stands in direct sun: books, medicines, food, cloth.

About the sun: it never moves in Bellmouth, so a room has the same bright patch for ever. The tool projects every window and door along the sun direction (0.62, −0.55, 0.42) onto floor and walls and writes the outlines into `layout.json` under `sun_in_the_room`. Workbench, sink and desks look for daylight; lamps go over tables and to places far from the other lamps. Eaves, trees and houses opposite are not taken into account, so the real patch can be smaller, never larger.

## The room file

```json
{"name": "clinic_town", "preset": "clinic", "seed": 5, "style": "plain", "yaw": 150,
 "shell": {"S": ["wall2", "door2", "window2", "window2"], "E": ["wall2", "window2", "wall2"],
           "N": ["wall2", "window2", "window2", "wall2"], "W": ["wall2", "wall2", "door2"]}}
```

* `shell`: modules of the construction kit for each wall, listed from the left end **as seen from outside**. The tool then also places walls, corner posts, floor and ceiling. Modules: `wall1 wall2 wall4 stone1 stone2 window2 slit1 iron4 door1 door2 cart4`. Floor boards and ceiling joists of all panels run along the longer side of the room; `"floor_boards": "turned"` turns every second panel by 90 degrees, as the note of the floor panel 0221 suggests (it looks like a chessboard).
* Or `inner`: `[width, depth]` in metres and `openings`: `{"wall": "S", "kind": "door", "at": 1.2, "width": 1.0, "sill": 0, "top": 2.2}` for a room that exists already, for example a building of Batch_005. Then only the furniture is placed.
* `yaw`: turn of the house in the world, counter-clockwise from above. It decides which windows get sun. `origin`: where the front left corner stands.
* `style`: which versions of a piece are preferred: `plain`, `compact`, `large`, `soft`, `daily`, `mended` (the six versions of the catalog). Others fill in if none fits.
* `seed`: another number gives another arrangement. The same file always gives the same room.
* `aisle`: least width of a way, 0.80 m if not given. `leave_out`, `add`: pieces to drop or to add, such as `{"role": "bookshelf"}`.

`--trials 80` is the number of arrangements it tries; the best one that breaks no rule wins. A room takes about 4 seconds.

## Files

* `furniture.json`, written by `make_furniture.py`: 69 roles with 254 pieces, how each stands (on the wall, free, at a table, hanging) and how much room it needs. Edit the script, not the JSON.
* `surfaces.json`, written by `measure_surfaces.py` (bpy): height and free rectangle of 99 worktops, measured on the finished meshes. Goods only stand there.
* `test_interior_placer.py`: 12 tests; one of them furnishes all six examples and checks doors, windows and ways with separate code.

## Limits

* Rectangular rooms on one level. No stairs, no niches.
* Furniture and goods are separate pieces; cupboard doors stay as they were modelled.
* The two walls that meet at a corner overlap inside the corner post, as in the kit.
* The ceiling is the floor panel of the next storey at 3.00 m; its beams hang down to 2.83 m, and lamps hang from them.
* Walking and collisions are tested on the hulls in Blender. **Nothing here has been placed in Unreal.**
