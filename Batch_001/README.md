# Batch_001 - Roads, pathways and circulation

Catalog rows **ORRA-0101 to ORRA-0120** (variant V1, `P1_Map_Core`): 20 primary assets, plus alternates and companion parts that
carry the same ID and are **not** counted as extra rows.

Staging only. Nothing here touches the live Orra project.

## How the kit fits together
* Grid 0.5 m. Road tiles 4 x 4 m, pavement tiles 2 x 2 m, linear pieces 2 m or 4 m along +X.
* z = 0 is road level. Pavement tiles sit at **z = +0.12**, the curb height.
* **Curb rule:** a curb stands on the outer 0.16 m of the road tile (or on the ledge of the drainage channel). Its back edge is on
  the grid line, so pavement tiles stay on grid.
* Linear pieces start at x = 0 and run along +X. Curb: road on -Y, pavement on +Y. Turn 180 degrees for the other side.
* Cobble, flagstone and wall stones cross the module border and are cut exactly on it, so copies and A/B layouts interlock.
  Keep neighbouring tiles at the same rotation.
* `ORRA-0106_MossySteps` rises 0.80 m, the same as `ORRA-0113_LowRetainingWall`, so a flight fits into a gap in that wall.

## Texture update

The limestone base colour (`T_BM_LimestoneWeathered_BC.png`) was made greyer and darker after the first hand-off, because it read as
beige sand in low amber light. Only that one image changed: meshes, normal and ORM maps are the same. The single-asset previews still show
the old colour; the two `_assembly_street` pictures show the new one.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0101_CobbleRoad_A | primary | 4 x 4 x 0.14 | 4 x 4 x 0 | 165,407 | 1 | centre of the 4 x 4 m tile, z = 0 at the mean walking surface |
| ORRA-0101_CobbleRoad_B | alternate | 4 x 4 x 0.14 | 4 x 4 x 0 | 168,599 | 1 | centre of the 4 x 4 m tile, z = 0 at the mean walking surface |
| ORRA-0102_FlagPath_A | primary | 2 x 2 x 0.11 | 2 x 2 x 0 | 17,674 | 1 | centre of the 2 x 2 m tile, z = 0 at the walking surface (place at z = +0.12 behind a curb) |
| ORRA-0102_FlagPath_B | alternate | 2 x 2 x 0.11 | 2 x 2 x 0 | 17,650 | 1 | centre of the 2 x 2 m tile, z = 0 at the walking surface (place at z = +0.12 behind a curb) |
| ORRA-0102_FlagPath_QuarterR2 | companion | 2 x 2 x 0.08 | one-off | 12,813 | 1 | arc centre, z = 0 at the walking surface |
| ORRA-0103_WetSettsCrossing | primary | 4 x 4 x 0.12 | 4 x 4 x 0 | 130,041 | 1 | centre of the 4 x 4 m tile, z = 0 at the road surface |
| ORRA-0103_WetSettsCrossing_Puddles | companion | 3.29 x 2.71 x 0 | one-off | 1,290 | 0 | same origin as ORRA-0103_WetSettsCrossing |
| ORRA-0104_GravelLane | primary | 4 x 4 x 0.17 | 4 x 4 x 0 | 65,716 | 1 | centre of the 4 x 4 m tile, z = 0 at both side edges, crown +0.035 |
| ORRA-0105_EarthPath_A | primary | 2 x 2 x 0.19 | 2 x 2 x 0 | 23,991 | 1 | centre of the 2 x 2 m tile, z = 0 at both side edges |
| ORRA-0105_EarthPath_B_Roots | alternate | 2 x 2 x 0.19 | 2 x 2 x 0 | 26,983 | 1 | centre of the 2 x 2 m tile, z = 0 at both side edges |
| ORRA-0106_MossySteps | primary | 2.36 x 2.52 x 1.23 | 2 x 0 x 0.8 | 94,305 | 1 | foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade |
| ORRA-0107_CurvedCurb_R2Outer | primary | 1.52 x 0.74 x 0.31 | one-off | 3,992 | 4 | start of the arc, back edge on y = 0, tangent along +X, z = 0 road level |
| ORRA-0107_CurvedCurb_R4Inner | alternate | 2.82 x 1.28 x 0.31 | one-off | 7,644 | 4 | start of the arc, back edge on y = 0, tangent along +X, z = 0 road level |
| ORRA-0107_CurbStraight_2m | companion | 1.99 x 0.17 x 0.31 | 2 x 0 x 0 | 4,604 | 1 | start of the run, back edge (pavement side) on y = 0, z = 0 road level; road on -Y |
| ORRA-0108_CornerCurb | primary | 1.16 x 1.16 x 0.31 | one-off | 5,496 | 3 | start of the first leg, back edge on y = 0, z = 0 road level; the pavement corner is at (1, 0) |
| ORRA-0109_CurbCutRamp | primary | 4 x 2.17 x 0.31 | 4 x 2 x 0 | 51,152 | 7 | start of the curb run, back edge on y = 0, z = 0 road level |
| ORRA-0110_DrainageChannel | primary | 2 x 0.5 x 0.19 | 2 x 0 x 0 | 12,552 | 6 | start of the run on the road edge (y = 0), z = 0 road level |
| ORRA-0111_DrainGrate | primary | 0.5 x 0.34 x 0.12 | 0.5 x 0 x 0 | 7,680 | 1 | start corner on the road edge (y = 0), z = 0 road level; grate face 12 mm below |
| ORRA-0112_CulvertEntrance | primary | 5.8 x 4.24 x 2.56 | one-off | 165,720 | 11 | centre of the opening at the face of the headwall, z = 0 water invert; channel leaves along -Y |
| ORRA-0113_LowRetainingWall_A | primary | 2 x 0.46 x 1.08 | 2 x 0 x 0 | 16,680 | 1 | start of the run (x = 0), front face line y = 0, z = 0 at the lower grade; retained earth on +Y at z = 0.8 |
| ORRA-0113_LowRetainingWall_B | alternate | 2 x 0.46 x 1.09 | 2 x 0 x 0 | 16,620 | 1 | start of the run (x = 0), front face line y = 0, z = 0 at the lower grade; retained earth on +Y at z = 0.8 |
| ORRA-0114_TerracedWall | primary | 4 x 1.66 x 2.66 | 4 x 0 x 0 | 81,362 | 3 | start of the run, lower face on y = 0, z = 0 lower grade; retained earth beyond y = 1.6 |
| ORRA-0115_TimberBoardwalk | primary | 2 x 2.03 x 1.67 | 2 x 0 x 0 | 32,988 | 3 | start of the run on the centre line, z = 0 at the deck surface; piles reach 1.5 m below |
| ORRA-0116_StoneFootbridge | primary | 6 x 2.79 x 3.03 | 6 x 0 x 0 | 236,340 | 26 | start of the span on the centre line, z = 0 path level at both ends |
| ORRA-0117_RopeDeck_Bay2m | primary | 2 x 1.42 x 1.14 | 2 x 0 x 0 | 19,808 | 6 | start of the span on the centre line, z = 0 at the plank tops |
| ORRA-0117_RopeDeck_Span8m | alternate | 10.81 x 2.13 x 2.12 | one-off | 93,090 | 30 | start of the span on the centre line, z = 0 at the plank tops |
| ORRA-0118_CoveredBridgePortal | primary | 2.49 x 4.79 x 5.37 | 2 x 0 x 0 | 126,570 | 10 | front of the deck on the centre line, z = 0 road level; the bridge continues along +X |
| ORRA-0119_SwitchbackLanding | primary | 4 x 4 x 2.21 | one-off | 103,609 | 11 | outer edge of the turn on the axis between the legs, z = 0 at the lower leg |
| ORRA-0120_StairRestLanding | primary | 4.43 x 3.18 x 2.34 | 4 x 0 x 1.2 | 162,512 | 12 | foot of the flight on the centre line: x = 0 first riser, z = 0 lower grade |

