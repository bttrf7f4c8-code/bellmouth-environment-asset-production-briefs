## Materials

* New: `M_BM_SettCalm` (paving stone) and `M_BM_JointCalm` (joint filling), 1 m tiles at 1024 px.
* Vertex colour A (brightness per stone) now stays between about 0.3 and 0.7. For older meshes the same effect needs no new import: in the master material,
  lower the strength of the per-stone tint from 0.42 to about 0.15 and raise its base from 0.78 to 0.92.
* Piles carry no painted tide mark, because water level differs per place. Add wetness and algae in the material by world height, about 0.4 m either side of the water line.

## Known weak points

* The setts are deliberately regular. Long flat streets may look too even: mix A, B and C, and use the random cobbles (ORRA-0101) on squares.
* `PitchRoad_1m` A, B and C use the same bond with other joint positions: over a third of the surface differs by more than 3 mm. They exist to hide repetition and count as one
  catalog row. The manifest checker reports them as similar meshes, which is right.
* The grate piece has no gully trap or pipe below the sump. Its slots are 15 to 21 mm wide.
* The flares of the crossing ramp slope 1:8.3, steeper than the 1:12 of the walking line.
* `KerbDrain_CurveR2` must be laid flat or tilted as a whole corner. There is no pitched curve.
* There is no 3 m wide road piece. Use one 2 m piece plus kerbs, or ask for the widths Bellmouth really needs.
* Light versions show simpler stone outlines in close-up. Use the first edition where the player stands right next to the masonry.

## Fixed in earlier batches at the same time

A new check (`tools/orient_check.py`) found surfaces that were turned inside out. Blender shows both sides, Unreal does not, so previews never revealed it:
`ORRA-0111_DrainGrate` (all bars), `ORRA-0114_TerracedWall` (three drain pipes) and `ORRA-0153_SpringSurround` (the earth bank). All three are rebuilt; please import them again.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0116_StoneFootbridge_Light`: the stones on the underside of the arch now lie on the curve, with joints of 7 mm and slightly worn edges; before, each stone was a flat slab tilted against its neighbours, which looked like fish scales in low light. Origin, size, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge_Light`: the mortar behind the stones of both parapets now reaches the end of the piece; before, it stopped 3 to 5 cm short and one could see through the joint between two pieces. Origin, size, connection points, collision and material names are unchanged.
* `0118_CoveredBridgePortal_Light`: ridge boards, cut roof ends, rafters and gable boards no longer share a plane (1 to 3 mm apart), so nothing flickers there. The outer size changes by 4 mm. Origin, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge_Light`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
* `0116_StoneFootbridge_Light`: stones now fill the strips beside the arch, where only mortar showed. Below the string course and between parapet and coping one can no longer see through the bridge. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the stone beside the steps of `0106_MossySteps_Light` (34 mm). Origin, module size, connection points, collision and material names are unchanged.
