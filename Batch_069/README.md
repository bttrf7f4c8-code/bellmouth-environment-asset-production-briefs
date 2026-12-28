# Batch_069 - Joining pieces for harbour and quay streets

23 meshes that close the gaps **between** finished pieces: corners, free ends, a short length and a joint pier for the quay wall, round heads for both breakwaters, a cross float and link plates for pontoons, corner and end posts for the pier railing, bends for the quay street, a wedge for the flag path and two iron bollards.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh here is a companion piece and carries the number of the piece that it joins (`0082`, `0085`, `0088`, `0097`, `0098`, `0102`, `1098`, `1602`). They were made because the harbour maker (`tools/H_harbor_maker`) could only build straight quays from the catalogue pieces: a corner had to be hidden behind something else.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Harbour datum (same as Batch_004, 021 and 046)
* z = 0 is the quay. High water -0.9, mean water **-1.6**, low water -2.4, sea bed reference -4.0.
* Floating pieces have z = 0 at the waterline: place them at z = -1.6.
* Walls run along +X with the water on -Y and the land on +Y (Unreal: water on +Y).

## What joins what
"Outer" corners stick out into the water, "inner" corners go back into the land. `start` is the origin of every wall piece; put the next piece on `end` and turn it as listed. Yaw is given for Blender; **in Unreal it has the opposite sign**.

| Piece | Use | `end` at (m) | Turn of the next piece |
|---|---|---|---|
| `0082_QuayWall_OuterCorner90` | sharp corner of a pier or dock | (2, 2) | +90 |
| `0082_QuayWall_OuterCornerRound` | the same points, radius 1.5 m, for harbour mouths | (2, 2) | +90 |
| `0082_QuayWall_OuterCorner45` | blunt corner | (3.41, 1.41) | +45 |
| `0082_QuayWall_InnerCorner90` | corner of a basin | (2, -2) | -90 |
| `0082_QuayWall_InnerCorner45` | blunt corner of a basin | (3.41, -1.41) | -45 |
| `0082_QuayWall_Length2m` | half length, for runs that are not a multiple of 4 m | (2, 0) | 0 |
| `0082_QuayWall_RunOutRight` | free right end, seen from the water | - | - |
| `0082_QuayWall_RunOutLeft` | free left end; its origin goes on the `start` of the first wall | - | - |
| `0082_QuayWall_JointPier` | buttress in front of a joint between walls that do not match | on the joint | 0 |
| `0098_BreakwaterSegment_RoundHead` | end of the rock breakwater `0098` | - | - |
| `1098_BreakwaterSegment_MoleHead` | end of the mole `1098`; the beacon tower `1096` stands on its point `tower` | - | - |
| `0088_FloatingPontoon_CrossFloat` | joint for pontoons in a line, at an angle, as a T or a cross | four sides | 0 or 90 |
| `0088_FloatingPontoon_LinkPlate` | covers the 60 mm between two floats, with two short chains | - | - |
| `0097_PierRailing_OuterCorner90` / `InnerCorner90` | corner of the railing | (0.5, 0.5) / (0.5, -0.5) | +90 / -90 |
| `0097_PierRailing_EndPost` | end of a run; ropes tied off | - | - |
| `1602_QuayStreet_BendLeft90` / `BendRight90` | bend of the 4 m street of Batch_011 | (2, 2) / (2, -2) | +90 / -90 |
| `1602_QuayStreet_BendLeft45` / `BendRight45` | the same for 45 degrees | (1.41, 0.59) / (1.41, -0.59) | +45 / -45 |
| `0102_FlagPath_Wedge45` | closes the triangle between two runs of the 2 m path at 45 degrees | (0.71, 0.29) | +45 |
| `0085_TimberBollard_IronMushroom`, `IronPair` | iron bollards on bed stones, 0.45 m behind the quay edge | - | - |