### Notes per asset

* **ORRA-0101_CobbleRoad_A**: Stones cross the tile border and are cut exactly on it, so copies and the A/B layouts interlock on all four sides. Do not rotate a tile next to an unrotated one.
* **ORRA-0101_CobbleRoad_B**: Stones cross the tile border and are cut exactly on it, so copies and the A/B layouts interlock on all four sides. Do not rotate a tile next to an unrotated one.
* **ORRA-0102_FlagPath_A**: Border stones are cut on the tile edge and match on all sides and between A and B.
* **ORRA-0102_FlagPath_B**: Border stones are cut on the tile edge and match on all sides and between A and B.
* **ORRA-0102_FlagPath_QuarterR2**: Pavement infill for a street corner built from two ORRA-0107_CurvedCurb_R2Outer pieces (arc radius 2.0 m). Straight edges match the 0102 tile borders in height only, not stone by stone.
* **ORRA-0103_WetSettsCrossing**: Drops into a road run in place of one 0101/0104 tile. Straight stone edging at x = +/-2 m hides the change of paving; the pale flagged strip (x = +/-0.8 m) is the walking line. Two worn hollows match the puddle companion.
* **ORRA-0103_WetSettsCrossing_Puddles**: Place at the crossing's exact transform. R = puddle depth 0..1. No collision by design.
* **ORRA-0104_GravelLane**: Two cart ruts 1.48 m apart, mossy crown. Side edges run out at z = 0 so it can lie in landscape or against a curb.
* **ORRA-0105_EarthPath_A**: Trodden line 0.85 m wide between soft mossy shoulders. Swaps freely with the B_Roots tile.
* **ORRA-0105_EarthPath_B_Roots**: Trodden line 0.85 m wide between soft mossy shoulders. Surface roots stay inside the tile, so it swaps freely with A.
* **ORRA-0106_MossySteps**: 5 risers of 0.16 m, treads 0.40 m, clear width 1.9 m. Chain by placing the next pivot at (2.0, 0, 0.8). Collision is one ramp through the nosings that starts 0.40 m before the first riser.
* **ORRA-0107_CurvedCurb_R2Outer**: 45 degree arc, back-edge radius 2.0 m, pavement inside the bend. Two pieces make 90 degrees: place the second at the 'end' connection turned by +45 degrees. The corner is filled by ORRA-0102_FlagPath_QuarterR2.
* **ORRA-0107_CurvedCurb_R4Inner**: 45 degree arc, back-edge radius 4.0 m, pavement outside the bend. Two pieces make 90 degrees: place the second at the 'end' connection turned by -45 degrees.
* **ORRA-0107_CurbStraight_2m**: Companion: the catalog lists only curved and corner curbs, but neither is usable without a straight run.
* **ORRA-0108_CornerCurb**: Tight 90 degree corner around a square pavement tile, legs 1.0 m, rounded quoin stone of 0.16 m radius.
* **ORRA-0109_CurbCutRamp**: Ramp 1:12 (0.12 m over 1.44 m), 1.6 m wide, flares 1:10, 0.56 m level strip behind, 8 mm upstand at the road. Replaces 4 m of curb and two 0102 pavement tiles.
* **ORRA-0110_DrainageChannel**: 0.5 m wide strip: 0.34 m dish, 70 mm deep, plus a 0.16 m ledge that the curb stands on (put the curb pivot at y = 0.5).
* **ORRA-0111_DrainGrate**: Real through-slots of 22-30 mm. Sits in a 0.5 m gap left in an 0110 channel run; shallow dark sump included, so no hole in the ground is needed.
* **ORRA-0112_CulvertEntrance**: Opening 1.2 m wide x 1.2 m high, vault 2.0 m deep with a closed dark back wall (scenery, not a passage). Bank soil goes behind the wing walls; road level is the coping top at 1.94 m.
* **ORRA-0113_LowRetainingWall_A**: One-sided: the +Y side is plain core meant to be buried. Cut stone ends are capped, so a free end is closed.
* **ORRA-0113_LowRetainingWall_B**: One-sided: the +Y side is plain core meant to be buried. Cut stone ends are capped, so a free end is closed.
* **ORRA-0114_TerracedWall**: Lower wall 1.34 m, 0.8 m planting ledge (soil surface included, plants are not), upper grade at 2.40 m. Three weep pipes with stain masks.
* **ORRA-0115_TimberBoardwalk**: Joists butt at x = 0 and x = 2; one pile bent per module.
* **ORRA-0116_StoneFootbridge**: Clear deck 2.0 m, parapet 0.77 m, deck rises 0.55 m (steepest slope 16 degrees). Arch opening 4.0 m wide, soffit crown at z = 0.07, abutments reach z = -1.7. Headroom depends on how deep the water is set.
* **ORRA-0117_RopeDeck_Bay2m**: Straight repeatable 2 m bay for spline meshes or long crossings; bend it with the spline to get sag. Clear width 1.2 m, hand rope at 1.0 m. Static mesh: sway needs a material offset or rig in Unreal.
* **ORRA-0117_RopeDeck_Span8m**: Complete 8 m crossing with 0.45 m sag, end posts, sills and stone anchors. Clear width 1.2 m, hand rope at 1.0 m. Static mesh: sway needs a material offset or rig in Unreal.
* **ORRA-0118_CoveredBridgePortal**: Clear opening 2.78 m wide between the plinths, 3.0 m high. Back end (x = 2.0) is open and square so roof, plates and deck can continue in a later bridge bay module. Shingled roof, louvred gable vent.
* **ORRA-0119_SwitchbackLanding**: 180 degree turn climbing 0.80 m; legs 1.4 m wide, slope 4 to 10 degrees with four log risers. Border has a 1.0 m skirt to sink into landscape; outer lumps are not periodic because it is a one-off piece.
* **ORRA-0120_StairRestLanding**: Two flights of 4 risers (0.15 x 0.30 m) around a 1.9 m landing with a stone bench; clear width 2.3 m. Walk collision is two ramps and a flat; the lower ramp starts 0.30 m before the first riser.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 17 passed clean, 12 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0101_CobbleRoad_A: loose_geometry: 67 loose vertices, 0 loose edges
* ORRA-0101_CobbleRoad_A: seam_x: all 15 open seam vertices lie within 1 mm of the opposite edge; 2 of 1849 capped seam vertices are more than 1 mm from the opposite edge (worst 6.8 mm): ends are closed, so a visible step, not a hole
* ORRA-0101_CobbleRoad_A: seam_y: all 17 open seam vertices lie within 1 mm of the opposite edge; 7 of 1606 capped seam vertices are more than 1 mm from the opposite edge (worst 18.7 mm): ends are closed, so a visible step, not a hole
* ORRA-0101_CobbleRoad_B: loose_geometry: 67 loose vertices, 0 loose edges
* ORRA-0101_CobbleRoad_B: seam_x: all 15 open seam vertices lie within 1 mm of the opposite edge; 2 of 1849 capped seam vertices are more than 1 mm from the opposite edge (worst 6.8 mm): ends are closed, so a visible step, not a hole
* ORRA-0101_CobbleRoad_B: seam_y: all 17 open seam vertices lie within 1 mm of the opposite edge; 7 of 1606 capped seam vertices are more than 1 mm from the opposite edge (worst 18.7 mm): ends are closed, so a visible step, not a hole
* ORRA-0103_WetSettsCrossing: loose_geometry: 16 loose vertices, 0 loose edges
* ORRA-0105_EarthPath_A: seam_x: all 44 open seam vertices lie within 1 mm of the opposite edge; 1 of 534 capped seam vertices are more than 1 mm from the opposite edge (worst 2.0 mm): ends are closed, so a visible step, not a hole
* ORRA-0105_EarthPath_B_Roots: seam_x: all 44 open seam vertices lie within 1 mm of the opposite edge; 1 of 534 capped seam vertices are more than 1 mm from the opposite edge (worst 2.0 mm): ends are closed, so a visible step, not a hole
* ORRA-0107_CurbStraight_2m: seam_x: 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole
* ORRA-0111_DrainGrate: pivot: origin is 0.011 m outside the bounds
* ORRA-0113_LowRetainingWall_A: seam_x: 6 of 514 capped seam vertices are more than 1 mm from the opposite edge (worst 110.8 mm): ends are closed, so a visible step, not a hole
* ORRA-0113_LowRetainingWall_B: seam_x: 6 of 514 capped seam vertices are more than 1 mm from the opposite edge (worst 110.8 mm): ends are closed, so a visible step, not a hole
* ORRA-0115_TimberBoardwalk: seam_x: 18 of 42 capped seam vertices are more than 1 mm from the opposite edge (worst 94.0 mm): ends are closed, so a visible step, not a hole
* ORRA-0116_StoneFootbridge: loose_geometry: 6 loose vertices, 0 loose edges
* ORRA-0117_RopeDeck_Bay2m: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Snap test

