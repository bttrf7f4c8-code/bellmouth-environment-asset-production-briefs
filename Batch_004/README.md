# Batch_004 - Harbor and coastal structures

Catalog rows **ORRA-0081 to ORRA-0100** (variant V1, `P1_Map_Core`): 20 primary assets. Three more meshes carry a primary's ID and are
**not** counted as extra rows: the pile bent of the wharf deck, the tidal slipway module and the lamp glass of the navigation marker.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Harbor datum
* z = 0 is the quay and wharf walking surface. High water -0.9, mean water **-1.6**, low water -2.4, sea bed reference -4.0.
* The pontoon floats: its own z = 0 is the waterline, so place it at z = -1.6.
* Weed, wet dark bands and barnacles are painted and placed for these levels. Keep the pieces at their height, or the tide marks will be wrong.

## How the kit fits together
* Straight runs start at x = 0 and go along +X. Water is on -Y, land on +Y. Ramps and slipways fall along +X.
* `ORRA-0082_QuayWall` repeats every 4 m. The wharf deck `ORRA-0081` hangs on its water face and repeats every 4 m in both directions.
* The gangway `ORRA-0086` is 12 m long, falls 1.2 m (1:10) and lands on the pontoon `ORRA-0088` at mean water.
* The staircase `ORRA-0087` stands against the quay face. Its landing is at z = -1.4.
* The slipway `ORRA-0089` falls 1:8. Move each module by (4, 0, -0.5). Use the tidal module from the third one down.
* `ORRA-0097_PierRailing` is 2 m long and snaps to the `rail` points of the deck.
* `ORRA-0083_MooringPost` fits the guide collars of the pontoon. Keep its z = 0 at quay level, not at the waterline.
* The previews `_assembly_harbor`, `_assembly_harbor_eye` and `_assembly_shore` were placed from the connection points in the manifest.

## Pile length
The wharf piles are a separate mesh, `ORRA-0081_TimberWharfDeck_PileBent`, with the origin at **deck level**. Put one at `bent 1` and one at
`bent 2` of every deck and leave z alone. The feet reach 6 m below the quay; let them run into the sea bed. For deeper water add a second
copy 3.5 m lower on the same axis. Do not scale Z, because that moves the weed out of the tide range. The mooring post also reaches -6 m.

