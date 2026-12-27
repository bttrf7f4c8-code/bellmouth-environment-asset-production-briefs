# Handoff: Orra / Bellmouth, Batch_045 (roofs, rainwater, balconies, galleries, stairs: courtyard, salt side, repaired)

**What this is.** 60 original environment assets, catalog rows ORRA-1521 to 1540, ORRA-2021 to 2040 and ORRA-2521 to 2540, with 21 companion pieces. They continue the
families of Batch_008 (V1) and Batch_020 (V2, V3) on the same grids and connection points.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` in the repository root and the notes in `README.md`.
1. Build a yard corner: 1537 corner, two bays along +X, one bay along the other wall, end piece mirrored; 1538 between two posts. Report every gap.
2. Set 2021 beside 0021, 2521 beside 0021, 2523 at the end of a row of 0023 and 2537 beside 0037. The ridge and eave lines must meet at the bay lines (2521: front eave and ridge only).
3. Walk the six stairs (1539, 1540, 2039, 2040, 2539, 2540) and the galleries (1537, 2037, 2537) up, down and through. Report where the character sticks. 2539 is the steepest: 38 degrees.
4. Hang the leaf of 2038 on `leaf_hinge` and test the sign of its roll. Put the lid of 2525 on `hatch_hinge`, the vane of 1534 on `vane_axis`.
5. Look at 2030, 2530 and 1530 under a wall head of 3.0 m with their gutters.

**Direction matters.** Pieces that are not symmetrical need a mirrored instance (scale X = -1) at the right-hand end, not a turned one. The notes in the manifest say which.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. The results of the geometric tests are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