The FBX files were re-imported and snapped into a street (75 placed pieces). Rays were dropped on both sides of each joint.
"Step" is the height difference across the joint. Joints between rounded stones are naturally uneven, so a step of a few
millimetres is the stone surface, not a misfit.

| Joint | Samples | Holes | Median step (mm) | 95% of steps below (mm) |
|---|---|---|---|---|
| cobble B to A x=-6 | 60 | 0 | 4.6 | 25.2 |
| cobble A to setts crossing x=-2 | 60 | 0 | 5.9 | 22.1 |
| setts crossing to cobble B x=2 | 60 | 0 | 7.0 | 23.4 |
| cobble B to A x=6 | 60 | 0 | 4.6 | 25.2 |
| curb to pavement y=2 | 80 | 0 | 2.9 | 9.0 |
| pavement to pavement x=-8 | 60 | 0 | 0.8 | 2.6 |
| ramp to pavement y=4 | 60 | 0 | 3.7 | 10.1 |
| ramp to pavement x=2 | 40 | 0 | 3.5 | 21.0 |
| road to channel y=-2 | 90 | 0 | 10.5 | 19.6 |
| curb to pavement y=-2.5 | 90 | 0 | 2.7 | 13.4 |
| curved curb to quarter paving | 40 | 0 | 4.0 | 20.1 |