## Two-sided material
`M_BM_HarborWeed` must be set to **Two Sided** in Unreal: the weed is single ribbons. It is listed under `two_sided` in the manifest.
All other surfaces face outward and work one-sided. `M_BM_HarborGlass` has no textures and needs a translucent material.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0081_TimberWharfDeck | primary | 4 x 4 x 0.53 | 4 x 4 x 0 | 26,684 | 3 | shore corner: x = 0 start of the run, y = 0 on the quay face, deck extends to y = -4, z = 0 at the plank tops |
| ORRA-0081_TimberWharfDeck_PileBent | companion | 2.41 x 0.43 x 5.7 | one-off | 15,172 | 2 | middle between the two piles, z = 0 at deck level; heads at -0.50 under the cap beam, feet at -6.0 |
| ORRA-0082_QuayWall | primary | 4 x 1.04 x 4 | 4 x 0 x 0 | 51,460 | 1 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0083_MooringPost | primary | 0.47 x 0.47 x 6.97 | one-off | 18,302 | 1 | post axis, z = 0 at quay level: head at +0.97, foot at -6.0 (let it run into the sea bed) |
| ORRA-0084_MooringRing | primary | 0.57 x 0.38 x 0.81 | one-off | 7,800 | 1 | wall plane y = 0, water on -Y, z = 0 about the eye of the ring |
| ORRA-0085_TimberBollard | primary | 0.69 x 0.59 x 0.77 | one-off | 9,252 | 2 | axis of the bollard, z = 0 on the quay or deck |
| ORRA-0086_AccessGangway | primary | 12.12 x 1.69 x 2.25 | 12 x 0 x -1.2 | 48,532 | 4 | hinge line at the shore end: x = 0 on the wharf or quay edge, z = 0 walking surface; the ramp runs along +X |
| ORRA-0087_ServiceStaircase | primary | 4.08 x 1.56 x 5.03 | 4 x 0 x 0 | 54,650 | 5 | x = 0 start of the flight, y = 0 against the quay face, z = 0 quay level; treads fall along +X |
| ORRA-0088_FloatingPontoon | primary | 4 x 3.7 x 0.97 | 4 x 3 x 0 | 73,336 | 3 | centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40 |
| ORRA-0089_SlipwayRamp_Upper | primary | 4 x 4 x 1.82 | 4 x 0 x -0.5 | 45,086 | 3 | upper end on the centre line, z = 0 at the ramp surface; the ramp falls 1:8 along +X |
| ORRA-0089_SlipwayRamp_Tidal | alternate | 4 x 4.11 x 1.82 | 4 x 0 x -0.5 | 54,954 | 3 | upper end on the centre line, z = 0 at the ramp surface; the ramp falls 1:8 along +X |
| ORRA-0090_BoatCradle | primary | 3.07 x 1.96 x 0.98 | one-off | 23,636 | 8 | centre of the cradle, z = 0 under the skids; bow end and tow ring on +X |
| ORRA-0091_NetDryingRack | primary | 4.08 x 1.95 x 2.76 | 4 x 0 x 0 | 44,848 | 6 | centre of the rack, z = 0 at grade; ridge along X |
| ORRA-0092_CargoWinch | primary | 1.79 x 1.33 x 1.03 | one-off | 30,168 | 2 | centre of the base, z = 0 at grade; the rope leaves toward +Y |
| ORRA-0093_CraneLatticeFrame | primary | 8.49 x 3.91 x 8.18 | one-off | 38,536 | 5 | centre of the mast base, z = 0 on the quay; jib over the water on +X |
| ORRA-0094_StorageShed | primary | 4.29 x 4.94 x 4.44 | 4 x 4 x 0 | 59,516 | 9 | front left corner of the 4 x 4 m plot, z = 0 at grade; gable and doors face the water on -Y |
| ORRA-0095_FerryShelter | primary | 5.11 x 2.69 x 3.63 | 4 x 0 x 0 | 49,706 | 13 | centre of the floor, z = 0 at grade, floor 0.10 m up; open lee side on +Y, sun and louvres on -Y and +X |
| ORRA-0096_NavigationMarker | primary | 2.1 x 2.1 x 5.91 | one-off | 32,672 | 6 | axis of the mast, z = 0 at grade (quay, breakwater crest or rock) |
| ORRA-0096_NavigationMarker_LampGlass | companion | 0.36 x 0.36 x 0.47 | one-off | 1,512 | 0 | same origin as ORRA-0096_NavigationMarker |
| ORRA-0097_PierRailing | primary | 2 x 0.15 x 1.05 | 2 x 0 x 0 | 9,240 | 1 | start of the run on the deck edge: y = 0 is the edge, the rail stands inside it on +Y, z = 0 at the walking surface |
| ORRA-0098_BreakwaterSegment | primary | 5.74 x 10.8 x 6.04 | 4 x 0 x 0 | 54,988 | 3 | start of the run on the crest line, z = 0 at quay level; open sea on -Y, harbour on +Y |
| ORRA-0099_ObservationPlatform | primary | 7.02 x 3 x 3.87 | one-off | 41,664 | 13 | stair-side edge of the deck on the centre line, z = 0 at grade; stair falls along -X, view side is +X |
| ORRA-0100_FishCleaningStation | primary | 2.14 x 1.3 x 1.84 | 2 x 0 x 0 | 47,328 | 3 | centre of the bench, z = 0 at grade; the worker stands on -Y |

### Notes per asset

