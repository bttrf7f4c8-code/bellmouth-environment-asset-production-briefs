# Tool J - construction kit

The library has 218 building pieces that belong together: 179 of ORRA-0221 to 0240 and their versions 0721-0740, 1221-1240, 1721-1740, 2221-2240 and 2721-2740,
the 21 of `Batch_075` (hips, valleys, roofs over cut corners, inner walls, long stairwell) and 18 of `Batch_080` (brick walls and gables, clay-tile roof)
(foundations, floors, walls, posts, gables, roofs, ridges, stairs, ramps, balconies, fences, yard walls, gates, work bays, stores, lookouts).
This tool writes down how they fit: one grid, one list of joints, one table of what may join what. Every joint was **measured on the FBX files**, not copied from the manifests.
A small assembler puts pieces together from a short list, refuses what does not fit and says why.

It is a tool for concept and test art. It holds no rules about who may build where, no multiplayer code and no game code.

**Not tested in Unreal.** Fit, collision and walking are tested in Blender with the meshes and the `UCX_` hulls of the FBX files.

## Use
```
python tools/J_construction_kit/kit_build.py tools/J_construction_kit/examples/small_house.json --out out/small_house                       # place and check (one second)
python tools/J_construction_kit/kit_build.py tools/J_construction_kit/examples/small_house.json --out out/small_house --check --pictures    # also hulls, walk and pictures
python tools/J_construction_kit/kit_measure.py                                                                                               # measure all pieces again (six to eight minutes)
python -m unittest tools/J_construction_kit/test_construction_kit.py
```
The first line needs only Python 3. `--check`, `--pictures` and `kit_measure.py` need Blender's Python module `bpy` and the folders `Batch_018`, `Batch_034`, `Batch_055`, `Batch_075` and `Batch_080`.
Exit code 0 = good, 1 = something does not fit. Without `--out` the files go into a folder beside the list, named after it. Run `kit_measure.py` again whenever a kit piece changes.

| File | Purpose |
|---|---|
| `kit_pieces.json` | one entry per piece: footprint in cells, joints (place, direction, kind, material), hulls, openings, loose parts; also the grid and the joining table |
| `kit_pieces.csv` | the same as a table, one line per joint |
| `kit_joins.csv` | every measured pair of joints: slit, overlap, faces in one plane, cover, result |
| `kit_rules.py` | grid, kinds of joints and what may join what |
| `kit_measure.py`, `kit_mesh.py` | read the FBX files and measure |
| `kit_build.py` | the assembler |
| `new_pieces/` | four joint covers that the kit did not have, with FBX, manifest and previews; `make_pieces.py` makes them |
| `examples/` | six building lists and their results with pictures |
| `test_construction_kit.py` | all tests |

The assembler writes `layout.json`, `placements.csv` (Unreal centimetres), `plan.svg`, `joints.csv` and, if the list has a ground, `ground.json`, in the format of `tools/placement`. With `--check` comes `layout_check.json`, with `--pictures` the `view_*.png`.

## The grid
| What | Size |
|---|---|
| Cell | 2.00 x 2.00 m |
| Half cell, for the 1 m pieces | 1.00 m |
| Finest step in plan | 0.50 m |
| Storey | 3.00 m from floor to floor |
| Half storey: half walls, one flight, one roof panel | 1.50 m |
| Step in the ground: ramps, terrace stair, stepped yard wall | 0.50 m, 1 in 4 |
| Roof | 3 up on 4 along; a 4 m wide house has its ridge 1.50 m above the wall head |
| Turns | 90 degrees; the cut corners (0230 and versions) run diagonally through their cell and are turned in the same steps |
| Wall thickness | timber 0.16 m, stone 0.30 m, iron 0.18 m |
| Floor body | 0.19 m |