* **Quay walls** `1582` and `2082` have the length, height and end pattern of `0082`, so the corners fit them too. Where the wall `1082` or the bank `2582` meets this family, set the joint pier over the joint.
* **Free ends** need ground that falls about 1 m per metre along the wall and covers the back.
* **Channel of the quay street:** it lies on the left side of the run. In the left bends it is on the inside, in the right bends on the outside.
* **Joints** show the pattern of `0082`: the same split stones as at its ends, so a joint is a normal bed joint and not a straight cut through the wall.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0082_QuayWall_OuterCorner90 | companion | 2.02 x 2.04 x 4.01 | one-off | 44,244 | 2 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0082_QuayWall_OuterCorner45 | companion | 3.41 x 2.14 x 4 | one-off | 43,790 | 2 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0082_QuayWall_OuterCornerRound | companion | 2.02 x 2.01 x 4 | one-off | 53,218 | 3 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0082_QuayWall_InnerCorner90 | companion | 3 x 3 x 4 | one-off | 55,960 | 2 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0082_QuayWall_InnerCorner45 | companion | 4.12 x 2.41 x 4 | one-off | 54,120 | 2 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0082_QuayWall_Length2m | companion | 2 x 1.02 x 4 | 2 x 0 x 0 | 28,432 | 1 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0082_QuayWall_RunOutRight | companion | 6.68 x 1.99 x 4.15 | one-off | 44,382 | 10 | start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface |
| ORRA-0082_QuayWall_RunOutLeft | companion | 6.73 x 1.9 x 4.15 | one-off | 45,550 | 10 | END of the run on the quay edge: y = 0 is the coping face, water on -Y; the piece lies on the side of -X |
| ORRA-0082_QuayWall_JointPier | companion | 1.59 x 1.66 x 7.98 | one-off | 17,064 | 2 | on the quay edge, in the middle of the joint it covers; z = 0 quay level |
| ORRA-0098_BreakwaterSegment_RoundHead | companion | 6.25 x 10.68 x 5.95 | one-off | 134,352 | 4 | on the joint, on the centre line of ORRA-0098; z = 0 quay level |
| ORRA-1098_BreakwaterSegment_MoleHead | companion | 15.07 x 16.85 x 8.29 | one-off | 250,438 | 34 | on the joint, on the walkway line of ORRA-1098 (its y = 0); z = 0 quay level, open sea on -Y, harbour on +Y |
| ORRA-0085_TimberBollard_IronMushroom | companion | 0.79 x 1.05 x 0.82 | one-off | 2,502 | 2 | axis of the bollard, z = 0 at the quay surface |
| ORRA-0085_TimberBollard_IronPair | companion | 1.57 x 0.75 x 0.85 | one-off | 4,528 | 3 | middle between the posts, z = 0 at the quay surface; the posts stand along X, parallel to the edge |
| ORRA-0088_FloatingPontoon_CrossFloat | companion | 2.99 x 2.99 x 0.97 | 3 x 3 x 0 | 45,880 | 3 | centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40 |
| ORRA-0088_FloatingPontoon_LinkPlate | companion | 0.54 x 2.15 x 0.07 | one-off | 5,600 | 1 | middle of the joint, z = 0 at the deck: place it on the `x+` point of a float (0.40 above the waterline) |
| ORRA-0097_PierRailing_OuterCorner90 | companion | 0.51 x 0.51 x 1.05 | one-off | 2,578 | 2 | start of the run on the deck edge: y = 0 is the edge, the rail stands inside it on +Y, z = 0 at the walking surface |
| ORRA-0097_PierRailing_InnerCorner90 | companion | 0.66 x 0.66 x 1.05 | one-off | 2,548 | 2 | start of the run on the deck edge: y = 0 is the edge, the rail stands inside it on +Y, z = 0 at the walking surface |
| ORRA-0097_PierRailing_EndPost | companion | 0.53 x 0.17 x 1.05 | one-off | 4,759 | 1 | on the `end` point of the last rail: y = 0 deck edge, z = 0 walking surface |
| ORRA-1602_QuayStreet_BendLeft90 | companion | 4 x 4 x 0.18 | one-off | 24,540 | 1 | start joint on the centre line, z = 0 at the walking surface; the open channel lies on the left (+Y) |
| ORRA-1602_QuayStreet_BendRight90 | companion | 4 x 4 x 0.17 | one-off | 28,428 | 5 | start joint on the centre line, z = 0 at the walking surface; the open channel lies on the left (+Y) |
| ORRA-1602_QuayStreet_BendLeft45 | companion | 2.83 x 4 x 0.18 | one-off | 10,700 | 1 | start joint on the centre line, z = 0 at the walking surface; the open channel lies on the left (+Y) |
| ORRA-1602_QuayStreet_BendRight45 | companion | 2.83 x 4 x 0.17 | one-off | 11,992 | 5 | start joint on the centre line, z = 0 at the walking surface; the open channel lies on the left (+Y) |
| ORRA-0102_FlagPath_Wedge45 | companion | 1.41 x 2 x 0.11 | one-off | 7,371 | 1 | start joint on the centre line, z = 0 at the walking surface |