* **ORRA-0081_TimberWharfDeck**: Deck, joists and cap beams. The piles are a separate mesh: put ORRA-0081_TimberWharfDeck_PileBent at 'bent 1' and 'bent 2'. The 2 m pile grid carries on unbroken when modules repeat in x and y. Planks butt at x = 0 and x = 4.
* **ORRA-0081_TimberWharfDeck_PileBent**: Adjusting the length: keep the origin on the 'bent' point and let the feet run into the sea bed; they reach 6 m below the quay. For deeper water put a second copy 3.5 m lower on the same axis. Do not scale Z, because weed and barnacles are placed for the tide levels. Turn copies by 180 degrees for variety. Braces do not collide.
* **ORRA-0082_QuayWall**: Four metres high from z = -4 to 0, 0.62 m coping plus a 0.38 m paved strip. Weed, barnacles and the wet mask follow the shared tide levels. Back and base are plain core meant to be buried.
* **ORRA-0083_MooringPost**: Driven pile 0.34 m across with a copper weather cap, worn rope waist and one old line. Fits the 0.45 m guide collars of the 0088 pontoon.
* **ORRA-0084_MooringRing**: Ring stone (0.56 x 0.80 m) stands 35 mm proud of the wall and beds 0.20 m into it, so it can be pushed into quay wall 0082 or any flat wall. Ring 0.28 m outside, 29 mm bar. Useful heights on the quay: pivot at z = -0.4 and -1.3.
* **ORRA-0085_TimberBollard**: 0.74 m high, 0.40 m head, worn waist, cross pin 0.69 m tip to tip. On the coping keep the axis at least 0.45 m from the quay edge.
* **ORRA-0086_AccessGangway**: Posed for mean water: 1:10.6, falling 1.2 m over 12 m; the 0.9 m apron is 1:6. Turning the main ramp about its hinge gives 1:6 at low water (float deck 2.0 m below the wharf) and about 1:24 at high water. Clear width 1.27 m between mid rails, handrail 1.05 m. One static mesh: apron and wheels do not articulate separately.
* **ORRA-0087_ServiceStaircase**: Eight risers of 0.175 m, treads 0.28 m, 1.14 m between quay and cheek. Landing 1.5 m long at -1.40: 0.2 m above mean water, 0.5 m under at high water. The +Y side is open core and must stand against a quay wall. Walk collision is a 32 degree ramp.
* **ORRA-0088_FloatingPontoon**: Deck 4 x 3 m, 0.40 m above water, on eight strapped casks. Rough buoyancy check: about 1.0 t displaced at this draught against roughly 0.75 t of timber and iron. The two collars (0.45 m) take 0083 mooring posts and let the float follow the tide.
* **ORRA-0089_SlipwayRamp_Upper**: Upper, mostly dry copy for z = 0 to about -1.0. Place the next module at (4, 0, -0.5). Five modules reach -2.5, just below low water. Clear width 3.4 m between 0.12 m curbs, cross grooves every 0.125 m.
* **ORRA-0089_SlipwayRamp_Tidal**: Tidal module with its own stone layout (borders match the upper one), hanging weed, and wet and algae masks all over. Use it from the third module down (z = -1.0 and lower). Place the next module at (4, 0, -0.5). Five modules reach -2.5, just below low water. Clear width 3.4 m between 0.12 m curbs, cross grooves every 0.125 m.
* **ORRA-0090_BoatCradle**: For open boats of about 4 to 6 m: keel block 0.47 m up, bolsters at 31 degrees with rope padding. Skids slide on the 0089 slipway (outer width 1.96 m).
* **ORRA-0091_NetDryingRack**: Diamond net with real openings (knots 115 mm apart), knots and cork line. The net is static: cloth would need its own mesh. Net collision is one box so characters do not snag.
* **ORRA-0092_CargoWinch**: 52:13 gear pair with one tooth size and the teeth meshed, 20 tooth ratchet with the pawl seated, guard over both wheels, cranks 0.33 m at 0.87 m height. One static mesh: drum, gears and cranks are not separate parts yet.
* **ORRA-0093_CraneLatticeFrame**: Angle-iron lattice with gusset plates and rivets, 8.0 m to the head of the king post, hook reach 5.2 m from the mast. The lower mast collides as a solid, so nobody walks through the legs. Fixed jib: slewing would need a separate turntable mesh. Pair with winch 0092 behind the mast.
* **ORRA-0094_StorageShed**: Net shed with a real interior: doorway 1.75 m wide and 2.1 m high, loft hatch with a hoist beam, louvred rear window. Roof edges stop on the plot line, so sheds stand side by side every 4 m as a row of gables. Doors are modelled open in the same mesh. No loft floor.
* **ORRA-0095_FerryShelter**: Roof is an old clinker hull turned over: strakes, ribs, keel, skeg and transom are modelled. Headroom 2.2 m under the tie beams, bench 3.55 m long. Turn the asset so that -Y faces the low sun: the louvres then throw bars of light over the bench.
* **ORRA-0096_NavigationMarker**: 5.8 m high. The day-mark is a red half disc over a horizon bar, a shape made for this world, not a real navigation code. Put ORRA-0096_NavigationMarker_LampGlass at the same transform; the light itself has to be added in Unreal at the 'lamp' connection.
* **ORRA-0096_NavigationMarker_LampGlass**: Outer cylinder and ribbed lens on the M_BM_HarborGlass slot. No collision by design.
* **ORRA-0097_PierRailing**: Rail top 1.05 m, posts at 0.5 and 1.5 m so spacing stays 1 m along a chain; two rope runs and a toe board. Posts land 0.1 m from 0081's end joists, on plank, so they are fixed through the shoe plate. Rope ends are cut flat at the module border: finish a free end against a post or wall.
* **ORRA-0098_BreakwaterSegment**: Quarried armour blocks of about 1.0 to 1.5 m on a dark core. Nothing is cut at the border: blocks jut out of one end and the next copy leaves pockets for them, so the mesh is longer than its 4 m step and free ends look natural but show the dark core. Crest at about +0.45, about 2 m wide, sloped collision: not a comfortable path. The repeat shows after three or four copies in a row; turn or bury some.
* **ORRA-0099_ObservationPlatform**: Deck 3 x 3 m at 2.5 m, 14 risers of 0.179 m, treads 0.28 m, stair 1.12 m wide, rail 1.05 m. A copper sighting dial on a lectern marks the fixed sun; its rays carry no letters or figures. Headroom under the deck 2.05 m at the girders.
* **ORRA-0100_FishCleaningStation**: Basalt slab with a drip groove, stone trough with strainer and waste pipe into a floor gutter, spout with a screw valve, empty slotted rack, wooden scrapers and a brush. No blades. Bucket is part of the mesh.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_HarborGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_HarborPaintRed | 1.0 | 1024 px |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 17 passed clean, 6 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0081_TimberWharfDeck_PileBent: pivot: origin is 0.300 m outside the bounds
* ORRA-0089_SlipwayRamp_Upper: seam_x: 32 of 478 capped seam vertices are more than 1 mm from the opposite edge (worst 1.0 mm): ends are closed, so a visible step, not a hole
* ORRA-0089_SlipwayRamp_Tidal: seam_x: 32 of 478 capped seam vertices are more than 1 mm from the opposite edge (worst 1.0 mm): ends are closed, so a visible step, not a hole
* ORRA-0091_NetDryingRack: texel_density: M_BM_RopeFibre: 4.11x the density its 0.125 m tile implies
* ORRA-0096_NavigationMarker_LampGlass: pivot: origin is 4.890 m outside the bounds
* ORRA-0098_BreakwaterSegment: seam_x: 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Snap test

