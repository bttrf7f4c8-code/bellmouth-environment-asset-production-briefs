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