### Notes per asset

* **ORRA-0082_QuayWall_OuterCorner90**: Outer corner, 90 degrees, 2 m along each side. Joins ORRA-0082, 1582 and 2082 at both ends without a visible joint: put the start on the `end` point of a wall, and the next wall on this piece's `end` point, turned by +90 degrees in Blender axes (-90 in Unreal). Long and short corner stones take turns, one large square stone closes the coping. Four metres high as the walls; back and base are plain core meant to be buried.
* **ORRA-0082_QuayWall_OuterCorner45**: Outer bend, 45 degrees, 2 m along each side. Two of them with one short wall between make a cut-off corner. The next wall is turned by +45 degrees in Blender axes (-45 in Unreal).
* **ORRA-0082_QuayWall_OuterCornerRound**: Rounded outer corner, radius 1.5 m, with the same start and end points as the sharp corner QuayWall_OuterCorner90, so the two can be exchanged. For harbour mouths and dock entrances where ropes and hulls slide round. Iron rubbing bars in the coping.
* **ORRA-0082_QuayWall_InnerCorner90**: Inner corner, 90 degrees, 2 m along each side, for docks, slips and stairs cut into a quay. The wall faces run through each other in turns, so the corner is closed in every course. The next wall is turned by -90 degrees in Blender axes (+90 in Unreal).
* **ORRA-0082_QuayWall_InnerCorner45**: Inner bend, 45 degrees, 2 m along each side. The next wall is turned by -45 degrees in Blender axes (+45 in Unreal).
* **ORRA-0082_QuayWall_Length2m**: Two metres of the wall ORRA-0082, for runs that do not divide by four. Both ends interlock with the other walls.
* **ORRA-0082_QuayWall_RunOutRight**: Free end of a quay where it meets a natural bank or beach, for the right end of a run as seen from the water: put it on the `end` point of the last wall. The coping stops after 1.25 m, below it one course after the other ends, with loose blocks between the steps and the bank. The ground should fall by about 1 m per metre along the wall and cover the back.
* **ORRA-0082_QuayWall_RunOutLeft**: Free end of a quay where it meets a natural bank or beach, for the left end of a run as seen from the water: its origin goes on the start point of the first wall. The coping stops after 1.25 m, below it one course after the other ends, with loose blocks between the steps and the bank. The ground should fall by about 1 m per metre along the wall and cover the back.
* **ORRA-0082_QuayWall_JointPier**: Buttress for joints between walls that do not fit each other, for example ORRA-0082 against the deep battered wall 1082 or the dry-stone bank 2582: set it on the quay edge over the joint. 1.3 m wide at the quay and 1.6 m at its foot, stands 0.5 m in front of the edge at the top and 0.9 m at the foot, reaches down to -7.2, and carries a round stone post for ropes. It covers different copings up to 0.7 m behind the edge and parapets up to 0.4 m high.
* **ORRA-0098_BreakwaterSegment_RoundHead**: Round end for the breakwater ORRA-0098 (and 0598's row where rock is wanted): set it on the `end` point of the last piece, or turned by 180 degrees on the `start` point of the first. Same crest height, blocks of the same size laid in rings; the blocks at the joint reach a little into the pockets of the neighbour. Climbing over it is possible but rough: use it as scenery, not as a route.
* **ORRA-1098_BreakwaterSegment_MoleHead**: Head for the mole ORRA-1098: set it on the `end` point of the last piece. The crown wall ends in a round pier, the walkway opens into a round platform of 7.1 m, the armour turns round the head and thins out towards the berth. The beacon tower ORRA-1096 (3.7 m across) stands on the point `tower`; 1.1 m of path remain round it inside the kerb. Two iron bollards on the lee side. On the sea side a kerb of 0.34 m guards the edge; it is low, set a railing on it where players should not climb down. For the other end of a mole turn the harbour side with it: this piece fits only the +X end.
* **ORRA-0085_TimberBollard_IronMushroom**: Cast iron mushroom bollard on a square bed stone, 0.52 m high. The stone lies flush with the paving and is 0.30 m deep, so it goes 0.45 m behind the edge of a quay wall, into the coping. Two turns of an old line lie round the waist. Belongs to the iron ones on the mole ORRA-1098; use it instead of the timber bollard 0085 on stone quays.
* **ORRA-0085_TimberBollard_IronPair**: Two leaning cast iron posts on one bolted plate, for ferries and barges that lie at the quay for days. A line is belayed round both in figures of eight. Bed stone 1.56 x 0.74 m, flush with the paving; set it with X along the quay, 0.45 m behind the edge.
* **ORRA-0088_FloatingPontoon_CrossFloat**: Square float, 3 x 3 m, deck 0.40 m above the water like ORRA-0088, 1588 and 2088. All four sides are joints 3 m wide without fenders, so pontoons meet it in a line, at an angle, as a T or as a cross. Rough buoyancy check: six casks displace about 0.75 t at this draught against roughly 0.6 t of timber and iron. It has no guide posts of its own: every arm needs at least one pontoon with its collars on two posts. Cover the joints with FloatingPontoon_LinkPlate.
* **ORRA-0088_FloatingPontoon_LinkPlate**: Ribbed iron plate, 1.10 x 0.54 m, slightly arched so that two floats can move under it, with the two short chains and their eye plates that couple them at the sides (1.04 m from the middle). The highest point is 40 mm above the deck, so nobody has to step over anything. Leave it out where a gangway lands.
* **ORRA-0097_PierRailing_OuterCorner90**: Outer corner for the railing ORRA-0097: half a metre along each edge with one post at the corner, so the posts on both sides stay about 1 m apart. Hand rail and toe board are mitred, the ropes run on from the neighbour and pass round the post. The next rail is turned by +90 degrees in Blender axes (-90 in Unreal).
* **ORRA-0097_PierRailing_InnerCorner90**: Inner corner for the railing ORRA-0097: half a metre along each edge with one post at the corner, so the posts on both sides stay about 1 m apart. Hand rail and toe board are mitred, the ropes run on from the neighbour and pass round the post. The next rail is turned by -90 degrees in Blender axes (+90 in Unreal).
* **ORRA-0097_PierRailing_EndPost**: End post for a run of ORRA-0097: the ropes are wound round the post and tied off, the hand rail stops 6 cm behind it. For the other end of the run turn it by 180 degrees and move it 0.15 m inwards, because the rail stands 0.075 m inside the edge.
* **ORRA-1602_QuayStreet_BendLeft90**: Bend of 90 degrees to the left for the quay street ORRA-1602 of Batch_011 (4 m wide, channel on the left side). The channel lies on the inside of the bend: use it where the houses stand in the corner, at an outer corner of the quay. Start and end lie on the centre line; the next piece is turned by +90 degrees in Blender axes (-90 in Unreal). The flags of both arms meet on the mitre line, cut stones only there.
* **ORRA-1602_QuayStreet_BendRight90**: Bend of 90 degrees to the right for the quay street ORRA-1602 of Batch_011 (4 m wide, channel on the left side). The channel runs round the outside: use it at an inner corner of the quay. Start and end lie on the centre line; the next piece is turned by -90 degrees in Blender axes (+90 in Unreal). The flags of both arms meet on the mitre line, cut stones only there.
* **ORRA-1602_QuayStreet_BendLeft45**: Bend of 45 degrees to the left for the quay street ORRA-1602 of Batch_011 (4 m wide, channel on the left side). The channel lies on the inside of the bend: use it where the houses stand in the corner, at an outer corner of the quay. Start and end lie on the centre line; the next piece is turned by +45 degrees in Blender axes (-45 in Unreal). The flags of both arms meet on the mitre line, cut stones only there.
* **ORRA-1602_QuayStreet_BendRight45**: Bend of 45 degrees to the right for the quay street ORRA-1602 of Batch_011 (4 m wide, channel on the left side). The channel runs round the outside: use it at an inner corner of the quay. Start and end lie on the centre line; the next piece is turned by -45 degrees in Blender axes (+45 in Unreal). The flags of both arms meet on the mitre line, cut stones only there.
* **ORRA-0102_FlagPath_Wedge45**: Wedge of 45 degrees for the flag path ORRA-0102: closes the open triangle where two runs of 2 m tiles meet at an angle. Turns left as built; for a turn to the right enter it from its `end` side. Both open sides carry the same border stones as the tiles. Two wedges make a right angle, eight a ring round a well or tree.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_HarborTimberBleached | 2.0 | 2048 px |  |
| M_BM_HarborWeed | 0.5 | 512 px |  |
| M_BM_JointCalm | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 22 passed clean, 1 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0102_FlagPath_Wedge45: loose_geometry: 1 loose vertices, 0 loose edges

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons), listed under `two_sided` in the manifest.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the new pieces with the finished ones of Batch_001, 004, 011 and 021, connection point on connection point. Water and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository, because it uses `tools/placement` and the neighbouring batches. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values and can be used as an example for building a quay.