- **The outer face of a wall lies on the grid line, the wall stands behind it.** A stone wall and a timber wall on the same line are therefore flush outside and 14 cm apart inside.
- The pivot of a wall, roof or ridge piece is its left end seen from outside, at floor level (roof: at the wall head). The pivot of a floor is its front left corner, on the walking surface.
- Fronts face -Y. The left and right walls and the back wall are the same pieces, turned.
- Walls follow each other counter-clockwise around a house, seen from above: front 0, right side 90, back 180, left side -90 degrees.
- Unreal: X = X, Y = -Y, yaw = -yaw, everything times 100. `placements.csv` has these numbers already.
- **Mirrored pieces** (the second gable half, the second stair rail) have `scale` -1 and `roll` 180 in the files. That is a mirror along X; in Unreal the same result is Scale X = -1 without roll.

## Joints
A joint is a line or a point on the grid with a direction that points out of the piece. Two joints meet when their lines lie on each other, their directions are opposite and the table allows it.

| Joint | May join | Must be tight | Must not stay open; what closes it |
|---|---|---|---|
| `wall_side` upright end of a wall | wall, corner post or pier, straight side of a gable | yes | a wall or a post |
| `wall_foot` | floor edge from above, wall head | yes | (stands on the ground or on something) |
| `wall_head` | wall or gable above, floor, roof panel | yes, roof no | |
| `floor_edge` | floor, ramp, stair | floor yes | |
| `floor_bear` floor edge from below | wall head | yes | (has to be held) |
| `gable_ridge` straight side of a gable half | other gable half, wall | yes | the other half |
| `roof_side`, `verge_side` | each other | yes | a panel or a verge |
| `roof_low` | eave piece, upper edge of another panel | yes | an eave piece |
| `roof_high` | ridge piece, lower edge of another panel | panel yes, ridge by cover | a ridge piece |
| `eave_side`, `verge_eave_side` | each other | yes | an eave piece or a verge eave |
| `ridge_end` | ridge piece, `RidgeJoint_End` | yes | one of these |
| `stair_top`, `ramp_top` | floor, landing, balcony, lookout, next flight | step joint | one of these, or ground at the same height |
| `hip_side` sloping edge of a hip panel, `valley_side` of a valley panel | `RidgeJoint_Hip`, `RoofPanel_ValleyGutter` | by cover | the cap or the gutter; it needs a panel on both sides |
| `hip_eave`, `valley_eave` corner piece of the eave | lower end of the hip cap or the gutter | on the grid | cap or gutter |
| `inner_butt` end of an inner wall that is cut back | inner face of an outer wall at a grid point | on the grid | an outer wall |
| `inner_end` free end of an inner wall | another inner wall | on the grid | another inner wall |
| `hang` back of a balcony, store or bridge | outer face of a wall | on the grid | a wall |
| `yard_end` | yard wall, end pier, gate | yes | one of these |
| `fence_end` | fence, end post, gate, yard wall | on the grid | one of these |

The full table with all 60 kinds is `may_join` in `kit_pieces.json`. Joints "on the grid" (stair rails, fences, stores, work bays) touch, hang or stand beside each other. They are checked for faces in one plane, not for slits.

### What "tight" means
A joint is tight when no slit is wider than 2 mm and no two visible faces lie in one plane.

**In one plane** are faces of two pieces that look the same way, cover each other, lie less than 0.4 mm apart and can be seen from outside. From 20 cm² on the pair is refused. Smaller patches from 3 cm² on are only written down (`flicker_cm2`); 258 allowed pairs have one. Not counted are places that nobody sees in a finished building: undersides on the floor or in the ground, the heads of full walls beside each other, the ends of a wall at its foot and head, and a strip up to 2 mm wide on the joint line itself.

**Slits.** Hewn stone and old boards cannot do that everywhere, so some joints have a name and a limit. The limit counts for a slit that stays open over more than 60 mm:

| Name | Limit | Why it is a clean break |
|---|---|---|
| single gap | 2 mm | wider only where one board or one bed joint runs out at the edge |
| board joint | 9 mm | looks like one more joint between two floor boards |
| stone joint | 30 mm | looks like one more joint between two hewn stones |
| sill joint | 6 mm | straight joint between the sill of a gable and the wall plate |
| gate joint | 30 mm | a yard wall ends at the pier or post of a gate: two separate structures |
| step joint | 30 mm | gap in the walking surface where a ramp, stair, balcony or deck begins; the widest measured is 23 mm |
| spaced boards | 60 mm | only `SpacedDeck` 2221, an open deck |

