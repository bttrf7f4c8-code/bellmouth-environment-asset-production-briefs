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
