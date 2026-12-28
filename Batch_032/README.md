# Batch_032 - Terrain: compact near-path and broad forms

Catalog rows **ORRA-0621 to ORRA-0640** (variant V2, compact form beside a path) and **ORRA-1121 to ORRA-1140** (variant V3, broad slope or extended formation): 40 terrain pieces.
They are the small and the large sister of the terrain set `ORRA-0121` to `0140` (Batch_002) and use the same rock, soil and turf materials.

None is a scaled copy. The compact pieces are made for the edge of a path, where a body stands half a metre away: steps, seats, a one-person cell, a sunken track. The broad pieces add something that only makes
sense at that size: a cliff with a buttress, a boulder one can walk through, a cave with two mouths, a slope with a zigzag path, a river bend, the closed end of a gully.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## What joins what
| Family | Straight module (Batch_002) | Compact | Broad |
|---|---|---|---|
| Cliff, 6 m | `0121` 8 m, `0128` cave | - | `1121` 16 m with buttress, `1128` twin cave, 8 m: same end profile, any order |
| Cliff, 3 m | - | `0621`, `0627`, `0628`, 4 m each: same end profile, any order | - |
| River bank | `0126` 6 m | `0626` 1 m high, 3 m long (its own profile) | `1126` bend, 45 degrees, both ends as `0126` |
| Terraces | `0130`, `0139` | `0630`, `0639`: 0.35 m ledges (their own profile) | `1130` four terraces with a path = two `0130` stacked; `1139` corner, both ends as `0130` |
| Gully | `0138` wall | `0638` cheek of a sunken path | `1138` closed end; joins the high ends of `0138` on both sides |
| Tiles | `0133`, `0135`, `0137` | `0633` 2 m, `0637` 4 m | `1125`, `1133`, `1137` 8 m along X; `1135` 8 x 8 m on all sides |

The ends of `0627`, `1121`, `1126`, `1128`, `1130`, `1138` and `1139` are fitted to the outline of the older module they join (`weld.py`, outlines in `end_profiles.json`): 95 % of each outline lies within 3 mm
of its partner, single corners up to 11 mm, the rear upper edge of the caves up to 2 cm. Measured in the FBX files with `tools/seam_check`; the list is in `validation/joints.txt`.

Everything else stands alone and needs no partner.