### Joint covers
Two wall panels side by side leave a slit: between timber panels mostly under 8 mm and 45 mm at the widest spot, between stone panels holes of up to 57 mm at the bed joints. The kit had nothing for it, so there are new pieces in `new_pieces/`:

| Piece | Where | Material |
|---|---|---|
| `KIT_JointLath_3m`, `KIT_JointLath_1m5` | nailed over the joint on the inside: timber beside timber, and where two materials meet | `M_BM_TimberWeathered`, `M_BM_TimberEndGrain`, `M_BM_CastIron` |
| `KIT_JointMortar_3m`, `KIT_JointMortar_1m5` | inside the wall between two stone panels, seen only in the joints | `M_BM_JointGrit` |

The assembler sets them by itself where the measurement asks for one. They use the textures of `Batch_018`; no colour or material was added.

### Where two materials meet
Each joint in `kit_pieces.json` names its materials and one look: timber, stone, iron or plaster. `joints.csv` of a building gives every joint a boundary: same material, the post covers the wall ends, a straight joint with a lath over it, or for example "stone against timber: wall stands on the floor".
Rule of thumb: change the material at a corner (behind the post) or at a storey.

## What was measured
16,861 pairs of joints, every piece against every piece it may join (`kit_joins.csv`):

| Joint | Tight | Named joint | With a cover | Only with a floor between | Meets on the grid | Does not fit |
|---|---|---|---|---|---|---|
| wall beside wall | 560 |  | 1,050 |  |  | 71 |
| wall at a post or pier | 723 | 48 |  |  |  | 213 |
| wall beside the straight side of a gable | 132 |  | 228 |  |  | 9 |
| wall on a floor or foundation | 1,434 | 2,033 |  |  |  | 1 |
| wall or gable on a wall | 499 | 632 |  | 956 |  | 4 |
| floor on a wall | 1,446 |  |  |  |  | 30 |
| floor beside floor | 212 | 1,780 |  |  |  | 88 |
| gable halves | 14 |  | 13 |  |  |  |
| 1 m gable pieces | 1 |  |  |  |  |  |
| roof panel beside roof panel | 86 |  |  |  |  | 4 |
| roof panel and verge | 47 |  |  |  |  | 1 |
| roof panel above roof panel | 28 | 8 |  |  |  |  |
| roof panel and eave | 52 | 8 |  |  |  |  |
| eave beside eave | 120 | 45 |  |  |  | 4 |
| eave and verge eave | 50 | 2 |  |  |  |  |
| ridge pieces | 113 | 23 |  |  |  |  |
| inner wall at an outer wall |  |  |  |  | 176 |  |
| inner wall beside inner wall |  |  |  |  | 5 |  |
| yard walls | 47 | 78 |  |  |  | 1 |
| yard wall at a gate | 80 | 84 |  |  | 8 | 52 |
| ramp at a floor | 82 | 296 |  |  |  | 6 |
| stair arriving at a floor | 13 | 427 |  |  |  | 8 |
| stair leaving a floor | 194 | 247 |  |  |  | 7 |
| flight on flight | 20 | 29 |  |  |  |  |
| stair at a balcony |  | 56 |  |  |  |  |
| stair at a lookout |  | 70 |  |  |  |  |
| balcony beside balcony |  | 16 |  |  |  |  |
| lookout beside lookout |  | 36 |  |  |  | 19 |
| bridge on its seat | 1 |  |  |  |  |  |
| everything that only touches, hangs or stands beside: fences, rails, stores, work bays, hips and valleys, balcony on a wall, roof on a wall |  |  |  |  | 1,992 | 43 |
| **all** | **5,954** | **5,918** | **1,291** | **956** | **2,181** | **561** |