Not in the snap test: walls, steps, boardwalk, bridges, culvert, portal, switchback and stair landing.

## About the `seam` warnings above

The validator compares vertices on opposite edges of repeating modules. Three pieces were followed up by hand:

* Retaining wall A: every border vertex has a partner within 1 mm on the opposite edge, tested at four tolerances. The six flagged
  vertices look like false alarms.
* Cobble layout A: most flagged points are ordinary stone surface points that lie within 0.5 mm of the border without being on the
  cut. A handful on the cut itself differ by up to 8 mm; those are on cobble sides about 8 cm below the walking surface.
* Boardwalk: the flagged points are grid points on joist ends under the deck.

The straight curb ends 2-3 mm short of its module, which reads as a mortar joint. The same follow-up was not done for cobble layout B,
the two earth paths and wall B, which show the same kind of warning.

The `pivot` warning on the drain grate is expected: its frame starts 11 mm inside the module corner. The `texel_density` warning on
the rope deck comes from thin ropes using half a rope tile.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0112_CulvertEntrance` and `0116_StoneFootbridge`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. Mortar lies behind the joints, so no light comes through. Origin, size, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge`: the mortar behind the stones of both parapets now reaches the end of the piece; before, it stopped 3 to 5 cm short and one could see through the joint between two pieces. Origin, size, connection points, collision and material names are unchanged.
* `0118_CoveredBridgePortal`: ridge boards, cut roof ends, rafters and gable boards no longer share a plane (1 to 3 mm apart), so nothing flickers there. The outer size changes by 4 mm. Origin, connection points, collision and material names are unchanged.
* `0112_CulvertEntrance` and `0116_StoneFootbridge`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge`: stones now fill the strips beside the arch, where only mortar showed. Below the string course and between parapet and coping one can no longer see through the bridge. `0112_CulvertEntrance`: mortar lies behind the joints of the side walls in the passage. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the stone beside the steps of `0106_MossySteps` (36 mm). In `0119_SwitchbackLanding` a loose pebble that floated 16 cm above the ground is gone. Origin, module size, connection points, collision and material names are unchanged.