## Rules for this set
* **Pivot** is on the ground the player walks on, z = 0, and at the start of the run for modules (x = 0). Rock and soil go 0.25 to 1 m deeper, so small slopes do not show a gap.
* **Fronts face -Y** (Unreal: +Y). To the left of a run lies x = 0.
* **Water heights** as in the harbour set: `1137` is built for high water at z = -0.9 and low water at -2.0; `0637` for mean water at -0.45. The hollow `1136` takes a water plane at -0.42, the channel in `1135` one at -0.17.
* **Hollows** (`0631`, `0634`, `0635`, `0636`, `1135`, `1136`) lie below z = 0. Cut or lower the landscape under them.
* **Mirroring:** `0638` and `0639` may be mirrored with scale X = -1 for the other side.
* **Backdrops** `0640` and `1140` have no collision and must stay far away: 250 m and 1.5 km.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0621_LowCliff_4m | primary | 4 x 2.22 x 3.45 | 4 x 0 x 0 | 60,306 | 6 | start of the run (x = 0), z = 0 at the foot; face at about y = 0.3, rock runs back to y = 2 and 0.4 m below grade |
| ORRA-0622_BasaltSteps_ThreeRises | primary | 3.18 x 2.17 x 1.42 | one-off | 13,513 | 5 | centre of the flight at the lower path (z = 0); climbs towards +Y to z = 0.66 at y = 0.85 |
| ORRA-0623_SeatStone_FlatTop | primary | 1.49 x 0.7 x 0.68 | one-off | 35,344 | 1 | base centre at ground, buried 0.2 m; front faces -Y |
| ORRA-0624_EdgeStones_2mRow | primary | 2.02 x 0.78 x 0.36 | one-off | 17,574 | 6 | middle of the row at ground; the path lies on the -Y side |
| ORRA-0625_ScreeTongue_NarrowFan | primary | 3.4 x 2.42 x 1.63 | one-off | 62,344 | 28 | centre of the toe at ground (x = 0, y = 0); the tongue climbs towards +Y to z = 1.15 at y = 1.9 |
| ORRA-0626_TurfBank_3m | primary | 3 x 1.52 x 1.4 | 3 x 0 x 0 | 38,542 | 2 | start of the run (x = 0), z = 0 at the foot; face near y = 0.4, turf top z = 1.0 from about y = 0.5 to 1.4 |
| ORRA-0627_DripLedge_OverPath | primary | 4 x 2.85 x 3.46 | 4 x 0 x 0 | 74,418 | 10 | start of the run (x = 0), z = 0 at the foot; same line and end profile as ORRA-0621, roof blocks reach out to about y = -0.9 |
| ORRA-0628_CaveCell_LowCliff | primary | 4 x 3.57 x 3.45 | 4 x 0 x 0 | 103,974 | 11 | start of the run (x = 0), z = 0 at the foot; same line and end profile as ORRA-0621, shell runs back to y = 3.3 |
| ORRA-0629_LeaningSlab_ForOne | primary | 3.02 x 2.26 x 2.2 | one-off | 34,796 | 8 | middle of the shelter opening at ground; opening faces -Y |
| ORRA-0630_TurfSteps_ThreeLedges | primary | 4 x 1.91 x 1.4 | 4 x 0 x 0 | 41,256 | 3 | start of the run at the lower grade (x = 0, y = 0, z = 0); climbs 1.05 m over 2 m towards +Y |
| ORRA-0631_Hummocks_WithTrack | primary | 3.8 x 3 x 0.72 | one-off | 27,604 | 4 | centre at ground; the edges of the 3.8 x 3 m footprint lie at z = 0 with a 0.25 m skirt |
| ORRA-0632_PathSlab_Polished | primary | 2.77 x 2.04 x 0.29 | one-off | 46,132 | 6 | centre at path level (z = 0); the slab stands 5 to 9 cm proud, skirt buried 0.2 m |
| ORRA-0633_ShingleWedge_WallFoot | primary | 2 x 1.16 x 0.64 | 2 x 0 x 0 | 49,046 | 1 | start of the run at the toe (x = 0, y = 0, z = 0); lies against a wall at y = 1.15, 0.4 m high there |
| ORRA-0634_RootSteps_SmallBank | primary | 2.3 x 2.1 x 1 | one-off | 26,818 | 5 | middle of the lower edge at path level (z = 0); climbs 0.66 m to y = 2.1 |
| ORRA-0635_ClayPan_DriedPuddle | primary | 2.5 x 2.5 x 0.24 | one-off | 39,702 | 1 | centre at ground; the edges of the 2.5 m square lie at z = 0 |
| ORRA-0636_RutHollow_CartTrack | primary | 2.6 x 3.2 x 0.28 | one-off | 34,856 | 1 | centre at ground; the edges of the 2.6 x 3.2 m footprint lie at z = 0; cut the landscape or lower it 0.2 m under the piece |
| ORRA-0637_ShelfSteps_Landing | primary | 4 x 2.81 x 0.91 | 4 x 0 x 0 | 40,752 | 3 | start of the run at the water side (x = 0, y = 0); z = 0 at the landward edge y = 2.8, foot at z = -0.86 |
| ORRA-0638_CutBank_SunkenPath | primary | 3 x 1.86 x 1.72 | 3 x 0 x 0 | 34,255 | 3 | low end (x = 0) at path level; face leans back from y = 0.2, land behind to y = 1.8 |
| ORRA-0639_TurfSteps_SlopeEnd | primary | 2 x 2.07 x 1.4 | 2 x 0 x 0 | 25,969 | 4 | step side at the lower grade (x = 0, y = 0, z = 0) |
| ORRA-0640_ArchHeadland_120m | primary | 124.51 x 33.56 x 28.73 | one-off | 33,722 | 0 | middle of the headland at the waterline (z = 0); the sea side faces -Y, the arch is at x = +31 |
| ORRA-1121_LongCliff_16m_Buttress | primary | 16 x 5.7 x 7.33 | 16 x 0 x 0 | 202,112 | 16 | start of the run (x = 0), z = 0 at the foot; same line and end profiles as ORRA-0121, buttress reaches y = -1.6 |
| ORRA-1122_BasaltCauseway_Broad | primary | 8.9 x 10.03 x 2.7 | one-off | 133,468 | 41 | middle of the causeway at beach level (z = 0); climbs from the water side (y = -4.7) to the land (y = 4.7) |
| ORRA-1123_SplitGiant_WalkThrough | primary | 5.89 x 3.93 x 3.2 | one-off | 99,490 | 2 | middle of the gap at ground, buried 0.35 m |
| ORRA-1124_BoulderField_WithTrack | primary | 9.07 x 6.29 x 1.17 | one-off | 104,074 | 31 | middle of the field at ground, stones sunk about a quarter |
| ORRA-1125_ScreeApron_8m_Path | primary | 8 x 6.85 x 4.13 | 8 x 0 x 0 | 181,310 | 28 | start of the run at the toe (x = 0, y = 0, z = 0); climbs towards +Y to z = 3.6 at y = 6.2 |
| ORRA-1126_RiverBluff_Bend45 | primary | 12.2 x 7.88 x 2.85 | one-off | 100,340 | 48 | upstream end (x = 0) at the bank foot, z = 0; foot line near y = 0.62, bends towards -Y with a radius of 15.3 m |
| ORRA-1127_LongLedge_9m_Gallery | primary | 9.64 x 5.79 x 4 | one-off | 131,298 | 6 | middle of the gallery at ground; the rock is on the +Y side, buried 0.36 m |
| ORRA-1128_TwinCave_OneHall | primary | 8 x 7.37 x 6.49 | 8 x 0 x 0 | 175,864 | 12 | start of the run (x = 0), z = 0 at the foot; same line and end profiles as ORRA-0121, shell runs back to y = 6.4 |
| ORRA-1129_LongShelter_NaturalPier | primary | 11.86 x 6.57 x 4.07 | one-off | 177,876 | 9 | middle of the brow line (x = 0, y = 0) at ground, rock extends to +Y, buried 0.36 m |
| ORRA-1130_TerraceSlope_ZigzagPath | primary | 8 x 8.2 x 4.42 | 8 x 0 x 0 | 99,821 | 16 | start of the run at the lower grade (x = 0, y = 0, z = 0); climbs 4 m over 8 m towards +Y |
| ORRA-1131_GrassRidge_14m | primary | 14 x 6 x 1.81 | one-off | 67,206 | 28 | middle of the ridge at ground; all edges of the 14 x 6 m footprint lie at z = 0 with a 0.3 m skirt |
| ORRA-1132_PavementField_ThreeSteps | primary | 9.19 x 6.89 x 1.1 | one-off | 137,956 | 9 | middle of the field at ground; three levels at about 0.2, 0.46 and 0.73 m climb towards +Y, skirt buried 0.3 m |
| ORRA-1133_StormBeach_ThreeRidges | primary | 8 x 9 x 2.57 | 8 x 0 x 0 | 167,809 | 16 | start of the run at the seaward toe (x = 0, y = 0, z = 0); landward edge at y = 9, z = 0.95 |
| ORRA-1134_RootBank_10m_TwoTrees | primary | 9.99 x 3.36 x 2.2 | one-off | 91,144 | 5 | middle of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m |
| ORRA-1135_MudFlat_8m_Channel | primary | 8 x 8 x 0.7 | 8 x 8 x 0 | 115,231 | 17 | middle of the 8 x 8 m tile, z = 0 at the mean plate surface |
| ORRA-1136_WetHollow_TwoIslands | primary | 10 x 7.5 x 1.06 | one-off | 57,210 | 15 | middle at ground; all edges of the 10 x 7.5 m footprint lie at z = 0; cut the landscape or lower it by 0.75 m under the piece |
| ORRA-1137_TidalPlatform_SurgeGullies | primary | 8 x 10.98 x 2.15 | 8 x 0 x 0 | 74,430 | 24 | start of the run at the seaward edge (x = 0, y = 0); z = 0 at the landward edge y = 11, seaward foot at z = -2.1 |
| ORRA-1138_GullyHead_WithChute | primary | 5.68 x 11.42 x 3.86 | one-off | 90,316 | 7 | where the +Y wall begins (x = 0, y = 0) at the gully floor; the opposite wall begins at y = -3.4 |
| ORRA-1139_TerraceNose_90deg | primary | 3.91 x 3.92 x 2.41 | one-off | 45,735 | 24 | terrace side at the lower grade (x = 0, y = 0, z = 0); turns round the point (0, 4) |
| ORRA-1140_CoastRange_900m | primary | 900 x 461.62 x 107.67 | one-off | 25,908 | 0 | middle of the coast at the waterline (z = 0); the sea side faces -Y |