Also measured:
- **Ridge**: 75,492 rays through the open upper edges of the roof panels, shingle and clay tile with every ridge piece; none passes.
- **Hulls**: every walking surface is carried by a hull, 100 % of it (`StairModule_Steep_1m` 99.2 %). On stairs the hull is a ramp and differs from the steps by up to one step. All door and gate openings are free of hulls at their nominal size.
- **Heights**: the joints of stairs and ramps lie exactly on 0.50, 1.00, 1.50 or 3.00 m. The hulls end within 5 mm of it, the visible last step within 13 mm. Exception: `FoundationRamp_BoatSkids_2m`, whose skids end 22 mm lower; it is made for boats.

### Pairs that do not fit
561 of the 16,861 pairs; 458 of them are the same as before the 39 new pieces came in. They are in `kit_joins.csv` with `no:`, and the assembler refuses them. The sides of a floor are called x0 left, x1 right, y0 front, y1 back.

**Open joints and walls that do not match**
- **Stone needs a stone pier.** The corner posts `CornerPost_3m` and `CornerPost_1m5` are 0.18 m deep. Stone walls, the hillside walls 1724, 1725 and 1727, the cart door 2728 and the cut corners stand out behind them and need the pier of 0226 or 2226. The battered wall 1726 and the bastion 1730 need the battered pier of 1726.
- **Brick walls** (`Batch_080`) are 0.20 m deep and stand out behind the timber posts, as stone does: use `BrickWall_CornerQuoins`, or a stone pier. The quoins do not go beside the slit window 0727 (276 cm² in one plane) or the end of the cobble wall 2226 (37 cm²).
- `HalfWall_Bench_4m` 1224 leaves 60 to 124 mm beside another wall, because its bench stops short. Put it between two stone piers that stand in its ends, or between two cut corners.
- **Stone walls and half walls directly on top of a wall** leave the wall plate open; a floor has to lie between. With a floor between, the joint fits. (In the list: `only with a floor between`.)
- **Yard walls at gates.** The ship-rib gate 2237 stands 17 cm away from a wall, and the lych gate 0737 is open at its side: both need `PerimeterWall_EndPier` at the joint. All other gates take a yard wall directly.
- The stair landing of 0233 and the floors of the cut corners beside each other, or beside the hatch 0721 or the stairwell floor 1221: wider than a board joint. Beside the plain floors and foundations they fit.

**Faces in one plane.** These would flicker. The cause lies in the shape of the pieces, so it can only be avoided here, not repaired:

| Piece | What lies in one plane | Up to | Where it fits |
|---|---|---|---|
| Gable 1229 | its foot, on the cut corner 0730 | 42 cm² | on every wall |
| Stairwell floor 1221 | its edge boards and the heads of the walls below, most of all 1227 and 1228 | 125 cm² | edge x0 fits on every wall |
| Door 1728 with steps | its step and the floor of a balcony or lean-to in front of it, or of the cut corner 2230 | 866 cm² | without a balcony or lean-to in front; other doors fit |
| Cut corners 1730 and 2230 | two of the same kind side by side | 502 cm² | beside another cut corner |
| `StoneWall_CornerPier` 0226 | its front and 2224 or 2230 | 134 cm² | the pier turned by 180 degrees, or the pier of 2226 |
| Lookouts 0240, 0740, 1240, 2740 | floors, legs and braces of two decks side by side | 3,228 cm² | one lookout in one place |
| Work bays 0238, 0738, 1738, 2738 | roofs and posts of two of the same kind side by side, and 0238 beside 2738 | 3,966 cm² | beside 1238 or 2238 |
| `RoofCorner_Cut2m`, `RoofCorner_Cut4m` | two of them directly side by side: both bring the same hip caps | 3,090 cm² | with a roof panel between them, or beside `RoofCorner_Cut1m` (example `corner_house`) |
| `FloorPanel_StairWell_Long` | its edge x0 on 0730, 1224, 1227 and 2724 | 155 cm² | edge x0 on every other wall; stairs and ramps do not start or end at its long side with the opening |
| Half wall 1724 | its foot directly on the brick walls with an opening | 100 cm² | with a floor between |
| Balcony 2734 | on the brick walls with remains of plaster | 194 cm² | on the plain brick walls |
| Fences | two posts in one place: the start of a section has a post already | 594 cm² | end posts only at the end of a section |
| Gate 2737 | has stone piers of its own | 1,690 cm² | without `PerimeterWall_EndPier` |

