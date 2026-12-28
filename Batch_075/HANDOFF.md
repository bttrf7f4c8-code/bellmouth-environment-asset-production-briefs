# Handoff: Orra / Bellmouth, Batch_075 (construction kit completions)

**What this is.** 21 companion pieces for the construction kit of Batch_018, 034 and 055: hips, valley, roofs over cut corners, inner walls with a door, stair well with guard, two end rails with a way through. They add no catalogue rows.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`. Batch_018 and Batch_034 have to be there as well.
1. Build the three houses from `validation/scenes/<name>/placements.csv` (Unreal values): `l_house`, `hipped_house`, `corner_house`. Rows with scale -1 are mirrored pieces; the file has the turn that belongs to them.
2. `l_house`: look down into the valley from close by, and up from the yard into the inner corner of the eave. No light may come through.
3. `hipped_house`: walk up the inner stair with the balcony door shut, through both inner doors, then up the outer stair onto the balcony. Report where the character sticks.
4. `corner_house`: walk round it and look at the three cut corners where the facet meets the ordinary roof.
5. Check the mirrored inner walls and rails for wrong shading: Unreal turns the faces of pieces with a negative scale by itself, but look once.

**Checked.** Every FBX was re-imported into an empty Blender scene; results per piece are in `validation/`. Joints, walking and collision results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand. The door does not move by itself.

**Known weak points** are listed at the end of `README.md`.