### Notes per asset

* **ORRA-0621_LowCliff_4m**: 3 m cliff for path cuttings, four metres long. Mixes in any order with ORRA-0627 and ORRA-0628, which have the same end profile. Rubble stays within 0.3 m of the face, so a path can run directly beside it.
* **ORRA-0622_BasaltSteps_ThreeRises**: Column stumps make three natural steps of 0.22 m, about 1.9 m wide between taller side columns. All treads can be walked.
* **ORRA-0623_SeatStone_FlatTop**: Low flat-topped stone at seat height (0.43 m), hollowed by wind and use. Room for two people.
* **ORRA-0624_EdgeStones_2mRow**: A 2 m row of angular stones that keeps feet and cart wheels off a verge. Turn it by 180 degrees for variety; loose chips lie on the garden side.
* **ORRA-0625_ScreeTongue_NarrowFan**: Narrow fan below one gully, for the foot of the 3 m cliff (ORRA-0621). Sweeps about 3 m wide; the path stays open 0.4 m in front of the toe.
* **ORRA-0626_TurfBank_3m**: One metre bank beside a brook path: turf edge, washed-out hollow, field stones and fine roots. Repeats every 3 m.
* **ORRA-0627_DripLedge_OverPath**: A path can run dry under the ledge: about 2.3 m clear height, roof reach 0.8 to 1.2 m. Hang ferns or a lamp from the joints.
* **ORRA-0628_CaveCell_LowCliff**: One-person cell: mouth about 1.1 m wide and 2.1 m high, chamber about 1.8 m wide and 2.6 m deep. Room for a store, a spring or a lamp.
* **ORRA-0629_LeaningSlab_ForOne**: Three-sided space under a slab that leans at 47 degrees, dry on the floor, with a seat stone at the back. A body can crouch or sit in it; it is not a passage.
* **ORRA-0630_TurfSteps_ThreeLedges**: Three ledges of 0.35 m that a body can climb anywhere along the run (step limit 0.45 m). Garden or path-side size of ORRA-0130; ORRA-0639 closes the open end.
* **ORRA-0631_Hummocks_WithTrack**: Three soft hummocks up to 0.45 m with a trodden track winding between them. The track is level enough for a cart wheel.
* **ORRA-0632_PathSlab_Polished**: Bedrock that shows through a path: feet have polished a line along X. Can be walked and driven over.
* **ORRA-0633_ShingleWedge_WallFoot**: Shingle that storms have thrown against a quay or garden wall. The back is flat: push it against any wall. Repeats every 2 m.
* **ORRA-0634_RootSteps_SmallBank**: Path up a small bank: tree roots hold three earth steps of 0.22 m, 1.6 m wide. Stand a tree from the tree batches beside it, on either side.
* **ORRA-0635_ClayPan_DriedPuddle**: Dried-up puddle: still damp in the middle, thin curled flakes at the rim. A single patch for a path or yard, it does not tile (ORRA-0135 does).
* **ORRA-0636_RutHollow_CartTrack**: Soft place in a cart track: two ruts at 1.0 m, up to 0.13 m deep. For standing water put a puddle plane at z = -0.06; it then shows only in the ruts.
* **ORRA-0637_ShelfSteps_Landing**: Natural landing steps of 0.28 m at a sheltered shore. Mean water around z = -0.45: the lowest ledge is then under water. Repeats every 4 m.
* **ORRA-0638_CutBank_SunkenPath**: Cheek of a sunken path: rises from 0.42 m to 1.37 m over 3 m. Scale X by -1 for the other side of the path.
* **ORRA-0639_TurfSteps_SlopeEnd**: Right-hand end of ORRA-0630: x = 0 has its step profile, x = 2 is an even slope of 27.7 degrees. For the left-hand end scale X by -1 in Unreal.
* **ORRA-0640_ArchHeadland_120m**: Backdrop only: keep it at least 250 m from the player. Low sun from behind shines through the arch.
* **ORRA-1121_LongCliff_16m_Buttress**: Sixteen metres of cliff with a joint-bounded buttress and a deep cleft beside it, for the middle of a long run of ORRA-0121 modules. Both ends match them. A body can stand in the cleft.
* **ORRA-1122_BasaltCauseway_Broad**: Broad pavement of column heads, about 7 x 9 m. Levels change by 0.2 m, so a body can walk from the water to the land; the lower heads are wet and green. Set mean water at about z = 0.2.
* **ORRA-1123_SplitGiant_WalkThrough**: Six metre boulder split by frost, 2.7 m high. The gap is about 0.95 m wide and can be walked through; the broken faces fit each other.
* **ORRA-1124_BoulderField_WithTrack**: Block field of about 8.5 x 6.4 m with 74 stones up to 1.5 m. A trodden line about 1.2 m wide winds through it along Y.
* **ORRA-1125_ScreeApron_8m_Path**: Broad 32 degree scree apron that repeats every 8 m, with a level trodden path about 0.9 m wide crossing it at z = 1.46. Lay it before ORRA-0121 with y = 6.2 at the cliff line. Only the path is a route.
* **ORRA-1126_RiverBluff_Bend45**: Outer bank of a river bend, 12 m along the foot and 45 degrees. Both ends have the profile of ORRA-0126, so straight and bent modules can be joined; the end connection is at (10.80, -3.86) and turned by 45 degrees. A slumped turf bench at about z = 1.2 breaks the drop. River surface at about z = -0.15.
* **ORRA-1127_LongLedge_9m_Gallery**: Nine metre overhang with a dry gallery behind the drip line: at least 2.3 m of headroom, 1.0 to 1.4 m deep. A path or a row of market tables fits under it.
* **ORRA-1128_TwinCave_OneHall**: Two mouths, 1.8 and 2.4 m wide, lead round a rock pier into one hall of about 6.3 x 3.5 m with 2.8 m of headroom. A body can walk in at one side and out at the other.
* **ORRA-1129_LongShelter_NaturalPier**: Long open hollow, 9 m wide and up to 2.7 m deep with 2.3 m of headroom at the brow and one natural pier. Big enough for a work yard, stalls or a few beds.
* **ORRA-1130_TerraceSlope_ZigzagPath**: Broad slope with four 1 m terraces and one zigzag path of four ramps, 1.1 m wide and about 13 degrees, from the lower to the upper grade. Its ends have the profile of two stacked ORRA-0130 flights.
* **ORRA-1131_GrassRidge_14m**: Long low swell, 14 x 6 m and about 1.5 m high, with ribs of limestone breaking through and a trodden track over a saddle. Scatter the ground-cover batches over the green channel.
* **ORRA-1132_PavementField_ThreeSteps**: Broad limestone pavement of 9 x 6.6 m in three steps of about 0.26 m, with grikes, basins and turf pockets. Collision is flat over the grikes so feet do not catch.
* **ORRA-1133_StormBeach_ThreeRidges**: Broad storm beach with three ridges, one for each size of storm: the highest and oldest has the largest stones and begins to turn green. Driftwood logs lie in the troughs. Repeats every 8 m; walk on the hulls.
* **ORRA-1134_RootBank_10m_TwoTrees**: Ten metres of river bank, 1.7 m high, held by the roots of two trees; place trees at the two marked points. Between them a trodden path of 1.2 m goes down to the water at 29 degrees.
* **ORRA-1135_MudFlat_8m_Channel**: Broad mud flat with a drying channel that winds through it. Tiles on all four sides without rotation; neighbouring tiles continue the channel along Y. Put a water plane at z = -0.17 for a trickle. Channel floor is 0.25 m down, so a body can step in and out.
* **ORRA-1136_WetHollow_TwoIslands**: Broad wet hollow, 0.65 m deep, with two dry islands, a sunken log and a small inflow from the north. For standing water put a plane at z = -0.42: islands, log and margin stay above it. Sides about 25 degrees.
* **ORRA-1137_TidalPlatform_SurgeGullies**: Broad wave-cut platform, 11 m deep, in six ledges of 0.32 to 0.36 m with two surge gullies that let the sea run far in. High water at z = -0.9 covers the lower half, low water at z = -2.0 uncovers all of it. Repeats every 8 m.
* **ORRA-1138_GullyHead_WithChute**: Closed upper end of a gully with a water chute in the back wall. Wall A continues ORRA-0138 at its high end; wall B continues the same module mirrored in Y. The floor is 3.4 m wide. No way up: blocking on all sides.
* **ORRA-1139_TerraceNose_90deg**: Terraces that turn 90 degrees round a hill spur. x = 0 mates with the x = 8 end of ORRA-0130, the other side with the x = 0 end of the same module turned by +90 degrees (Unreal: -90).
* **ORRA-1140_CoastRange_900m**: Backdrop only, 900 m long: headlands at the water, a first row of hills to about 80 m and a second to about 130 m. Keep it at least 1.5 km from the player; haze between the rows comes from the height fog of the level.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltRock | 2.0 | 2048 px |  |
| M_BM_ClayCrust | 2.0 | 1024 px |  |
| M_BM_CliffStrata | 4.0 | 2048 px |  |
| M_BM_CoastalShingle | 2.0 | 2048 px |  |
| M_BM_DistantRidge | 64.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_GrassSoil | 2.0 | 2048 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WetSilt | 2.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 33 passed clean, 7 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0630_TurfSteps_ThreeLedges: pivot: origin is 0.065 m outside the bounds
* ORRA-0633_ShingleWedge_WallFoot: loose_geometry: 6 loose vertices, 0 loose edges
* ORRA-0639_TurfSteps_SlopeEnd: loose_geometry: 1 loose vertices, 0 loose edges
* ORRA-1125_ScreeApron_8m_Path: duplicate_faces: 1 triangles duplicate another one in the same place
* ORRA-1133_StormBeach_ThreeRidges: loose_geometry: 1 loose vertices, 0 loose edges
* ORRA-1133_StormBeach_ThreeRidges: seam_x: all 42 open seam vertices lie within 1 mm of the opposite edge; 1 of 1623 capped seam vertices are more than 1 mm from the opposite edge (worst 1.3 mm): ends are closed, so a visible step, not a hole
* ORRA-1135_MudFlat_8m_Channel: degenerate_triangles: 27 of 115231 triangles have (near) zero area
* ORRA-1135_MudFlat_8m_Channel: loose_geometry: 13 loose vertices, 0 loose edges
* ORRA-1139_TerraceNose_90deg: pivot: origin is 0.080 m outside the bounds
* ORRA-1139_TerraceNose_90deg: degenerate_triangles: 1 of 45735 triangles have (near) zero area

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. Pieces that lie below the ground stand on a lowered floor in the picture.
The `_assembly_*.png` pictures place the finished meshes together with modules of Batch_002 and plants of Batch_007; water and flat ground are stand-ins.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Faces:** every surface was checked for parts that are turned inside out.
* **Walking:** a player-sized body (0.36 m radius, 1.92 m tall, 0.45 m step) was sent through 12 pieces, once against the collision hulls and once against the visible surface: 0622, 0628, 0630, 0634, 0637, 1122, 1123, 1125, 1128, 1130, 1132 and 1134. It reached every tread, ledge and path; it gets into the one-person cave cell (0628), through the split in the boulder (1123) and in at one cave mouth and out at the other (1128). The report is `validation/walk_report.json`. The check knows no slope limit, so walk the scree path (1125) and the 29 degree river path (1134) in Unreal. This is no engine test.