A few more pairs with 20 to 40 cm² are only in the list: floors of the cut corners on 1225, the spaced deck 2221 on some stone walls, the hatch 0721 on 0724 and 1228, 2721 on 1227 and 1730, balcony 2734 on 0726, wall 0236 beside 1236, the landing of 0233 under the terrace stair 1733.

### What the list corrects
The connection points in the manifests now agree with the measured joints. Ten pieces had points beside the grid or with a wrong direction (0234, 0740, 1233, 1731, 1735, 1736, 1737, 1740, 2235, 2236); they were corrected in `Batch_018`, `Batch_034` and `Batch_055`. One difference is left on purpose: the manifests give the `footing` of the floors at the underside, -0.19 m, this list at the walking surface, like all other joints of a floor.

Two more things to know: under the name board in the middle the truss gate 1237 is 3.62 m high, beside it 4.20 m; the list uses the lower number. The way through the hoop gate 1737 lies 0.50 m above its foot, on the third step.

## Building with the assembler
A building is a JSON file. The shortest useful one:
```json
{
 "name": "test_wall",
 "pieces": [
  {"piece": "0222_FoundationTile_4m", "cell": [0, 0]},
  {"row": ["0225_FullWall_2m", "0227_WindowWall_2m"], "cell": [0, 0], "yaw": 0},
  {"piece": "0225_CornerPost_3m", "cell": [0, 0]},
  {"piece": "0225_CornerPost_3m", "cell": [2, 0], "yaw": 90}
 ]
}
```
| Key of a piece | Meaning |
|---|---|
| `piece` | full name, name without number, or number of a main piece (`0225`) |
| `row` | several pieces one after the other along the wall; a number leaves that many cells free; stepped walls and raked fences go down by themselves |
| `cell` | [x, y] in cells of 2 m; 0.5 is a half cell, 0.25 the finest step |
| `level`, `steps` | height in storeys (0.5 is a half storey), and in steps of 0.50 m |
| `yaw`, `mirror` | turn in degrees; mirrored along X |
| `repeat`, `rise` | [nx, ny] copies; height steps from copy to copy |
| `open`, `parts` | doors and shutters: true, false or a share like 0.7; `"none"` leaves the loose parts out |
| `open_ends`, `accept`, `held`, `free`, `no_way` | exceptions with a reason, for example `{"end": "ends at the rock"}`. They are written into the notes of the result |

`ground` (height, slope or profile, level places, paths), `walk` (start and places to reach) and `view` (cameras, lamps) work as in `tools/placement`. In the examples you find all of them.

The assembler checks:

| Check | Refused, for example |
|---|---|
| grid | pivot or joint beside the grid, turn that is not a multiple of 90 degrees |
| one place | two floors on the same cells, two walls on the same line, an ordinary wall as an inner wall: it runs into the outer wall (use `InnerWall_184` behind timber, `InnerWall_170` behind stone) |
| support | wall, floor, roof or stair that stands on nothing; floor that spans more than 4 m; foundation above or under the ground |
| open ends | wall end without a post, gable half alone, roof without eave, verge or ridge, stair that ends in the air, hip without its cap, valley without its gutter, inner wall that ends in the room |
| joints | every pair that was measured as "no" |
| doors | a door that opens onto a drop |

An L-shaped plan works: at the inner corner stands the ordinary corner post, and the roof turns with the valley pieces (example `l_house`).

## The six examples
| Example | What it is |
|---|---|
| `small_house` | one storey, 6 x 4 m: timber walls on a stone foundation, one stone gable wall, veranda eave, ramp, wood store |
| `slope_gateway` | four terrace stairs up a slope of 1 in 4 between a stepped yard wall and a raked fence, hoop gate, yard wall, lookout with stair |
| `workshop` | two storeys, 8 x 4 m: stone and iron below, timber above, sliding door, stair inside, wide stone stair to the gallery, loft gable, lantern ridge |
| `hipped_house` | two storeys, 10 x 4 m, hipped roof: stone below with a wide arch, timber above, inner walls and doors, stair in the long stairwell, balcony with an outer stair |
| `l_house` | two storeys, 8 x 8 m, L-shaped: roof with valley, hip and two gables, inner walls, iron gallery over the front door with an outer stair |
| `corner_house` | one storey, 8 x 8 m on a street corner: three cut corners of different size, one with a bay window, one hipped roof over all of them, inner wall |

