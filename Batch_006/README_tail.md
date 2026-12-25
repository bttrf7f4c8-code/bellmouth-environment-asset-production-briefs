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