The FBX files were re-imported and placed by their connection points only. Rays were dropped on both sides of each joint. "Step" is the
height difference across the joint. "Open slot" counts rays that fell between two planks or stones exactly on the joint line: the
gaps there are 5 to 12 mm wide and belong to the design.

| Joint | Samples | Holes | Open slot over 5 cm deep | Median step (mm) | 95% below (mm) |
|---|---|---|---|---|---|
| quay wall to quay wall | 60 | 0 | 0 | 0.5 | 2.0 |
| quay wall to wharf deck | 60 | 1 | 45 | 1.6 | 3.7 |
| wharf deck to wharf deck | 60 | 5 | 55 | 2.5 | 6.3 |
| wharf deck to gangway | 60 | 0 | 0 | 4.3 | 4.5 |
| gangway flap to pontoon | 60 | 0 | 0 | 11.7 | 12.4 |
| slipway upper to upper | 60 | 0 | 60 | 2.7 | 11.2 |
| slipway upper to tidal | 60 | 0 | 60 | 3.5 | 5.5 |
| slipway tidal to tidal | 60 | 0 | 60 | 2.6 | 5.8 |
| quay wall to stair top step | 60 | 0 | 60 | 0.9 | 1.0 |
| shed roof to shed roof | 60 | 0 | 0 | 2.3 | 7.0 |