## Tests
* **Joints:** the pieces were set together with the finished ones of Batch_001, 004, 011 and 021 on their connection points. Quay: 45 pieces, 27 joints, widest gap 0.00 mm. Mole: 9 pieces, 0.00 mm. Streets: 30 pieces. Collision bodies overlap only where pieces are meant to reach into each other: the joint pier covers the ends of two quay walls (0.66 m), bollards are rooted 0.30 m deep in the quay, the end post of the railing stands in the last rail (0.13 m), and the round end of the crown wall on the mole is built against the foot of the beacon tower (0.60 m). (Corrected on 2026-12-27: the first version of this text said that nothing overlaps. That test had left the joined pieces out.) The floats lie 60 mm apart on purpose; the link plate covers that gap.
* **Walking:** the mole head and the cross float have no unreachable floor (body 0.36 m radius, 1.92 m tall). This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 23 of 23 pieces facing outward. A second test looks from outside for places where one sees into a hollow mesh: 0 pieces above 0.3 % of the view.
* **Files:** every FBX was imported again into an empty Blender scene: 23 files, no failure, no warning. Results per piece are in `validation/`.
* **What the checks found and what was corrected before delivery:** two surfaces lay in the same plane on the end faces of the corners and showed black; the mole head had gaps between its paving stones and loose blocks beside it; weed was hidden behind the stones. In the finished piece `1098` of Batch_021 a slit was found under the crown wall and closed; that correction is already in Batch_021.
* **Left as it is:** on the joint pier and the cross float two weed ribbons of 2 to 4 cm2 share a plane.

## Known weak points
* Nothing here has been seen in Unreal.
* **Triangle counts above 100,000:** `1098_BreakwaterSegment_MoleHead` 250,438 and `0098_BreakwaterSegment_RoundHead` 134,352. They count on Nanite. Without Nanite they need LODs.
* **Repeats:** a run of several equal corners shows the same stones and the same weed. Put walls or the short length between them and turn round bollards.
* **Joints with other families** (`1082`, `2582`) are only covered by the joint pier, not made to match stone by stone.
* **All moving things are static:** floats, link plates, chains and ropes are not simulated. The floats do not follow the tide by themselves.
* **Sizes are rules of thumb.** Wall thickness, blocks and bollards were chosen for plausible proportions, not calculated.
* **Thin parts** (weed, ropes of the railing) may shimmer in the distance. Check them with temporal anti-aliasing.
* No water, sea bed or ground behind the walls is included.