## Known weak points
* **Nothing has been seen in Unreal.** The large pieces have 100,000 to 210,000 triangles and are meant for Nanite; without Nanite they need LODs.
* **Backs are open.** Cliffs, banks and terraces have no rear face; they must be pushed into the landscape or against each other.
* **Ends:** each module end is closed with a plain face, flush with the end or up to about 1.5 cm behind it. It is there so that nobody looks into a hollow shell, not to be looked at. Land sides that go into the ground stay open. Hide free ends with rocks or `0639` and `1139`.
* **`1135`** repeats visibly if more than about three tiles lie side by side in one row. Turn nothing: the channel only continues along Y.
* **`1138`** has a chute that looks climbable; the collision closes it.
* **`1140`** is a silhouette. Its slopes are coarse and show stretched texture from nearer than about 600 m.
* **Collision on stones and shingle** is flat on purpose, so feet sink up to about 8 cm into the largest pebbles of `1133` and `0633`.
* **Fill behind the gully:** where 1138 meets the older 0138, small slits of light can show between the two backs. Bring the landscape up behind the walls.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `1128`: stones and ends that lay twice in one plane are separated, also where two modules stand in a row, and folds in the stone faces are removed. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Collision of `0625`, `0632`, `1124`, `1125`, `1126`, `1131`, `1133`, `1137` and `1139`: the hulls are now fitted to the finished surface (6 to 48 convex hulls per piece). Where a person can stand, 82 to 100 % of the area now holds the feet within 10 cm of what you see; before it was 41 to 78 %. The walk check was run again for `1125`. The visible meshes are unchanged, except that `1125_ScreeApron_8m_Path` has two closed cut ends.
* `1121_LongCliff_16m_Buttress`, `1123_SplitGiant_WalkThrough` and `1129_LongShelter_NaturalPier` keep their old, coarser collision: hulls that fit the top better would have closed the split in `1123` and parts of the walking area at the foot of the two cliffs. `1138_GullyHead_WithChute` keeps its collision too, because it closes the chute on purpose.
* `0627_DripLedge_OverPath`, `0628_CaveCell_LowCliff`, `1121_LongCliff_16m_Buttress`, `1127_LongLedge_9m_Gallery`, `1128_TwinCave_OneHall` and `1129_LongShelter_NaturalPier`: the surface of the rock no longer folds through itself at the undersides, the back and the module ends, so there are no holes to look through from inside; the shape changes by less than you can see from the path. The cleft in `1121` now ends inside the rock; before, it opened the back. The outer size changes by up to 8 mm. Origin, connection points, collision and material names are unchanged.