A miss under "Holes" is a ray that fell through a plank gap beside the joint. The gangway flap lies loosely on the pontoon deck, so
its step of about 12 mm is its own thickness. The breakwater was tested separately: no ray over the joint of two segments fell through.

## Walk test

A 0.6 m wide, 1.8 m tall body was moved through the exported collision hulls: gangway, staircase, both slipway modules, wharf deck,
pontoon, platform stair and deck, under the platform, into the shed, into the shelter, past the crane and past the fish station.
None of these 13 routes was blocked. This is a geometric test, not a character in Unreal.

The net rack is the exception: walking straight through it **is blocked**, because the hanging net has a collision hull from 1.05 m to
2.0 m height. Delete that one hull in Unreal if characters should brush through the net.

## Known weak points
* **Breakwater:** the same 61 blocks (50 large, 11 small) repeat, and it shows after three segments. Free ends show the dark core, so bury them or end against a
  wall. Pits between the crest blocks are up to about 0.9 m deep. Collision is a smooth slope, not the single blocks.
* **Timber** looks clean and even in close-up, because the harbor pieces share two timber textures.
* **Net rack:** the net is real geometry with very thin strands. It may flicker or vanish at distance and would need a card version there. The
  strands use about four times the normal rope texture density.
* **Crane:** fixed in one mesh. It does not turn, and the hook does not move. Thin bars may alias at distance.
* **Shed and shelter:** doors and hatches are part of the mesh and stay open. The shed has no loft floor.
* **Quay wall and staircase** end at -4.0. Deeper water needs another wall course, which does not exist yet.
* **Pontoon:** 73,000 triangles, above the 60,000 target, because all eight casks are modelled with staves and hoops.
* **Navigation marker:** the light itself is not included. The day-mark is an invented shape, not a real navigation code.
* **Ferry shelter:** the main preview looks at the open side, which is in shadow.

## Validator warnings that remain
* `pivot` on the pile bent and the lamp glass: intended, the origin is at deck level and at the marker's base.
* `seam_x` on the slipway: the hidden core ends 1 mm apart. The walking surface is covered by the snap test above.
* `seam_x` on the breakwater: nothing is cut at the border there, so there are no matching edges to find.
* `texel_density` on the net rack: see above.

The manifest checker also lists the three `T_BM_Moss` maps as unlisted. No mesh slot uses them; the generator blends them into the preview
materials where the green vertex colour is set, so they are kept.

## Proposed follow-up
Deep-water wall course for quay and staircase, second breakwater segment, distance card for the net, separate shed doors, broken and worn
variants of the wharf deck.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Parts that hung free in the air now touch what carries them: the lower side rails of `0090_BoatCradle` reach both posts (22 mm short), the ridge boards of `0091_NetDryingRack` lie on the ridge (11 mm), the rung and the bolts of `0096_NavigationMarker` sit on the mast (19 to 22 mm) and the board of `0099_ObservationPlatform` on its post (14 mm). The weed ribbons and barnacles grow out of the surface now; many hung 1 to 6 cm in front of it (`0081_TimberWharfDeck_PileBent`, `0082_QuayWall`, `0083_MooringPost`, `0087_ServiceStaircase`, `0088_FloatingPontoon`, `0089_SlipwayRamp_Tidal`, `0098_BreakwaterSegment`). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0081_TimberWharfDeck_PileBent` 53 mm shorter and 36 mm less deep, `0083_MooringPost` 54 mm shorter and 39 mm less deep, `0089_SlipwayRamp_Tidal` 12 mm less deep, `0091_NetDryingRack` 15 mm lower, `0099_ObservationPlatform` 8 mm lower.