| Result | `small_house` | `slope_gateway` | `workshop` | `hipped_house` | `l_house` | `corner_house` |
|---|---|---|---|---|---|---|
| kit pieces set / with loose parts and covers | 51 / 65 | 31 / 31 | 74 / 107 | 107 / 145 | 117 / 166 | 52 / 70 |
| different pieces | 32 | 13 | 47 | 34 | 36 | 27 |
| triangles (LOD0) | 268,683 | 249,337 | 558,387 | 669,480 | 609,454 | 327,027 |
| joints found, all of them fitting | 92 | 30 | 176 | 260 | 294 | 104 |
| joint covers set by the tool | 7 | 0 | 15 | 17 | 17 | 6 |
| collision hulls / pairs that stand in each other | 95 / 0 | 70 / 0 | 193 / 0 | 187 / 0 | 221 / 0 | 97 / 0 |
| places reached on foot | 5 of 5 | 5 of 5 | 5 of 5 | 5 of 5 | 5 of 5 | 3 of 3 |
| pictures | 4 | 4 | 7 | 4 | 4 | 4 |

Ground, sky and figures in the pictures are stand-ins.
The stair inside the workshop (`StairModule_Steep_1m`, 56 degrees) is a ship's stair. The walk test does not go up it; the upper floor is reached over the stone stair and the gallery.
The strip of 1 m between the opening of the stairwell floor 1221 and a wall is too narrow for the test figure. Leave the wide side of the floor (2 m, edge x0) as the way past the opening.

## Pieces the kit lacked
The first measurement found six gaps. They are closed by the 21 meshes of **`Batch_075`**:

| Gap | Pieces in `Batch_075` |
|---|---|
| Valley, for L-shaped houses | `RoofPanel_ValleyLeft`, `RoofPanel_ValleyRight`, `RoofPanel_ValleyGutter`, `EaveExtension_ValleyCorner_2m` |
| Hip, for roofs without a gable | `RoofPanel_HipLeft`, `RoofPanel_HipRight`, `RidgeJoint_Hip`, `EaveExtension_HipCorner` |
| Roof and eave over a cut corner | `RoofCorner_Cut1m`, `RoofCorner_Cut2m`, `RoofCorner_Cut4m` |
| Inner wall, inner door wall | `InnerWall_200`, `_184`, `_170`, `InnerDoorWall_184`, `_170`, `InnerDoorLeaf` |
| End rail with an opening | `BalconyModule_EndRailOpen`, `BalconyModule_GalleryEndOpen` |
| Floor over a stair one can walk | `FloorPanel_StairWell_Long`, `FloorPanel_StairWell_LongGuard` |

Since 2026-12-28 they are measured and the assembler sets them, like the brick walls and the clay-tile roof of `Batch_080`. The examples `hipped_house`, `l_house` and `corner_house` show each of these pieces at least once, but for the gallery end `BalconyModule_GalleryEndOpen` only in `l_house`.

## Limits
- Measured are pairs of joints, not whole buildings. Three pieces that meet in one point are looked at only through the hull test and the pictures.
- Faces in one plane were measured at the joints. For all neighbours in a finished building use `tools/placement/layout_seams.py` as well. In the first three examples it lists 3, 0 and 8 pairs; they are undersides of stone walls and mortar behind the stones, which nobody sees.
- The floor check follows a simple rule: every corner is held, or lies between two held points at most 4 m apart. That is not structural engineering.
- The hull test allows neighbours to overlap where the kit is made for it (posts in wall ends, roof on gables).
- The walk test uses a body of 0.36 m radius and 1.92 m height that climbs 0.45 m. The character in the game may be different.
- Weathering of neighbouring pieces was judged only in the pictures of the examples.
