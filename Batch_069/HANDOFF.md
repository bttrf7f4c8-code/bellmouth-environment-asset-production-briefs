# Handoff: Orra / Bellmouth, Batch_069 (joining pieces for harbour and quay streets)

**What this is.** 23 companion pieces for finished rows. They add no catalogue rows; they let the existing quay walls, breakwaters, pontoons, railings and paths turn corners and end properly.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`. Batch_001, 004, 011 and 021 are needed for the neighbours.
1. Build the pier of `validation/scenes/quay/placements.csv`. Look at the joints between `0082` and the new corners from 2 m and from the water. Report gaps, steps or a change of colour.
2. Walk round the pier along the edge. Report where the character sticks, above all at the inner corners and at the bed stones of the bollards.
3. Put `1098` twice in a row, the mole head on its `end` and the tower `1096` on the point `tower`. Walk round the tower.
4. Lay the street of `validation/scenes/street/placements.csv` and walk through the four bends.
5. Put a pontoon on each side of the cross float at z = -1.6 with 60 mm of water between them and the link plates on top. Walk across.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Joints, walking and collision results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
